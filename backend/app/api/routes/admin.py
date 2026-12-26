"""The owner's private dashboard data: who signed up, who is on the free
trial, who subscribed, and recent activity. ADMIN_EMAILS only (404 otherwise)."""
import datetime

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.auth.dependencies import get_admin_user
from app.billing.access import LOCKED, PREMIUM, TRIAL, access_level
from app.db.models import ActivityEvent, User
from app.db.session import get_db

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.get("/stats")
def stats(_admin: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    now = datetime.datetime.utcnow()
    users = db.query(User).order_by(User.created_at.desc()).all()

    def status(u: User) -> str:
        if u.subscription_status == "active":
            return "subscribed"
        level = access_level(u)
        return {TRIAL: "free trial", LOCKED: "trial ended", PREMIUM: "premium"}[level]

    people = [
        {
            "email": u.email,
            "joined": u.created_at.isoformat() if u.created_at else None,
            "status": status(u),
            "logic_questions": u.solves_used or 0,
        }
        for u in users
    ]

    def count(kind: str, days: int) -> int:
        since = now - datetime.timedelta(days=days)
        return db.query(func.count(ActivityEvent.id)).filter(ActivityEvent.kind == kind, ActivityEvent.created_at >= since).scalar() or 0

    kinds = ["signup", "solve", "checkout_started", "subscribed", "subscription_ended"]
    recent = db.query(ActivityEvent).order_by(ActivityEvent.created_at.desc()).limit(50).all()
    return {
        "totals": {
            "students": len(people),
            "free_trial": sum(p["status"] == "free trial" for p in people),
            "trial_ended": sum(p["status"] == "trial ended" for p in people),
            "subscribed": sum(p["status"] == "subscribed" for p in people),
        },
        "last_7_days": {k: count(k, 7) for k in kinds},
        "last_30_days": {k: count(k, 30) for k in kinds},
        "people": people,
        "recent": [
            {"when": e.created_at.isoformat(), "kind": e.kind, "email": e.email, "detail": e.detail} for e in recent
        ],
    }
