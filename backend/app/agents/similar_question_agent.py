from app.agents.prompts import SIMILAR_QUESTION_SYSTEM_PROMPT
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object


async def generate_similar_question(question_text: str, curriculum: str, level: str, topic: str) -> dict:
    provider = get_llm_provider(AgentRole.SOLVER)
    prompt = (
        f"Curriculum: {curriculum}\nLevel: {level or 'unspecified'}\nTopic: {topic or 'unspecified'}\n"
        f"Original question:\n{question_text}"
    )
    # See solver_agent.py: 800 was sized for Gemini's terser output; a
    # multi-part original question can push Claude Sonnet 5's equally
    # multi-part reply past that and truncate mid-JSON-string.
    raw = await provider.complete(system=SIMILAR_QUESTION_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=1600, temperature=0.6)
    return extract_json_object(raw)
