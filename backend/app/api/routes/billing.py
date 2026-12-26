from app.activity import log_event
import stripe as stripe_lib
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user_optional, get_current_user_required
from app.billing.access import access_summary
from app.billing.stripe_service import (
    apply_webhook_event,
    construct_webhook_event,
    create_checkout_session,
    create_portal_session,
)
from app.db.models import User
from app.db.session import get_db
from app.schemas.billing import CheckoutSessionOut, PortalSessionOut, SubscriptionStatusOut

router = APIRouter(prefix="/api/billing", tags=["billing"])


@router.get("/access")
def get_access(user: User | None = Depends(get_current_user_optional)):
    """What this visitor may use right now (premium / trial / locked), the
    trial end and free Logic questions left — drives the site's banners."""
    return access_summary(user)


@router.get("/status", response_model=SubscriptionStatusOut)
def subscription_status(user: User = Depends(get_current_user_required)):
    return SubscriptionStatusOut(
        subscription_status=user.subscription_status,
        has_active_subscription=user.has_active_subscription,
        current_period_end=(
            user.subscription_current_period_end.isoformat() if user.subscription_current_period_end else None
        ),
    )


@router.post("/checkout", response_model=CheckoutSessionOut)
def checkout(user: User = Depends(get_current_user_required), db: Session = Depends(get_db)):
    log_event(db, "checkout_started", user)
    try:
        url = create_checkout_session(user)
    except stripe_lib.error.StripeError as exc:
        raise HTTPException(502, f"Stripe error: {exc.user_message or str(exc)}") from exc
    return CheckoutSessionOut(checkout_url=url)


@router.get("/portal", response_model=PortalSessionOut)
def portal(user: User = Depends(get_current_user_required)):
    try:
        url = create_portal_session(user)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    except stripe_lib.error.StripeError as exc:
        raise HTTPException(502, f"Stripe error: {exc.user_message or str(exc)}") from exc
    return PortalSessionOut(portal_url=url)


@router.post("/webhook")
async def webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.body()
    signature = request.headers.get("stripe-signature", "")
    try:
        event = construct_webhook_event(payload, signature)
    except (ValueError, stripe_lib.error.SignatureVerificationError) as exc:
        raise HTTPException(400, str(exc)) from exc
    apply_webhook_event(event, db)
    return {"received": True}
