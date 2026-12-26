from pydantic import BaseModel, EmailStr, Field


class SignupRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: str
    email: str
    has_gemini_api_key: bool
    subscription_status: str
    has_active_subscription: bool
    is_admin: bool = False  # can see private material (ADMIN_EMAILS)


class ApiKeyUpdateRequest(BaseModel):
    api_key: str
