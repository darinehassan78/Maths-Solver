"""Password hashing and JWT bearer tokens for accounts (see app/db/models.py
User). Tokens carry only the user id (`sub`) and an expiry — no roles/claims
beyond that; subscription/premium status is always re-read from the DB per
request rather than trusted from the token, so a cancelled subscription takes
effect immediately instead of waiting for the token to expire.
"""
import datetime

import jwt
from passlib.context import CryptContext

from app.config import get_settings

_pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return _pwd_context.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    return _pwd_context.verify(password, hashed)


def create_access_token(user_id: str) -> str:
    settings = get_settings()
    expires_at = datetime.datetime.utcnow() + datetime.timedelta(minutes=settings.jwt_expire_minutes)
    payload = {"sub": user_id, "exp": expires_at}
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> str | None:
    """Returns the user id from a valid token, or None on any failure
    (expired, malformed, wrong signature) — callers treat that the same as
    "not logged in" rather than raising, so an expired token degrades to the
    anonymous/logged-out experience instead of a hard error.
    """
    settings = get_settings()
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
    except jwt.PyJWTError:
        return None
    return payload.get("sub")
