from app.agents.similar_question_agent import generate_similar_question
from app.schemas.solve import SimilarQuestionRequest, SimilarQuestionResponse


async def run_similar_question(request: SimilarQuestionRequest) -> SimilarQuestionResponse:
    data = await generate_similar_question(
        request.original_question_text,
        request.curriculum.value,
        request.level or "",
        request.topic or "",
    )
    return SimilarQuestionResponse(**data)
