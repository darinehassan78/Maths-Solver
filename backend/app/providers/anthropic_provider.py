import sys

from anthropic import AsyncAnthropic
from tenacity import retry, stop_after_attempt, wait_exponential

from app.providers.base import ImagePayload, LLMProvider, call_provider

# Requests asking for more output than this are streamed (see _complete_retrying).
_STREAM_ABOVE_TOKENS = 16000


class EmptyReplyError(RuntimeError):
    """The model returned no text at all."""

    def __init__(self, message: str):
        super().__init__(message)
        print(f"[anthropic] {message}", file=sys.stderr, flush=True)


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

    # Each public method below is a thin wrapper: the real work happens in
    # the matching `_retrying` method (still decorated with @retry as
    # before), routed through call_provider so a quota/rate-limit failure
    # that survives every retry attempt turns into a clean, student-facing
    # ValueError instead of tenacity's raw RetryError reaching the route as
    # an unhandled 500. See app/providers/base.py.
    #
    # `temperature` is accepted here (every agent in app/agents/*.py calls
    # provider.complete(..., temperature=X) unconditionally, since Gemini/
    # OpenAI both take it) but deliberately NOT forwarded to Anthropic's
    # client below. The configured Claude models (claude-sonnet-5 by default
    # for every role — see app/config.py) don't accept a temperature
    # parameter at all: the installed SDK's messages.create() doesn't even
    # have a `temperature` kwarg for these newer models, so passing it
    # raised a TypeError on every call. Anthropic's guidance for these
    # models is to control output via adaptive thinking instead of manual
    # sampling, so dropping it isn't a correctness regression.

    async def complete(self, system: str, user_prompt: str, *, max_tokens: int = 4096, temperature: float = 0.2) -> str:
        return await call_provider(self._complete_retrying(system, user_prompt, max_tokens=max_tokens))

    async def complete_vision(
        self, system: str, user_prompt: str, images: list[ImagePayload], *, max_tokens: int = 4096, temperature: float = 0.2
    ) -> str:
        return await call_provider(self._complete_vision_retrying(system, user_prompt, images, max_tokens=max_tokens))

    async def complete_with_web_search(
        self, system: str, user_prompt: str, *, allowed_domains: list[str], max_uses: int = 4, max_tokens: int = 4096
    ) -> tuple[str, list[dict]]:
        return await call_provider(
            self._complete_with_web_search_retrying(
                system, user_prompt, allowed_domains=allowed_domains, max_uses=max_uses, max_tokens=max_tokens
            )
        )

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    async def _complete_retrying(
        self,
        system: str,
        user_prompt: str,
        *,
        max_tokens: int = 4096,
    ) -> str:
        request = {
            "model": self._model,
            "max_tokens": max_tokens,
            "system": system,
            "messages": [{"role": "user", "content": user_prompt}],
        }
        # The models think before answering, and that thinking counts against
        # max_tokens, so long JSON replies (Newton's notes pages) need a big
        # budget. The SDK refuses large max_tokens on a non-streaming request
        # (HTTP timeout risk), so large requests stream and collect the final
        # message instead.
        if max_tokens > _STREAM_ABOVE_TOKENS:
            async with self._client.messages.stream(**request) as stream:
                response = await stream.get_final_message()
        else:
            response = await self._client.messages.create(**request)
        text = "".join(block.text for block in response.content if block.type == "text")
        if not text.strip():
            # Usually the whole max_tokens budget went on thinking. Raising lets
            # the @retry above try again instead of handing '' to a JSON parser.
            raise EmptyReplyError(
                f"empty reply from {self._model} (stop_reason={response.stop_reason}, "
                f"output_tokens={response.usage.output_tokens}, max_tokens={max_tokens})"
            )
        return text

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    async def _complete_vision_retrying(
        self,
        system: str,
        user_prompt: str,
        images: list[ImagePayload],
        *,
        max_tokens: int = 4096,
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
            system=system,
            messages=[{"role": "user", "content": content}],
        )
        return "".join(block.text for block in response.content if block.type == "text")

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    async def _complete_with_web_search_retrying(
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
