from anthropic import AsyncAnthropic
from tenacity import retry, stop_after_attempt, wait_exponential

from app.providers.base import ImagePayload, LLMProvider


class AnthropicProvider(LLMProvider):
    """Unlike GeminiProvider/OpenAIProvider, this has no native "always
    valid JSON" output mode wired up (that would mean restructuring every
    call into forced tool-use) — it relies on the regex-based escape repair
    in app/utils/json_utils.py to recover from occasionally-invalid
    backslash escapes in embedded LaTeX.
    """

    def __init__(self, api_key: str, model: str):
        self._client = AsyncAnthropic(api_key=api_key)
        self._model = model

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    async def complete(
        self,
        system: str,
        user_prompt: str,
        *,
        max_tokens: int = 4096,
        temperature: float = 0.2,
    ) -> str:
        response = await self._client.messages.create(
            model=self._model,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system,
            messages=[{"role": "user", "content": user_prompt}],
        )
        return "".join(block.text for block in response.content if block.type == "text")

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    async def complete_vision(
        self,
        system: str,
        user_prompt: str,
        images: list[ImagePayload],
        *,
        max_tokens: int = 4096,
        temperature: float = 0.2,
    ) -> str:
        content: list[dict] = [
            {
                "type": "image",
                "source": {
                    "type": "base64",
                    "media_type": image.media_type,
                    "data": image.base64_data,
                },
            }
            for image in images
        ]
        content.append({"type": "text", "text": user_prompt})

        response = await self._client.messages.create(
            model=self._model,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system,
            messages=[{"role": "user", "content": content}],
        )
        return "".join(block.text for block in response.content if block.type == "text")

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    async def complete_with_web_search(
        self,
        system: str,
        user_prompt: str,
        *,
        allowed_domains: list[str],
        max_uses: int = 4,
        max_tokens: int = 4096,
    ) -> tuple[str, list[dict]]:
        """Uses Claude's server-side web search tool, restricted to an
        allow-list of trusted domains, so the research agent can only ever
        ground itself on approved sources.
        """
        response = await self._client.messages.create(
            model=self._model,
            max_tokens=max_tokens,
            temperature=0.1,
            system=system,
            messages=[{"role": "user", "content": user_prompt}],
            tools=[
                {
                    "type": "web_search_20250305",
                    "name": "web_search",
                    "max_uses": max_uses,
                    "allowed_domains": allowed_domains,
                }
            ],
        )

        text_parts: list[str] = []
        citations: list[dict] = []
        for block in response.content:
            if block.type == "text":
                text_parts.append(block.text)
                for citation in getattr(block, "citations", None) or []:
                    citations.append(
                        {
                            "url": getattr(citation, "url", None),
                            "title": getattr(citation, "title", None),
                        }
                    )
        return "".join(text_parts), citations
