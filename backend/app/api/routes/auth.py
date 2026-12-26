from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.activity import log_event
from app.auth.dependencies import get_current_user_required, is_admin
from app.auth.security import create_access_token, hash_password, verify_password
from app.db.models import User
from app.db.session import get_db
from app.schemas.auth import (
    ApiKeyUpdateRequest,
    LoginRequest,
    SignupRequest,
    TokenResponse,
    UserOut,
)

router = APIRouter(prefix="/api/auth", tags=["auth"])


def _to_user_out(user: User) -> UserOut:
    return UserOut(
        id=user.id,
        email=user.email,
        has_gemini_api_key=bool(user.gemini_api_key),
        subscription_status=user.subscription_status,
        has_active_subscription=user.has_active_subscription,
        is_admin=is_admin(user),
    )


@router.post("/signup", response_model=TokenResponse)
def signup(request: SignupRequest, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == request.email.lower()).first()
    if existing:
        raise HTTPException(409, "An account with that email already exists.")
    user = User(email=request.email.lower(), hashed_password=hash_password(request.password))
    db.add(user)
    db.commit()
    log_event(db, "signup", user)
    return TokenResponse(access_token=create_access_token(user.id))


@router.post("/login", response_model=TokenResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email.lower()).first()
    if user is None or not verify_password(request.password, user.hashed_password):
        raise HTTPException(401, "Incorrect email or password.")
    return TokenResponse(access_token=create_access_token(user.id))


@router.get("/me", response_model=UserOut)
def get_me(user: User = Depends(get_current_user_required)):
    return _to_user_out(user)


@router.put("/me/api-key", response_model=UserOut)
def update_my_api_key(
    request: ApiKeyUpdateRequest,
    user: User = Depends(get_current_user_required),
    db: Session = Depends(get_db),
):
    user.gemini_api_key = request.api_key.strip() or None
    db.commit()
    db.refresh(user)
    return _to_user_out(user)
