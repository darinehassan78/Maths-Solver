from pydantic import BaseModel

from app.core.curriculum_data import Curriculum


class WorkedExampleStep(BaseModel):
    step_number: int
    work: str  # LaTeX wrapped in $...$/$$...$$
    explanation: str


class WorkedExample(BaseModel):
    prompt: str
    steps: list[WorkedExampleStep]
    result: str  # final boxed result, LaTeX-wrapped


class PracticeQuestion(BaseModel):
    prompt: str
    answer: str  # LaTeX-wrapped final answer, shown behind an expandable reveal


class NotesRequest(BaseModel):
    topic: str
    subtopic: str
    curriculum: Curriculum
    level: str = ""


class GraphPoint(BaseModel):
    x: float
    y: float
    label: str


class QuadraticGraphSpec(BaseModel):
    """Structured plot data for a $y=ax^2+bx+c$ graph, rendered by the
    reusable QuadraticGraph frontend component rather than embedded as an
    image — keeps the graph mathematically exact (computed from a/b/c, not
    hand-drawn) and themeable/responsive like the rest of the notes UI.
    Optional: topics with no quadratic to plot simply omit it.
    """

    a: float
    b: float
    c: float
    x_min: float
    x_max: float
    y_min: float
    y_max: float
    vertex: GraphPoint
    roots: list[GraphPoint] = []
    y_intercept: GraphPoint | None = None
    axis_of_symmetry_x: float


class NoteContent(BaseModel):
    """The 15 required sections for one revision-notes topic. Deliberately
    flat and JSON-serialisable so the exact same shape can be produced live
    by `notes_agent` or loaded from a static, hand-verified content file
    (see `app/content/`) — the frontend doesn't need to know which.
    """

    # 1 + 15. Identity / labels
    topic_title: str
    curriculum: str  # the curriculum/level these notes are written/pitched at
    level: str
    # Every curriculum (from app.core.curriculum_data.Curriculum) that
    # includes this topic in its own syllabus — not just the one the notes
    # are pitched at. Lets a student on a different syllabus see at a
    # glance that this topic is still relevant to them.
    applicable_curricula: list[str] = []
    difficulty: str  # "foundation" | "standard" | "challenging"

    # 2. Why this topic matters
    why_it_matters: str

    # 3. Key ideas
    key_ideas: list[str]

    # 4. Essential formulas
    formulas: list[str]  # each LaTeX-wrapped, e.g. "$$x^2+bx = (x+\\tfrac{b}{2})^2-\\tfrac{b^2}{4}$$"

    # 5. Visual explanation (text description, always present) plus an
    # optional exact plotted graph illustrating the same description.
    visual_explanation: str
    graph: QuadraticGraphSpec | None = None

    # 6. Step-by-step worked example
    worked_example: WorkedExample

    # 7. Why the method works
    why_the_method_works: str

    # 8. Common mistakes
    common_mistakes: list[str]

    # 9. Exam tips
    exam_tips: list[str]

    # 10. Calculator guidance (optional — not every topic needs it)
    calculator_guidance: str | None = None

    # 11. Memory trick
    memory_trick: str

    # 12 + 13. Practice
    quick_practice: PracticeQuestion
    challenge_question: PracticeQuestion

    # Verification metadata (populated by notes_service, not the agent itself)
    verified: bool = False
    verification_notes: list[str] = []
