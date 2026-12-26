"""Provider-agnostic LLM interface.

Every agent/service in this codebase talks to `LLMProvider`, never to a
vendor SDK directly. To add or switch a model provider, implement this
interface and register it in `factory.py` — nothing else needs to change.
"""
import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import AsyncIterator, Awaitable, TypeVar

from tenacity import RetryError

logger = logging.getLogger(__name__)


@dataclass
class ImagePayload:
    base64_data: str
    media_type: str  # e.g. "image/png", "image/jpeg"


_T = TypeVar("_T")


def _friendly_provider_error(exc: BaseException) -> str:
    """Every provider retries transient failures a few times (see each
    provider's own `@retry` decorators) before giving up — this turns
    whatever's left, most commonly a rate-limit/quota 429 or an invalid/
    revoked API key, into a message a student can actually act on instead
    of a raw SDK exception string.
    """
    detail = str(exc).lower()
    if "resource_exhausted" in detail or "quota" in detail or "429" in detail or "rate_limit" in detail or "rate limit" in detail:
        return (
            "The AI provider has hit its usage limit for now (a daily quota or rate limit) — "
            "please wait a while and try again."
        )
    # Checked separately from the generic fallback below: a self-served key
    # (GetApiKeyWizard) that's malformed, revoked, or missing API access is a
    # student-fixable problem — telling them to just "try again" would send
    # them into an infinite retry loop instead of back to Account settings.
    if (
        "api key not valid" in detail
        or "api_key_invalid" in detail
        or "invalid api key" in detail
        or "invalid x-api-key" in detail  # Anthropic's 401 wording
        or "authentication_error" in detail
        or "incorrect api key" in detail  # OpenAI's 401 wording
        or "unauthenticated" in detail
        or "permission_denied" in detail
    ):
        return (
            "Your API key looks invalid or doesn't have access to this model — please check it in Account "
            "settings."
        )
    return "The AI provider is temporarily unavailable right now — please try again in a moment."


async def call_provider(coro: Awaitable[_T]) -> _T:
    """Wrap a provider SDK call so a quota/rate-limit failure (or any other
    exception that survives the retry decorator) degrades to a clean,
    student-facing ValueError — caught by every route's existing
    `except ValueError` handler — instead of an opaque 500 "Internal server
    error". Every LLMProvider method should route its retry-decorated call
    through this rather than awaiting it directly.
    """
    try:
        return await coro
    except RetryError as exc:
        cause = exc.last_attempt.exception() if exc.last_attempt else None
        # Logged before translating to the friendly message below — otherwise
        # the real cause (a bad request shape, a code bug, an unexpected SDK
        # version) is invisible in the server logs, and every failure looks
        # identical from the outside no matter what actually broke.
        logger.warning("Provider call failed after retries: %r", cause or exc)
        raise ValueError(_friendly_provider_error(cause or exc)) from exc
    except Exception as exc:  # noqa: BLE001 - translate any other raw provider exception the same way
        logger.warning("Provider call failed: %r", exc)
        raise ValueError(_friendly_provider_error(exc)) from exc


class LLMProvider(ABC):
    """Abstract text + vision chat completion provider."""

    @abstractmethod
    async def complete(
        self,
        system: str,
        user_prompt: str,
        *,
        max_tokens: int = 4096,
        temperature: float = 0.2,
    ) -> str:
        """Return the raw text completion for a text-only prompt."""

    async def stream_complete(
        self,
        system: str,
        user_prompt: str,
        *,
        max_tokens: int = 4096,
        temperature: float = 0.2,
    ) -> AsyncIterator[str]:
        """Yield the completion text in pieces as it is written (used to show
        Logic's steps live). Providers without real streaming yield the whole
        reply once, so callers work the same either way.
        """
        yield await self.complete(system, user_prompt, max_tokens=max_tokens, temperature=temperature)

    @abstractmethod
    async def complete_vision(
        self,
        system: str,
        user_prompt: str,
        images: list[ImagePayload],
        *,
        max_tokens: int = 4096,
        temperature: float = 0.2,
    ) -> str:
        """Return the raw text completion for a prompt that includes images."""

    @abstractmethod
    async def complete_with_web_search(
        self,
        system: str,
        user_prompt: str,
        *,
        allowed_domains: list[str],
        max_uses: int = 4,
        max_tokens: int = 4096,
    ) -> tuple[str, list[dict]]:
        """Return (answer_text, citations) using server-side web search
        grounded to `allowed_domains`. Providers that cannot do server-side
        search should raise NotImplementedError so callers can fall back.
        """
