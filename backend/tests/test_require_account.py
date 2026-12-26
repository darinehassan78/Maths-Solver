"""Tests for the REQUIRE_ACCOUNT gate (app/config.py) — the setting that, on
the real hosted deployment, forces every student to sign in and use their
own Gemini key rather than silently falling back to the developer's shared
`.env` key. See app/auth/dependencies.get_current_user_for_ai and
app/providers/factory.get_llm_provider for the two enforcement points.
"""
import asyncio

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

from app.auth.context import current_user_var
from app.auth.dependencies import get_current_user_for_ai, get_current_user_optional
from app.config import get_settings
from app.db.models import User
from app.main import app
from app.providers.factory import AgentRole, get_llm_provider


@pytest.fixture
def require_account_on(monkeypatch):
    monkeypatch.setattr(get_settings(), "require_account", True)
    # This whole file tests Gemini's per-user-key resolution specifically —
    # pin it explicitly rather than relying on backend/.env's real
    # LLM_PROVIDER value, which a developer may reasonably have switched to
    # "anthropic" for their own local use (get_settings() reads the actual
    # .env file, so these tests would otherwise silently break whenever
    # someone switches providers locally).
    monkeypatch.setattr(get_settings(), "llm_provider", "gemini")


@pytest.fixture
def require_account_off(monkeypatch):
    monkeypatch.setattr(get_settings(), "require_account", False)
    monkeypatch.setattr(get_settings(), "llm_provider", "gemini")


def _user(gemini_api_key: str | None = None) -> User:
    return User(email="student@example.com", hashed_password="x", gemini_api_key=gemini_api_key)


class TestGetCurrentUserForAi:
    def test_anonymous_allowed_when_not_required(self, require_account_off):
        assert asyncio.run(get_current_user_for_ai(user=None)) is None

    def test_signed_in_user_passed_through_when_not_required(self, require_account_off):
        user = _user()
        assert asyncio.run(get_current_user_for_ai(user=user)) is user

    def test_anonymous_rejected_when_required(self, require_account_on):
        with pytest.raises(HTTPException) as exc_info:
            asyncio.run(get_current_user_for_ai(user=None))
        assert exc_info.value.status_code == 401

    def test_signed_in_user_passed_through_when_required(self, require_account_on):
        user = _user()
        assert asyncio.run(get_current_user_for_ai(user=user)) is user

    def test_current_user_var_propagates_through_a_real_request(self, require_account_off, monkeypatch):
        # Regression: get_current_user_for_ai must be `async def`, not `def`.
        # A sync FastAPI dependency (get_current_user_optional) is resolved
        # in a worker thread via run_in_threadpool, inside a COPY of the
        # request's context — its current_user_var.set() never becomes
        # visible back in the route handler. This can't be caught by calling
        # get_current_user_for_ai directly (a bare `asyncio.run()` call
        # copies context the exact same way), only by driving it through a
        # real ASGI request the way FastAPI actually does — hence TestClient
        # here rather than a plain unit call.
        user = _user(gemini_api_key="own-key")
        app.dependency_overrides[get_current_user_optional] = lambda: user
        seen: dict = {}

        def fake_get_llm_provider(role):
            seen["user"] = current_user_var.get()
            raise ValueError("stop-here-probe")

        monkeypatch.setattr("app.services.vision_service.get_llm_provider", fake_get_llm_provider)
        try:
            TestClient(app).post(
                "/api/extract-image",
                json={"image": {"base64_data": "", "media_type": "image/png"}},
            )
        finally:
            app.dependency_overrides.pop(get_current_user_optional, None)

        assert seen.get("user") is user


class TestProviderFactoryKeyResolution:
    def setup_method(self):
        current_user_var.set(None)

    def teardown_method(self):
        current_user_var.set(None)

    def test_uses_shared_env_key_when_not_required_and_no_user_key(self, require_account_off, monkeypatch):
        monkeypatch.setattr(get_settings(), "gemini_api_key", "shared-dev-key")
        current_user_var.set(_user(gemini_api_key=None))
        provider = get_llm_provider(AgentRole.SOLVER)
        assert provider._client is not None  # built successfully with the shared key, no exception

    def test_raises_when_required_and_signed_in_user_has_no_key(self, require_account_on):
        current_user_var.set(_user(gemini_api_key=None))
        with pytest.raises(ValueError, match="Add your free Gemini API key"):
            get_llm_provider(AgentRole.SOLVER)

    def test_raises_when_required_and_no_user_at_all(self, require_account_on):
        current_user_var.set(None)
        with pytest.raises(ValueError, match="Add your free Gemini API key"):
            get_llm_provider(AgentRole.SOLVER)

    def test_uses_own_key_when_required_and_present(self, require_account_on):
        current_user_var.set(_user(gemini_api_key="student-own-key"))
        provider = get_llm_provider(AgentRole.SOLVER)
        assert provider._client is not None
