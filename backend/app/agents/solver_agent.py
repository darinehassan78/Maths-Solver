from app.agents.prompts import (
    EXAM_SOLUTION_ADDENDUM,
    HINT_ADDENDUM,
    SOLVER_SYSTEM_PROMPT,
    TEACH_ME_ADDENDUM,
)
from app.core.curriculum_data import TeachingMode
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object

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
) -> dict:
    provider = get_llm_provider(AgentRole.SOLVER)
    system = SOLVER_SYSTEM_PROMPT
    addendum = _MODE_ADDENDA.get(teaching_mode)
    if addendum:
        system = f"{system}\n\n{addendum}"

    user_prompt = _build_user_prompt(question_text, curriculum, level, topic, knowledge_context, revision_note)
    raw = await provider.complete(system=system, user_prompt=user_prompt, max_tokens=4096, temperature=0.2)
    return extract_json_object(raw)
