"""Who may use what on the live site (PAYWALL_ENABLED, 2026-12-26).

- premium: active $30/month subscription, or an ADMIN_EMAILS account.
- trial:   signed in, within TRIAL_DAYS of sign-up. Full access to notes and
           model answers; Logic capped at TRIAL_FREE_SOLVES questions.
- locked:  logged out, or the trial has ended without subscribing. Topic lists
           and the questions themselves stay visible (previews); notes, model
           answers and Logic answer with HTTP 402 and a code the frontend turns
           into a "Start your free week" / "Subscribe" message.

With PAYWALL_ENABLED off (local use) everyone counts as premium.
"""
import datetime

from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user_for_ai, get_current_user_optional, is_admin
from app.config import get_settings
from app.db.models import User
from app.db.session import get_db

PREMIUM, TRIAL, LOCKED = "premium", "trial", "locked"


def trial_ends_at(user: User) -> datetime.datetime:
    return (user.created_at or datetime.datetime.utcnow()) + datetime.timedelta(days=get_settings().trial_days)


def access_level(user: User | None) -> str:
    if not get_settings().paywall_enabled:
        return PREMIUM
    if user is None:
        return LOCKED
    if user.has_active_subscription or is_admin(user):
        return PREMIUM
    if datetime.datetime.utcnow() < trial_ends_at(user):
        return TRIAL
    return LOCKED


def solves_left(user: User | None) -> int | None:
    """Logic questions left in the trial; None = unlimited."""
    level = access_level(user)
    if level == PREMIUM:
        return None
    if level == LOCKED:
        return 0
    return max(0, get_settings().trial_free_solves - (user.solves_used or 0))


def access_summary(user: User | None) -> dict:
    level = access_level(user)
    return {
        "level": level,
        "paywall_enabled": get_settings().paywall_enabled,
        "trial_ends_at": trial_ends_at(user).isoformat() + "Z" if user is not None else None,
        "solves_left": solves_left(user),
        "trial_free_solves": get_settings().trial_free_solves,
    }


def _locked(user: User | None) -> HTTPException:
    if user is None:
        return HTTPException(402, {"code": "signup_required",
                                   "message": "Create a free account to start your free week."})
    return HTTPException(402, {"code": "subscription_required",
                               "message": "Your free week has ended. Subscribe for $30/month to keep using this."})


def require_content_access(user: User | None = Depends(get_current_user_optional)) -> User | None:
    """Notes pages and model answers: premium or trial."""
    if access_level(user) == LOCKED:
        raise _locked(user)
    return user


async def require_solver_access(user: User | None = Depends(get_current_user_for_ai)) -> User | None:
    """Logic: premium, or trial with free questions left. Does not count."""
    level = access_level(user)
    if level == LOCKED:
        raise _locked(user)
    if level == TRIAL and solves_left(user) <= 0:
        raise HTTPException(402, {"code": "trial_solves_used",
                                  "message": f"You've used your {get_settings().trial_free_solves} free questions. "
                                             "Subscribe for $30/month for unlimited questions."})
    return user


async def count_solve(user: User | None = Depends(require_solver_access), db: Session = Depends(get_db)) -> User | None:
    """Logic routes that answer a question: check access AND use one trial question."""
    if user is not None and access_level(user) == TRIAL:
        fresh = db.get(User, user.id)
        fresh.solves_used = (fresh.solves_used or 0) + 1
        db.commit()
    if user is not None:
        from app.activity import log_event

        log_event(db, "solve", user)
    return user
