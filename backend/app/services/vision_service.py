from app.agents.prompts import VISION_SYSTEM_PROMPT
from app.providers.base import ImagePayload
from app.providers.factory import AgentRole, get_llm_provider
from app.schemas.solve import ExtractImageResponse, ImageInput
from app.utils.json_utils import extract_json_object


async def extract_problem_from_image(image: ImageInput) -> ExtractImageResponse:
    """Converts a photo/screenshot into a structured, text/LaTeX problem
    statement before anything is solved (spec section 2/11).
    """
    provider = get_llm_provider(AgentRole.VISION)
    raw = await provider.complete_vision(
        system=VISION_SYSTEM_PROMPT,
        user_prompt="Transcribe this mathematics question.",
        images=[ImagePayload(base64_data=image.base64_data, media_type=image.media_type)],
        max_tokens=2048,
    )
    data = extract_json_object(raw)
    return ExtractImageResponse(**data)
