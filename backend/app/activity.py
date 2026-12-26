"""Activity log + owner email alerts.

log_event() records what visitors do (signup, solve, checkout_started,
subscribed, subscription_ended) in the activity_events table, which feeds the
owner's private dashboard (/api/admin/stats). For the kinds in ALERT_KINDS it
also emails the owner through Resend when RESEND_API_KEY and NOTIFY_EMAIL are
set. Logging and alerts never break the request that triggered them.
"""
import logging

import httpx

from app.config import get_settings
from app.db.models import ActivityEvent

log = logging.getLogger(__name__)

ALERT_KINDS = {
    "signup": "New student signed up",
    "subscribed": "New Premium subscription",
    "subscription_ended": "A subscription ended",
}


def log_event(db, kind: str, user=None, detail: str = "") -> None:
    email = getattr(user, "email", None)
    try:
        db.add(ActivityEvent(kind=kind, user_id=getattr(user, "id", None), email=email, detail=detail[:300]))
        db.commit()
    except Exception:  # noqa: BLE001 - never block the student's action
        db.rollback()
        log.exception("activity log failed")
    if kind in ALERT_KINDS:
        notify_owner(ALERT_KINDS[kind], email, detail)


def notify_owner(subject: str, email: str | None, detail: str = "") -> None:
    s = get_settings()
    if not (s.resend_api_key and s.notify_email):
        return
    body = f"{subject}: {email or 'unknown email'}" + (f"\n{detail}" if detail else "")
    body += "\n\nSee everyone on your dashboard: " + s.frontend_url.rstrip("/") + "/admin"
    try:
        httpx.post(
            "https://api.resend.com/emails",
            headers={"Authorization": f"Bearer {s.resend_api_key}"},
            json={"from": s.notify_from, "to": [s.notify_email], "subject": f"EcoMaths: {subject}", "text": body},
            timeout=6,
        )
    except Exception:  # noqa: BLE001
        log.exception("owner alert email failed")
