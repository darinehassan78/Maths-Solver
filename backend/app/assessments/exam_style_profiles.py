"""Exam-style profiles: HOW a curriculum/exam board assesses, as distinct
from WHAT it assesses (that's curriculum_map.py). Populated from real,
well-known Edexcel IGCSE Mathematics A conventions — structured question
papers split into Paper 1 (non-calculator) and Paper 2 (calculator), short
opening questions rising in difficulty, method/accuracy mark schemes,
"work out", "solve", "show that", "hence" command language — not invented,
and consistent with the paper structure visible in this project's own
DARINE/IGCSE resource folder (QP/MS past-paper pairs, Higher-tier
structured questions).

Every question authored in question_bank/ is checked against the matching
profile below as part of its exam_style_validated flag.
"""
from app.assessments.schemas import ExamStyleProfile

EDEXCEL_IGCSE_HIGHER = ExamStyleProfile(
    curriculum="GCSE / IGCSE",
    exam_board="Edexcel",
    qualification="IGCSE Mathematics A",
    level="Higher",
    command_terms=[
        "Work out",
        "Calculate",
        "Solve",
        "Simplify",
        "Factorise",
        "Show that",
        "Find",
        "Write down",
        "Give your answer to",
        "Give a reason for your answer",
        "Hence",
    ],
    common_question_structures=[
        "Short, single-mark opening parts rising to longer multi-mark parts within the same question",
        "Multi-part (a)/(b)/(c) structured questions building on a shared context or diagram",
        "'Show that' parts where the answer is given and full working is what earns the marks",
        "A worded/real-world context wrapping a pure calculation (money, distances, recipes, journeys)",
    ],
    marking_style=(
        "Method marks (M) for correct approach even with an arithmetic slip, accuracy marks (A) "
        "for a correct final value that depends on the preceding M mark, and independent marks (B) "
        "for a correct fact/result that doesn't depend on a prior method mark."
    ),
    calculator_rules=(
        "Paper 1 is non-calculator (exact values, surds left unrounded, fractions kept exact); "
        "Paper 2 is calculator-allowed (decimal answers, rounding instructions given explicitly, "
        "e.g. 'give your answer to 3 significant figures')."
    ),
    reasoning_expectations=(
        "'Give a reason for your answer' and 'Show that' parts require a stated reason or full "
        "algebraic working, not just a final value — a correct answer with no working loses the "
        "method marks even if the accuracy mark is awarded."
    ),
    problem_solving_expectations=(
        "Higher-tier papers include at least one multi-step 'problem-solving' question per topic "
        "area requiring the student to decide which method to apply, not just execute a named one."
    ),
    typical_question_length="4 to 8 marks for a structured multi-part question; 1 to 3 marks for a short opening part.",
    multi_part_question_style="Parts (a), (b), (c)... often share a diagram or context and increase in difficulty down the question.",
    diagram_usage="Diagrams are supplied for geometry/trigonometry questions and explicitly marked 'not drawn accurately' / 'not to scale'.",
    graph_usage="Grids are provided for any question asking the student to plot or read from a graph; axes are pre-labelled.",
    expected_working="All working must be shown in the space provided; 'no working' can lose method marks even with a correct final answer.",
)

EXAM_STYLE_PROFILES: dict[tuple[str, str, str], ExamStyleProfile] = {
    ("GCSE / IGCSE", "Edexcel", "IGCSE Mathematics A"): EDEXCEL_IGCSE_HIGHER,
}


def get_exam_style_profile(curriculum: str, exam_board: str, qualification: str) -> ExamStyleProfile | None:
    return EXAM_STYLE_PROFILES.get((curriculum, exam_board, qualification))
