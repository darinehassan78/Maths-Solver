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


class GraphPoint(BaseModel):
    x: float
    y: float
    label: str


class GraphAsymptote(BaseModel):
    kind: str  # "vertical" | "horizontal"
    value: float
    label: str


class PlottedCurve(BaseModel):
    """An exact plot of one y = f(x), built entirely by SymPy from one entry
    in the solver's `graphs` field (see app/services/graph_service.py) —
    every number here (the curve's own sample points included) is
    deterministically derived, never asserted by the LLM, so the picture
    can never silently disagree with the worked solution's algebra.
    """

    expression: str
    expression_latex: str
    label: str
    # One list of [x, y] samples per continuous branch, so a function with a
    # vertical asymptote (e.g. 1/x) renders as separate disconnected curves
    # instead of one spurious line straight across the discontinuity.
    segments: list[list[list[float]]]
    roots: list[GraphPoint] = []
    turning_points: list[GraphPoint] = []
    y_intercept: GraphPoint | None = None
    asymptotes: list[GraphAsymptote] = []


class MultiFunctionGraphSpec(BaseModel):
    """One or more PlottedCurves sharing the same axes/viewing window — a
    single sketch normally has one curve, but questions that ask to sketch
    several functions together (e.g. "sketch f(x) and g(x) on the same
    diagram") produce one entry per function here instead.
    """

    variable: str = "x"
    x_min: float
    x_max: float
    y_min: float
    y_max: float
    curves: list[PlottedCurve]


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
    graph: MultiFunctionGraphSpec | None = None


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


class PdfInput(BaseModel):
    base64_data: str


class PdfExtractRequest(BaseModel):
    pdf: PdfInput


class PdfExtractResponse(BaseModel):
    questions: list[str]
    total_questions_found: int


class SolvePdfRequest(BaseModel):
    pdf: PdfInput
    curriculum: Curriculum
    level: str | None = None
    topic: str | None = None
    teaching_mode: TeachingMode = TeachingMode.TEACH_ME


class PdfQuestionResult(BaseModel):
    question_number: int
    question_text: str
    solution: SolveResponse | None = None
    error: str | None = None


class SolvePdfResponse(BaseModel):
    questions_found: int
    total_questions_found: int
    results: list[PdfQuestionResult]
