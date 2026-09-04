from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.auth.context import current_user_var
from app.auth.security import decode_access_token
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
