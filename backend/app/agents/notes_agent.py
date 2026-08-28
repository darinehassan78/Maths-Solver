from app.agents.prompts import NOTES_SYSTEM_PROMPT
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object


async def generate_notes_content(
    topic: str,
    subtopic: str,
    curriculum: str,
    level: str,
    revision_note: str | None = None,
) -> dict:
    """Generates one topic's revision-notes content (raw JSON matching the
    NoteContent schema minus curriculum/level/verified fields, which the
    caller fills in). Mirrors solver_agent.solve_question's shape: a single
    structured-JSON call, with an optional revision_note fed back in when a
    verification pass found a problem (see services/notes_service.py).
    """
    provider = get_llm_provider(AgentRole.NOTES)
    prompt = (
        f"Curriculum: {curriculum}\n"
        f"Level: {level or 'unspecified'}\n"
        f"Topic: {topic}\n"
        f"Subtopic: {subtopic}"
    )
    if revision_note:
        prompt += (
            "\n\nIMPORTANT — a verification pass found problems with a prior draft of these "
            f"notes. You MUST fix these before answering:\n{revision_note}"
        )
    raw = await provider.complete(system=NOTES_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=4096, temperature=0.4)
    return extract_json_object(raw)
