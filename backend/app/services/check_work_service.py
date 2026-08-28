from app.agents.check_work_agent import check_student_work
from app.providers.base import ImagePayload
from app.schemas.solve import CheckWorkRequest, CheckWorkResponse


async def run_check_work(request: CheckWorkRequest) -> CheckWorkResponse:
    image_payload = None
    if request.student_work_image is not None:
        image_payload = ImagePayload(
            base64_data=request.student_work_image.base64_data,
            media_type=request.student_work_image.media_type,
        )
    data = await check_student_work(request.question_text, request.student_work_text, image_payload)
    return CheckWorkResponse(**data)
