from functools import lru_cache
from enum import Enum

from app.config import get_settings
from app.providers.anthropic_provider import AnthropicProvider
from app.providers.base import LLMProvider
from app.providers.gemini_provider import GeminiProvider
from app.providers.openai_provider import OpenAIProvider


class AgentRole(str, Enum):
    SOLVER = "solver"
    VERIFIER = "verifier"
    VISION = "vision"
    RESEARCH = "research"
    NOTES = "notes"  # Maths Notes Creator agent — see app/agents/notes_agent.py


_MODEL_FIELD_BY_ROLE = {
    "anthropic": {
        AgentRole.SOLVER: "anthropic_solver_model",
        AgentRole.VERIFIER: "anthropic_verifier_model",
        AgentRole.VISION: "anthropic_vision_model",
        AgentRole.RESEARCH: "anthropic_research_model",
        AgentRole.NOTES: "anthropic_notes_model",
    },
    "openai": {
        AgentRole.SOLVER: "openai_solver_model",
        AgentRole.VERIFIER: "openai_solver_model",
        AgentRole.VISION: "openai_vision_model",
        AgentRole.RESEARCH: "openai_solver_model",
        AgentRole.NOTES: "openai_notes_model",
    },
    "gemini": {
        AgentRole.SOLVER: "gemini_solver_model",
        AgentRole.VERIFIER: "gemini_verifier_model",
        AgentRole.VISION: "gemini_vision_model",
        AgentRole.RESEARCH: "gemini_research_model",
        AgentRole.NOTES: "gemini_notes_model",
    },
}


@lru_cache
def _build_provider(provider_name: str, model: str) -> LLMProvider:
    settings = get_settings()
    if provider_name == "anthropic":
        return AnthropicProvider(api_key=settings.anthropic_api_key, model=model)
    if provider_name == "openai":
        return OpenAIProvider(api_key=settings.openai_api_key, model=model)
    if provider_name == "gemini":
        return GeminiProvider(api_key=settings.gemini_api_key, model=model)
    raise ValueError(f"Unknown LLM_PROVIDER: {provider_name!r}")


def get_llm_provider(role: AgentRole) -> LLMProvider:
    """Central place every agent asks for its model. Swapping providers or
    per-role models is a config change (`LLM_PROVIDER`, `*_MODEL` env vars),
    never a code change in the agents themselves.
    """
    settings = get_settings()
    provider_name = settings.llm_provider
    model_field = _MODEL_FIELD_BY_ROLE[provider_name][role]
    model = getattr(settings, model_field)
    return _build_provider(provider_name, model)
