from pydantic import BaseModel


class CheckoutSessionOut(BaseModel):
    checkout_url: str


class PortalSessionOut(BaseModel):
    portal_url: str


class SubscriptionStatusOut(BaseModel):
    subscription_status: str
    has_active_subscription: bool
    current_period_end: str | None = None
