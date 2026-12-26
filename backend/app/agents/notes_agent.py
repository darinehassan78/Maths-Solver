from app.agents.prompts import NOTES_SYSTEM_PROMPT
from app.services.note_diagrams import DRAWING_CONVENTIONS
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object


async def generate_notes_content(
    topic: str,
    subtopic: str,
    curriculum: str,
    level: str,
    revision_note: str | None = None,
    reference_notes: list[dict] | None = None,
    extra_instructions: str | None = None,
) -> dict:
    """Generates one topic's revision-notes content (raw JSON matching the
    NoteContent schema minus curriculum/level/verified fields, which the
    caller fills in). Mirrors solver_agent.solve_question's shape: a single
    structured-JSON call, with an optional revision_note fed back in when a
    verification pass found a problem (see services/notes_service.py).
    `reference_notes` are knowledge-store entries (app/knowledge/) for this
    curriculum/topic, e.g. the Edexcel IAL textbook seeds, so Newton follows
    the syllabus's own methods, notation and conventions.
    """
    provider = get_llm_provider(AgentRole.NOTES)
    prompt = (
        f"Curriculum: {curriculum}\n"
        f"Level: {level or 'unspecified'}\n"
        f"Topic: {topic}\n"
        f"Subtopic: {subtopic}"
    )
    if reference_notes:
        prompt += (
            "\n\nREFERENCE NOTES for this syllabus (our own curated summaries). Follow their methods, "
            "notation and exam conventions, and stay within the syllabus scope they describe. Write fresh "
            "examples and wording of your own — do not copy these verbatim:\n"
        )
        for ref in reference_notes:
            prompt += (
                f"\n- {ref['subtopic']} ({ref['source_title']})\n"
                f"  Rule: {ref['rule_or_method']}\n"
                f"  Method/pitfalls: {ref['worked_explanation']}\n"
            )
    if extra_instructions:
        prompt += f"\n\nSPECIFIC REQUIREMENTS FOR THIS PAGE (from the course author — follow exactly):\n{extra_instructions}"
    prompt += f"\n\nDIAGRAM DRAWING CONVENTIONS — describe only what is drawn:\n{DRAWING_CONVENTIONS}"
    if revision_note:
        prompt += (
            "\n\nIMPORTANT — a verification pass found problems with a prior draft of these "
            f"notes. You MUST fix these before answering:\n{revision_note}"
        )
    # Newton's notes schema is large (worked example steps, common mistakes,
    # exam tips, practice + challenge questions, ...) — 4096 truncated
    # mid-JSON-string on Claude Sonnet 5's more verbose writing. See
    # solver_agent.py for the same failure mode and its first occurrence.
    # Raised to 12000 when the "diagrams" field was added, then to 32000
    # (streamed) once the prompt grew with the extra diagram kinds: the
    # model's thinking counts against max_tokens and was using up the whole
    # 12000, leaving an empty or truncated JSON reply.
    # One retry on unparseable JSON (a stray unescaped quote, a truncated
    # reply) — seen a few times per batch of course pages.
    for attempt in range(2):
        raw = await provider.complete(system=NOTES_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=32000, temperature=0.4)
        try:
            return extract_json_object(raw)
        except ValueError:
            if attempt == 1:
                raise


async def generate_diagrams_for_notes(
    content: dict, revision_note: str | None = None, extra_instructions: str | None = None
) -> dict:
    """For an already-written notes page: returns ONLY a fresh
    {"visual_explanation", "diagrams"} pair, leaving every other (already
    verified) section untouched. Used to add accurate "Picture it"
    diagrams to pages written before diagrams existed.
    """
    provider = get_llm_provider(AgentRole.NOTES)
    page = {k: v for k, v in content.items() if k not in ("diagrams", "verified", "verification_notes")}
    prompt = (
        "Here is an existing, already-verified notes page (JSON). Do NOT rewrite it. Design the "
        '"Picture it" section only: respond with a single JSON object containing exactly two keys, '
        '"visual_explanation" and "diagrams", following the rules for those fields. The diagrams must '
        "match this page's own worked example or key ideas where possible.\n\n"
        f"{page}\n\nDIAGRAM DRAWING CONVENTIONS — describe only what is drawn:\n{DRAWING_CONVENTIONS}"
    )
    if extra_instructions:
        prompt += f"\n\nSPECIFIC REQUIREMENTS FOR THIS PAGE (follow exactly):\n{extra_instructions}"
    if revision_note:
        prompt += f"\n\nIMPORTANT — your previous attempt had problems. Fix them:\n{revision_note}"
    for attempt in range(2):
        raw = await provider.complete(system=NOTES_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=24000, temperature=0.3)
        try:
            return extract_json_object(raw)
        except ValueError:
            if attempt == 1:
                raise
