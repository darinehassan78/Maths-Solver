"""Stripe subscription billing. One product/price ("Premium", $stripe_price_
amount_cents/month) gates premium extras (e.g. Ada's talking-video avatar) —
it does NOT cover anyone's Gemini usage, students still bring their own free
key either way (see app/auth/dependencies.py, app/providers/factory.py).

Webhook (`/api/billing/webhook`) is the only source of truth for a user's
subscription_status — Checkout success just means "payment started", the
webhook is what actually flips the flag, same as any real Stripe integration.
"""
import datetime
from functools import lru_cache

import stripe

from app.activity import log_event
from sqlalchemy.orm import Session

from app.config import get_settings
from app.db.models import User


def _client() -> None:
    stripe.api_key = get_settings().stripe_secret_key


@lru_cache
def ensure_price_id() -> str:
    """Finds the existing "Premium" price by its stable lookup_key, or
    creates the product+price on first use. Cached per process so this only
    calls Stripe once, not once per checkout click.
    """
    _client()
    settings = get_settings()
    existing = stripe.Price.list(lookup_keys=[settings.stripe_price_lookup_key], active=True, limit=1)
    if existing.data:
        return existing.data[0].id
    product = stripe.Product.create(name="EcoMaths by Miss Darine Premium")
    price = stripe.Price.create(
        product=product.id,
        unit_amount=settings.stripe_price_amount_cents,
        currency="usd",
        recurring={"interval": "month"},
        lookup_key=settings.stripe_price_lookup_key,
    )
    return price.id


def create_checkout_session(user: User) -> str:
    _client()
    settings = get_settings()
    price_id = ensure_price_id()
    session = stripe.checkout.Session.create(
        mode="subscription",
        line_items=[{"price": price_id, "quantity": 1}],
        customer=user.stripe_customer_id,
        customer_email=None if user.stripe_customer_id else user.email,
        client_reference_id=user.id,
        success_url=f"{settings.frontend_url}/account?checkout=success",
        cancel_url=f"{settings.frontend_url}/account?checkout=cancelled",
        allow_promotion_codes=True,
    )
    return session.url


def create_portal_session(user: User) -> str:
    _client()
    settings = get_settings()
    if not user.stripe_customer_id:
        raise ValueError("No billing account on file yet — subscribe first.")
    session = stripe.billing_portal.Session.create(
        customer=user.stripe_customer_id,
        return_url=f"{settings.frontend_url}/account",
    )
    return session.url


def construct_webhook_event(payload: bytes, signature: str) -> stripe.Event:
    settings = get_settings()
    if not settings.stripe_webhook_secret:
        raise ValueError(
            "STRIPE_WEBHOOK_SECRET is not configured — set it from the Stripe Dashboard "
            "(or `stripe listen --print-secret` for local testing) before webhooks can be trusted."
        )
    return stripe.Webhook.construct_event(payload, signature, settings.stripe_webhook_secret)


def apply_webhook_event(event: stripe.Event, db: Session) -> None:
    event_type = event["type"]
    data = event["data"]["object"]

    if event_type == "checkout.session.completed":
        user_id = data.get("client_reference_id")
        if not user_id:
            return
        user = db.get(User, user_id)
        if user is None:
            return
        user.stripe_customer_id = data.get("customer")
        user.stripe_subscription_id = data.get("subscription")
        user.subscription_status = "active"
        db.commit()
        log_event(db, "subscribed", user)
        return

    if event_type in ("customer.subscription.updated", "customer.subscription.deleted"):
        subscription_id = data.get("id")
        user = db.query(User).filter(User.stripe_subscription_id == subscription_id).first()
        if user is None:
            return
        status = "canceled" if event_type == "customer.subscription.deleted" else data.get("status", "none")
        if status == "canceled" and user.subscription_status != "canceled":
            log_event(db, "subscription_ended", user)
        user.subscription_status = status
        period_end = data.get("current_period_end")
        if period_end:
            user.subscription_current_period_end = datetime.datetime.utcfromtimestamp(period_end)
        db.commit()
