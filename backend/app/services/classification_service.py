from app.agents.prompts import CLASSIFIER_SYSTEM_PROMPT
from app.core.curriculum_data import TOPICS, Curriculum
from app.providers.factory import AgentRole, get_llm_provider
from app.schemas.solve import Classification
from app.utils.json_utils import extract_json_object


async def classify_question(
    question_text: str,
    curriculum: Curriculum,
    level: str | None,
    topic: str | None,
) -> Classification:
    """If the student already picked curriculum/level/topic, honour that
    directly (they know their own syllabus). Otherwise, or when topic is
    "Other / Auto-detect", ask the LLM to classify from the question text.
    """
    if topic and topic != "Other / Auto-detect":
        return Classification(
            curriculum=curriculum.value,
            level=level or "",
            topic=topic,
            subtopic="",
            difficulty="standard",
        )

    provider = get_llm_provider(AgentRole.SOLVER)
    prompt = (
        f"Question:\n{question_text}\n\n"
        f"Curriculum (already chosen by student): {curriculum.value}\n"
        f"Level (may be blank): {level or 'unspecified'}\n"
        f"Candidate topics: {', '.join(TOPICS)}"
    )
    raw = await provider.complete(system=CLASSIFIER_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=400)
    data = extract_json_object(raw)
    data.setdefault("curriculum", curriculum.value)
    data.setdefault("level", level or "")
    return Classification(**data)
