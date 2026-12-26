"""Research agent: retrieval-augmented knowledge acquisition (spec section 5).

Important: this does NOT make the model "learn" or retrain. It performs a
grounded web search restricted to an approved-source allow-list, asks the
model to write ORIGINAL structured notes (never verbatim reproduction) about
what it found, and persists those notes with full provenance to the vector
knowledge base. Future questions retrieve from that stored knowledge base —
the research step itself only runs when retrieval comes up thin.
"""
import logging

from app.agents.prompts import RESEARCH_SYSTEM_PROMPT
from app.config import get_settings
from app.knowledge.sources import APPROVED_DOMAINS, is_approved_source
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object

logger = logging.getLogger(__name__)


async def research_topic(query: str, curriculum: str | None, topic: str | None) -> tuple[list[dict], list[dict]]:
    """Returns (accepted_notes, rejected_notes). A note is rejected if its
    source_url isn't on the approved domain allow-list, defense-in-depth
    against the model citing something outside the search tool's own scope.

    Research is a knowledge-*enrichment* step, not a correctness dependency:
    the solver/verifier work fine with zero citations. So ANY failure here
    (quota exhaustion, network error, malformed model output, an
    unsupported provider) is caught and degrades to "no notes found" rather
    than propagating and failing the student's actual question — spec
    section 12 calls for spending effort on verified correctness, not for
    letting an optional side-lookup take down the whole answer.
    """
    settings = get_settings()
    provider = get_llm_provider(AgentRole.RESEARCH)

    context = f"Research query: {query}"
    if curriculum:
        context += f"\nCurriculum: {curriculum}"
    if topic:
        context += f"\nTopic: {topic}"

    try:
        raw, _citations = await provider.complete_with_web_search(
            system=RESEARCH_SYSTEM_PROMPT,
            user_prompt=context,
            allowed_domains=APPROVED_DOMAINS,
            max_uses=settings.research_max_sources,
            # See solver_agent.py: 3000 was sized for Gemini's terser output
            # and was observed truncating mid-JSON-string on Claude Sonnet
            # 5's more verbose notes (logged as "Research agent skipped
            # (JSONDecodeError)" — caught gracefully per this function's own
            # docstring, but it silently drops citation quality rather than
            # actually failing loudly).
            max_tokens=4096,
        )
        data = extract_json_object(raw)
    except Exception as exc:  # noqa: BLE001 - deliberately broad, see docstring
        logger.warning("Research agent skipped (%s): %s", type(exc).__name__, exc)
        return [], [{"reason": f"Research step failed ({type(exc).__name__}), continuing without it."}]

    notes = data.get("notes", [])

    accepted, rejected = [], []
    for note in notes:
        if is_approved_source(note.get("source_url", "")):
            accepted.append(note)
        else:
            rejected.append({"note": note, "reason": "source_url not on approved allow-list"})
    return accepted, rejected
