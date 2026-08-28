"""Provider-agnostic LLM interface.

Every agent/service in this codebase talks to `LLMProvider`, never to a
vendor SDK directly. To add or switch a model provider, implement this
interface and register it in `factory.py` — nothing else needs to change.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class ImagePayload:
    base64_data: str
    media_type: str  # e.g. "image/png", "image/jpeg"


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
