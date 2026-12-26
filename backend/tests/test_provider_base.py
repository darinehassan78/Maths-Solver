import asyncio

import pytest

from app.providers.base import call_provider


async def _raise(exc: Exception):
    raise exc


class TestCallProviderErrorMessages:
    def test_quota_error_gets_quota_message(self):
        with pytest.raises(ValueError, match="usage limit"):
            asyncio.run(call_provider(_raise(Exception("429 RESOURCE_EXHAUSTED: quota exceeded"))))

    def test_invalid_api_key_gets_actionable_message_not_generic_outage(self):
        # Regression: an invalid/revoked key used to fall through to the
        # generic "temporarily unavailable, try again" message, sending a
        # student who just pasted a bad key (via GetApiKeyWizard) into an
        # infinite retry loop instead of back to Account settings.
        with pytest.raises(ValueError, match="API key looks invalid"):
            asyncio.run(call_provider(_raise(Exception("400 API key not valid. Please pass a valid API key."))))

    def test_permission_denied_gets_actionable_message(self):
        with pytest.raises(ValueError, match="API key looks invalid"):
            asyncio.run(call_provider(_raise(Exception("403 PERMISSION_DENIED: caller does not have access"))))

    def test_unknown_error_gets_generic_outage_message(self):
        with pytest.raises(ValueError, match="temporarily unavailable"):
            asyncio.run(call_provider(_raise(Exception("connection reset by peer"))))
