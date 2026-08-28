from google import genai
from google.genai import types
from tenacity import retry, stop_after_attempt, wait_exponential

from app.knowledge.sources import is_approved_source
from app.providers.base import ImagePayload, LLMProvider


class GeminiProvider(LLMProvider):
    """Google Gemini via the `google-genai` SDK. Chosen as the default
    provider because Google AI Studio issues a genuinely free API key (no
    card required) with vision support, so a student/developer with no
    existing API subscriptions can still run the full tutor.
    """

    def __init__(self, api_key: str, model: str):
        self._client = genai.Client(api_key=api_key)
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
        # Every agent that calls complete()/complete_vision() in this
        # codebase asks for a JSON object back. response_mime_type here
        # puts Gemini into constrained JSON-decoding mode, which guarantees
        # syntactically valid JSON (correctly escaped strings) rather than
        # relying on the model to remember to double-escape backslashes in
        # embedded LaTeX (\sqrt, \sin, ...) — see app/utils/json_utils.py
        # for the regex-based fallback repair used for providers/paths
        # (e.g. complete_with_web_search, which uses tools and can't
        # combine with JSON mode) that don't have this guarantee.
        response = await self._client.aio.models.generate_content(
            model=self._model,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system,
                temperature=temperature,
                max_output_tokens=max_tokens,
                response_mime_type="application/json",
            ),
        )
        return response.text or ""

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
        parts = [
            types.Part(inline_data=types.Blob(mime_type=image.media_type, data=_decode(image.base64_data)))
            for image in images
        ]
        parts.append(types.Part(text=user_prompt))

        response = await self._client.aio.models.generate_content(
            model=self._model,
            contents=[types.Content(role="user", parts=parts)],
            config=types.GenerateContentConfig(
                system_instruction=system,
                temperature=temperature,
                max_output_tokens=max_tokens,
                response_mime_type="application/json",
            ),
        )
        return response.text or ""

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
        """Grounds the response with Google Search. NOTE: unlike Anthropic's
        web_search tool, Gemini's `google_search` tool has no allow-list
        parameter (only `exclude_domains`), so domain restriction here is
        enforced purely in code: every citation returned is filtered through
        `is_approved_source` before being handed back, and the research
        agent additionally re-checks each note's source_url before storing
        it (see `app/knowledge/sources.py`, `app/agents/research_agent.py`).
        """
        response = await self._client.aio.models.generate_content(
            model=self._model,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system,
                temperature=0.1,
                max_output_tokens=max_tokens,
                tools=[types.Tool(google_search=types.GoogleSearch())],
            ),
        )

        text = response.text or ""
        citations: list[dict] = []
        for candidate in response.candidates or []:
            grounding = getattr(candidate, "grounding_metadata", None)
            for chunk in getattr(grounding, "grounding_chunks", None) or []:
                web = getattr(chunk, "web", None)
                if web and web.uri and is_approved_source(web.uri):
                    citations.append({"url": web.uri, "title": web.title})
        return text, citations


def _decode(base64_data: str) -> bytes:
    import base64

    return base64.b64decode(base64_data)
