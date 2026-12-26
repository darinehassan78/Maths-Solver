from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.auth.context import current_user_var
from app.auth.security import decode_access_token
from app.config import get_settings
from app.db.models import User
from app.db.session import get_db


def get_current_user_optional(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> User | None:
    """Never raises — anonymous requests are a normal, supported case (the
    whole app works without an account). Also stashes the result in
    current_user_var so app/providers/factory.py can see it without every
    service function needing a `user` parameter.
    """
    user = None
    if authorization and authorization.lower().startswith("bearer "):
        token = authorization[7:].strip()
        user_id = decode_access_token(token)
        if user_id:
            user = db.get(User, user_id)
    current_user_var.set(user)
    return user


def get_current_user_required(user: User | None = Depends(get_current_user_optional)) -> User:
    if user is None:
        raise HTTPException(401, "Sign in to use this feature.")
    return user


def is_admin(user: User | None) -> bool:
    return user is not None and user.email.lower() in get_settings().admin_email_set


def get_admin_user(user: User | None = Depends(get_current_user_optional)) -> User:
    """Private, admin-only material (ADMIN_EMAILS). Anyone else gets a 404,
    so the route doesn't even reveal that it exists."""
    if not is_admin(user):
        raise HTTPException(404, "Not found")
    return user


def get_private_viewer(user: User | None = Depends(get_current_user_optional)) -> User | None:
    """Private past papers and textbook chapter reviews: an admin account, or
    anyone when PAST_PAPERS_OPEN is switched on locally. Otherwise 404."""
    settings = get_settings()
    # Live site (PAYWALL_ENABLED): published to everyone; model answers are
    # locked per user in the routes themselves (app/billing/access.py).
    if settings.past_papers_open or settings.paywall_enabled or is_admin(user):
        return user
    raise HTTPException(404, "Not found")


async def get_current_user_for_ai(user: User | None = Depends(get_current_user_optional)) -> User | None:
    """Gate for every route that ends up calling an LLM provider (Logic,
    Newton, Ada). Anonymous use is fine normally (matches
    get_current_user_optional) — but when REQUIRE_ACCOUNT is set (the real
    hosted deployment students use, see app/config.py), this requires sign-in
    instead, so app/providers/factory.py always has a real signed-in user to
    resolve a personal Gemini key from rather than silently falling back to
    the developer's own key.

    Must be `async def`, not `def`: get_current_user_optional is a sync `def`
    dependency, so FastAPI resolves it in a worker thread via
    run_in_threadpool, which runs it inside a COPY of the current context —
    its `current_user_var.set(...)` call therefore never becomes visible
    back in the route handler's own context. Because this function is async,
    FastAPI awaits it directly on the same task/context as the route
    handler, so setting current_user_var here (again, redundantly with the
    one in get_current_user_optional) actually sticks for the rest of the
    request, including the eventual get_llm_provider() call deep inside
    run_pipeline/notes/tutor services. Verified empirically — a sync
    dependency's contextvar.set() does not survive back to the caller.
    """
    if user is None and get_settings().require_account:
        raise HTTPException(401, "Please sign in and add your own free Gemini API key to use this feature.")
    current_user_var.set(user)
    return user
