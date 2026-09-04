"""Static reference data describing supported curricula, levels, topics,
teaching modes, and IB command terms. Kept as plain Python data (not an
LLM prompt) so the frontend selectors and backend validation stay in sync
with a single source of truth.
"""
from enum import Enum


class Curriculum(str, Enum):
    IB_AA_SL = "IB Mathematics AA SL"
    IB_AA_HL = "IB Mathematics AA HL"
    IB_AI_SL = "IB Mathematics AI SL"
    IB_AI_HL = "IB Mathematics AI HL"
    GCSE_IGCSE = "GCSE / IGCSE"
    A_LEVEL = "A-Level Mathematics"
    EDEXCEL_IAL = "Edexcel International A-Level"
    FURTHER_MATHS = "Further Mathematics"
    AP_CALCULUS = "AP Calculus"
    AMERICAN = "American curriculum"
    OTHER = "Other"


IB_CURRICULA = {Curriculum.IB_AA_SL, Curriculum.IB_AA_HL, Curriculum.IB_AI_SL, Curriculum.IB_AI_HL}


class TeachingMode(str, Enum):
    TEACH_ME = "teach_me"
    EXAM_SOLUTION = "exam_solution"
    HINT = "hint"
    CHECK_MY_WORK = "check_my_work"
    SIMILAR_QUESTION = "similar_question"


class TutorMode(str, Enum):
    """Conversational modes for Ada, the AI Maths Tutor (app/agents/tutor_agent.py).
    Deliberately a separate enum from TeachingMode above: TeachingMode picks
    the SHAPE of Logic's one-shot solve output, while TutorMode picks how
    Ada paces a multi-turn conversation around that (or Newton's notes) —
    the two are related but not interchangeable.
    """

    GUIDED = "guided"  # Socratic: ask questions, don't reveal the answer yet
    EXPLAIN = "explain"  # walk through Logic's full solution, step by step
    QUICK = "quick"  # short check-your-work style explanation
    TEACH_ME = "teach_me"  # teach the underlying topic via Newton before/instead of solving
    REVISION = "revision"  # quiz the student, adjusting difficulty


TOPICS: list[str] = [
    "Algebra",
    "Functions",
    "Quadratics",
    "Trigonometry",
    "Geometry",
    "Sequences and Series",
    "Logarithms and Exponentials",
    "Vectors",
    "Coordinate Geometry",
    "Differentiation",
    "Integration",
    "Differential Equations",
    "Probability",
    "Statistics",
    "Normal Distribution",
    "Binomial Distribution",
    "Hypothesis Testing",
    "Regression",
    "Complex Numbers",
    "Matrices",
    "Proof",
    "Mechanics",
    "Further Mathematics",
    "Other / Auto-detect",
]

# IB command terms the agent should recognise and adapt working/rigour to.
COMMAND_TERMS: dict[str, str] = {
    "Find": "Obtain an answer, showing relevant working where appropriate.",
    "Show that": "Obtain the required result by showing ALL relevant working; the "
    "answer is given, so the working itself is what is assessed.",
    "Hence": "Use the previous result (do not restart the derivation from scratch) "
    "to reach the next result.",
    "Hence or otherwise": "Use the previous result, or find another valid method.",
    "Prove": "Give a complete, logically rigorous chain of reasoning from first "
    "principles or established results to the required conclusion.",
    "Determine": "Obtain the only possible answer, typically after some working "
    "or analysis.",
    "Solve": "Obtain the answer(s) using algebraic and/or graphical methods.",
    "Sketch": "Give a general, labelled diagram (axes, intercepts, asymptotes, "
    "key features) without precise plotting.",
    "Interpret": "Explain the meaning of a mathematical result in the context of "
    "the original problem.",
    "Write down": "Obtain the answer directly, usually without significant working.",
    "Justify": "Give a valid reason or evidence to support a conclusion.",
    "Estimate": "Obtain an approximate value.",
}

CALCULATOR_MODEL_REFERENCE = "Casio fx-CG50"
