from abc import ABC, abstractmethod
from functools import lru_cache

from app.config import get_settings


class EmbeddingProvider(ABC):
    @abstractmethod
    async def embed(self, texts: list[str]) -> list[list[float]]:
        """Return one embedding vector per input text, same order."""


class OpenAIEmbeddingProvider(EmbeddingProvider):
    def __init__(self, api_key: str, model: str):
        from openai import AsyncOpenAI

        self._client = AsyncOpenAI(api_key=api_key)
        self._model = model

    async def embed(self, texts: list[str]) -> list[list[float]]:
        response = await self._client.embeddings.create(model=self._model, input=texts)
        return [item.embedding for item in response.data]


class VoyageEmbeddingProvider(EmbeddingProvider):
    """Voyage AI is Anthropic's recommended embeddings partner; useful when
    LLM_PROVIDER=anthropic and you want a single vendor for both.
    """

    def __init__(self, api_key: str, model: str):
        import voyageai

        self._client = voyageai.AsyncClient(api_key=api_key)
        self._model = model

    async def embed(self, texts: list[str]) -> list[list[float]]:
        result = await self._client.embed(texts, model=self._model, input_type="document")
        return result.embeddings


class GeminiEmbeddingProvider(EmbeddingProvider):
    """Google's embeddings API — pairs with GeminiProvider so a single free
    Google AI Studio key covers both the LLM and the knowledge base.
    `gemini-embedding-001` natively outputs high-dimensional vectors (3072)
    but supports Matryoshka truncation via `output_dimensionality`, so we
    request exactly `EMBEDDING_DIM` to match the database column.
    """

    def __init__(self, api_key: str, model: str, output_dim: int):
        from google import genai

        self._client = genai.Client(api_key=api_key)
        self._model = model
        self._output_dim = output_dim

    async def embed(self, texts: list[str]) -> list[list[float]]:
        from google.genai import types

        response = await self._client.aio.models.embed_content(
            model=self._model,
            contents=texts,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT", output_dimensionality=self._output_dim
            ),
        )
        return [embedding.values for embedding in response.embeddings]


@lru_cache
def get_embedding_provider() -> EmbeddingProvider:
    settings = get_settings()
    if settings.embeddings_provider == "openai":
        return OpenAIEmbeddingProvider(settings.openai_api_key, settings.openai_embeddings_model)
    if settings.embeddings_provider == "voyage":
        return VoyageEmbeddingProvider(settings.voyage_api_key, settings.voyage_embeddings_model)
    if settings.embeddings_provider == "gemini":
        return GeminiEmbeddingProvider(
            settings.gemini_api_key, settings.gemini_embeddings_model, settings.embedding_dim
        )
    raise ValueError(f"Unknown EMBEDDINGS_PROVIDER: {settings.embeddings_provider!r}")
