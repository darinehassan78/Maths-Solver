from pydantic import BaseModel, Field

from app.core.curriculum_data import Curriculum, TeachingMode


class ImageInput(BaseModel):
    base64_data: str
    media_type: str = Field(pattern=r"^image/(png|jpeg|jpg|webp|gif)$")


class SolveRequest(BaseModel):
    question_text: str | None = None
    image: ImageInput | None = None
    curriculum: Curriculum
    level: str | None = None
    topic: str | None = None
    teaching_mode: TeachingMode = TeachingMode.TEACH_ME


class SolutionStep(BaseModel):
    step_number: int
    work: str
    explanation: str


class Classification(BaseModel):
    curriculum: str
    level: str = ""
    topic: str
    subtopic: str = ""
    difficulty: str = "standard"


class VerificationResult(BaseModel):
    is_correct: bool
    issues: list[str] = []
    independent_final_answer: str | None = None
    corrected_final_answer: str | None = None
    deterministic_checks: list[dict] = []
    revised: bool = False


class KnowledgeCitation(BaseModel):
    source_title: str
    source_url: str
    similarity: float


class SolveResponse(BaseModel):
    classification: Classification
    given: str
    find: str
    method_chosen: str
    method_rationale: str
    command_term: str | None = None
    steps: list[SolutionStep]
    calculation_check: str
    final_answer: str
    why_method_works: str
    alternative_methods: list[str] = []
    calculator_notes: str | None = None
    uncertainty_notes: str | None = None
    verification: VerificationResult
    knowledge_citations: list[KnowledgeCitation] = []
    teaching_mode: TeachingMode
    extracted_from_image: dict | None = None


class ExtractImageRequest(BaseModel):
    image: ImageInput


class ExtractImageResponse(BaseModel):
    extracted_question_text: str
    latex_equations: list[str] = []
    diagram_description: str | None = None
    table_markdown: str | None = None
    transcription_confidence: str
    ambiguities: list[str] = []


class CheckWorkRequest(BaseModel):
    question_text: str
    student_work_text: str | None = None
    student_work_image: ImageInput | None = None
    curriculum: Curriculum
    level: str | None = None


class CheckWorkResponse(BaseModel):
    student_approach_summary: str
    first_error_step: str | None = None
    error_explanation: str | None = None
    correction: str | None = None
    is_fully_correct: bool
    overall_feedback: str


class SimilarQuestionRequest(BaseModel):
    original_question_text: str
    curriculum: Curriculum
    level: str | None = None
    topic: str | None = None


class SimilarQuestionResponse(BaseModel):
    new_question: str
    topic: str
    tests_concept: str
    difficulty: str
