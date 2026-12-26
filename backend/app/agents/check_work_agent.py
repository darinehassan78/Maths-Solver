from app.agents.prompts import CHECK_MY_WORK_SYSTEM_PROMPT
from app.providers.base import ImagePayload
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object


async def check_student_work(
    question_text: str,
    student_work_text: str | None,
    student_work_image: ImagePayload | None,
) -> dict:
    provider = get_llm_provider(AgentRole.VERIFIER)
    prompt = f"Original question:\n{question_text}\n\n"
    prompt += f"Student's working (typed):\n{student_work_text}" if student_work_text else "Student's working is provided as an image."

    # 2048 truncated mid-JSON-string on Claude Sonnet 5's more verbose
    # feedback for a genuinely messy attempt (several error steps each with
    # their own explanation) — see solver_agent.py for the same failure
    # mode and its first occurrence.
    if student_work_image:
        raw = await provider.complete_vision(
            system=CHECK_MY_WORK_SYSTEM_PROMPT,
            user_prompt=prompt,
            images=[student_work_image],
            max_tokens=4096,
        )
    else:
        raw = await provider.complete(system=CHECK_MY_WORK_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=4096)

    return extract_json_object(raw)
