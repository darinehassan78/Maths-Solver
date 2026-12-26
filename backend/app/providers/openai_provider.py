from openai import AsyncOpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

from app.providers.base import ImagePayload, LLMProvider, call_provider


class OpenAIProvider(LLMProvider):
    """Alternative provider demonstrating that the rest of the app is not
    coupled to Anthropic. Does not implement server-side web search (OpenAI's
    hosted search tool has different semantics); the research agent falls
    back gracefully when a provider raises NotImplementedError here.
    """

    def __init__(self, api_key: str, model: str):
        self._client = AsyncOpenAI(api_key=api_key)
        self._model = model

    # Each public method below is a thin wrapper: the real work happens in
    # the matching `_retrying` method (still decorated with @retry as
    # before), routed through call_provider so a quota/rate-limit failure
    # that survives every retry attempt turns into a clean, student-facing
    # ValueError instead of tenacity's raw RetryError reaching the route as
    # an unhandled 500. See app/providers/base.py.

    async def complete(self, system: str, user_prompt: str, *, max_tokens: int = 4096, temperature: float = 0.2) -> str:
        return await call_provider(self._complete_retrying(system, user_prompt, max_tokens=max_tokens, temperature=temperature))

    async def complete_vision(
        self, system: str, user_prompt: str, images: list[ImagePayload], *, max_tokens: int = 4096, temperature: float = 0.2
    ) -> str:
        return await call_provider(
            self._complete_vision_retrying(system, user_prompt, images, max_tokens=max_tokens, temperature=temperature)
        )

    async def complete_with_web_search(
        self, system: str, user_prompt: str, *, allowed_domains: list[str], max_uses: int = 4, max_tokens: int = 4096
    ) -> tuple[str, list[dict]]:
        raise NotImplementedError(
            "OpenAIProvider does not implement grounded web search in this build; "
            "switch LLM_PROVIDER=anthropic for the research agent, or extend this "
            "method with OpenAI's hosted search tool."
        )

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    async def _complete_retrying(
        self,
        system: str,
        user_prompt: str,
        *,
        max_tokens: int = 4096,
        temperature: float = 0.2,
    ) -> str:
        response = await self._client.chat.completions.create(
            model=self._model,
            max_tokens=max_tokens,
            temperature=temperature,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response.choices[0].message.content or ""

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    async def _complete_vision_retrying(
        self,
        system: str,
        user_prompt: str,
        images: list[ImagePayload],
        *,
        max_tokens: int = 4096,
        temperature: float = 0.2,
    ) -> str:
        content: list[dict] = [{"type": "text", "text": user_prompt}]
        for image in images:
            content.append(
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:{image.media_type};base64,{image.base64_data}"
                    },
                }
            )
        response = await self._client.chat.completions.create(
            model=self._model,
            max_tokens=max_tokens,
            temperature=temperature,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": content},
            ],
        )
        return response.choices[0].message.content or ""
