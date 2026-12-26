import asyncio
import logging
from typing import Awaitable, Callable

from app.agents.prompts import (
    EXAM_SOLUTION_ADDENDUM,
    HINT_ADDENDUM,
    SOLVER_SYSTEM_PROMPT,
    TEACH_ME_ADDENDUM,
)
from app.core.curriculum_data import TeachingMode
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object, parse_partial_json_object

logger = logging.getLogger(__name__)
PartialCallback = Callable[[dict], Awaitable[None]]

_MODE_ADDENDA = {
    TeachingMode.TEACH_ME: TEACH_ME_ADDENDUM,
    TeachingMode.EXAM_SOLUTION: EXAM_SOLUTION_ADDENDUM,
    TeachingMode.HINT: HINT_ADDENDUM,
}


def _build_user_prompt(
    question_text: str,
    curriculum: str,
    level: str,
    topic: str,
    knowledge_context: list[dict],
    revision_note: str | None,
) -> str:
    parts = [
        f"Curriculum: {curriculum}",
        f"Level: {level or 'unspecified'}",
        f"Topic: {topic or 'unspecified'}",
        f"Question:\n{question_text}",
    ]
    if knowledge_context:
        notes = "\n".join(
            f"- [{c['source_title']}]({c['source_url']}): {c['rule_or_method']}"
            for c in knowledge_context
        )
        parts.append(
            "Relevant reference notes retrieved from the knowledge base (use them to ground "
            f"method/formula choice, do not just repeat them verbatim):\n{notes}"
        )
    if revision_note:
        parts.append(
            "IMPORTANT — a verification pass found problems with a prior attempt at this "
            f"question. You MUST fix these before answering:\n{revision_note}"
        )
    return "\n\n".join(parts)


async def solve_question(
    question_text: str,
    curriculum: str,
    level: str,
    topic: str,
    teaching_mode: TeachingMode,
    knowledge_context: list[dict],
    revision_note: str | None = None,
    on_partial: PartialCallback | None = None,
) -> dict:
    """`on_partial`, if given, is called with the finished part of the answer
    while it is still being written (Logic's live steps)."""
    provider = get_llm_provider(AgentRole.SOLVER)
    system = SOLVER_SYSTEM_PROMPT
    addendum = _MODE_ADDENDA.get(teaching_mode)
    if addendum:
        system = f"{system}\n\n{addendum}"

    user_prompt = _build_user_prompt(question_text, curriculum, level, topic, knowledge_context, revision_note)
    # This is the single most token-hungry JSON schema in the codebase (full
    # step-by-step working, alternative methods, calculator notes, optional
    # graph spec, ...) — a multi-part question (e.g. a 4-part calculus
    # question) can genuinely need more than 4096 output tokens. Hitting the
    # cap truncates the JSON mid-string, which json.loads() surfaces as a
    # confusing "Unterminated string" / "Expecting ',' delimiter" parse
    # error with no indication it was actually a truncation. Reproduced
    # live switching to Claude Sonnet 5, whose default explanations run
    # noticeably longer than Gemini's for the same prompt — see
    # pdf_service.py's split_into_questions for the same failure mode.
    if on_partial is not None:
        raw = await _stream_with_partials(provider, system, user_prompt, on_partial)
        if raw is not None:
            return extract_json_object(raw)
    raw = await provider.complete(system=system, user_prompt=user_prompt, max_tokens=8192, temperature=0.2)
    return extract_json_object(raw)


# How often (at most) the half-written answer is re-parsed and sent to the page.
_PARTIAL_INTERVAL_SECONDS = 0.4


async def _stream_with_partials(provider, system: str, user_prompt: str, on_partial: PartialCallback) -> str | None:
    """Stream the answer, passing the finished part of it to `on_partial` as it
    grows. Returns the full text, or None if streaming failed (the caller then
    falls back to an ordinary call, which has the provider's retries)."""
    chunks: list[str] = []
    last_sent: dict | None = None
    last_time = 0.0
    loop = asyncio.get_running_loop()
    try:
        async for piece in provider.stream_complete(system=system, user_prompt=user_prompt, max_tokens=8192, temperature=0.2):
            chunks.append(piece)
            now = loop.time()
            if now - last_time < _PARTIAL_INTERVAL_SECONDS:
                continue
            partial = parse_partial_json_object("".join(chunks))
            if partial and partial != last_sent:
                last_sent, last_time = partial, now
                await on_partial(partial)
    except asyncio.CancelledError:
        raise
    except Exception as exc:  # noqa: BLE001 - fall back to the non-streaming call
        logger.warning("Streaming solve failed, retrying without streaming: %r", exc)
        return None
    raw = "".join(chunks)
    return raw if raw.strip() else None
