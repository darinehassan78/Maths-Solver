"""Thirtieth notes topic overall, and the first in the Matrices bucket
(previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every product, determinant, and inverse below is independently
re-checked with SymPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Matrices sit in IB AA HL only (not AA SL or either AI level, which don't
# cover them), plus A-Level, Edexcel IAL, and Further Mathematics — all of
# which teach 2x2 matrix arithmetic as explicit new syllabus content.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.FURTHER_MATHS.value,
]

MATRIX_BASICS = NoteContent(
    topic_title="Matrix Basics: Addition, Multiplication & Determinants",
    topic="Matrices",
    curriculum="IB Mathematics AA HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "A matrix packages a whole system of numbers — transformations, simultaneous equations, "
        "networks — into one object you can add, multiply, and invert with clear rules. Matrix "
        "multiplication in particular is the engine behind computer graphics transformations and "
        "solving larger systems of linear equations in one move."
    ),
    key_ideas=[
        "A matrix is a rectangular array of numbers, described by its size as rows$\\times$columns.",
        "Add or subtract matrices of the SAME size by combining corresponding entries — matrices "
        "of different sizes can never be added.",
        "Multiply two matrices only when the number of COLUMNS in the first equals the number of "
        "ROWS in the second; each entry of the result is a 'row times column' sum of products.",
        r"For a 2$\times$2 matrix $\begin{pmatrix}a&b\\c&d\end{pmatrix}$, the determinant is "
        r"$ad-bc$ — a matrix only has an inverse when its determinant is non-zero.",
        "Matrix multiplication is NOT commutative in general: $AB$ and $BA$ can give completely "
        "different results, or one might not even be defined while the other is.",
    ],
    formulas=[
        r"$$\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$$",
        r"$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$",
    ],
    visual_explanation=(
        "To find one entry of a matrix product $AB$, slide a row of $A$ along a column of $B$, "
        "multiplying lined-up entries together and adding the results — the entry in row $i$, "
        "column $j$ of $AB$ comes from row $i$ of $A$ and column $j$ of $B$. Do this for every "
        "row/column pairing to fill in the whole product, which is why the inner dimensions "
        "(columns of $A$, rows of $B$) must match: every entry needs a same-length row and column "
        "to pair up completely."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "Given $A=\\begin{pmatrix}2&1\\\\3&4\\end{pmatrix}$ and "
            "$B=\\begin{pmatrix}1&0\\\\2&5\\end{pmatrix}$, find $AB$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$(AB)_{11}=(2)(1)+(1)(2)=4$",
                "explanation": "Row 1 of $A$ times column 1 of $B$: multiply matching entries and add.",
            },
            {
                "step_number": 2,
                "work": "$(AB)_{12}=(2)(0)+(1)(5)=5$",
                "explanation": "Row 1 of $A$ times column 2 of $B$.",
            },
            {
                "step_number": 3,
                "work": "$(AB)_{21}=(3)(1)+(4)(2)=11$",
                "explanation": "Row 2 of $A$ times column 1 of $B$.",
            },
            {
                "step_number": 4,
                "work": "$(AB)_{22}=(3)(0)+(4)(5)=20$",
                "explanation": "Row 2 of $A$ times column 2 of $B$.",
            },
        ],
        "result": "$$AB=\\begin{pmatrix}4&5\\\\11&20\\end{pmatrix}$$",
    },
    why_the_method_works=(
        "Matrix multiplication is defined this specific 'row times column' way because matrices "
        "represent linear transformations, and applying one transformation after another (which "
        "is exactly what multiplying two matrices represents) requires combining EVERY output "
        "component of the first transformation with EVERY input weighting of the second — the sum "
        "of products in each entry is precisely that combination, done once per output position."
    ),
    common_mistakes=[
        "Multiplying matrices entry-by-entry (like addition) instead of using the row-times-column "
        "rule — matrix multiplication is fundamentally different from elementwise multiplication.",
        r"Assuming $AB=BA$ — check both orders are actually asked for before assuming they match.",
        r"Computing the determinant as $ad+bc$ instead of $ad-bc$ — the minus sign is essential.",
        "Trying to multiply two matrices whose inner dimensions don't match, without checking "
        "first whether the product is even defined.",
    ],
    exam_tips=[
        "Before multiplying, always check the sizes: an $m\\times n$ matrix times an $n\\times p$ "
        "matrix gives an $m\\times p$ result — write this down first to catch size mismatches "
        "early.",
        "Compute the determinant BEFORE attempting an inverse — if it's zero, no inverse exists "
        "and the question is asking something else (or testing that you notice).",
        "Label rows and columns as you work through a multiplication by hand — it's the single "
        "biggest source of arithmetic slips on this topic.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Matrix mode (Menu → Matrix) stores matrices and computes sums, "
        "products, determinants, and inverses directly — an excellent way to check hand-worked "
        "answers on multi-step matrix questions."
    ),
    memory_trick=(
        "\"Row hugs column\" for multiplication — slide a row of the first matrix along a column "
        "of the second. \"$ad$ minus $bc$\" for the determinant, said as one phrase."
    ),
    quick_practice={
        "prompt": "Find the determinant of $A=\\begin{pmatrix}2&1\\\\3&4\\end{pmatrix}$.",
        "answer": "$$\\det A=5$$",
    },
    challenge_question={
        "prompt": "Find $A^{-1}$ for $A=\\begin{pmatrix}2&1\\\\3&4\\end{pmatrix}$.",
        "answer": r"$$A^{-1}=\dfrac{1}{5}\begin{pmatrix}4&-1\\-3&2\end{pmatrix}$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: A*B computes to exactly [[4,5],[11,20]]. Quick "
        "practice: det(A)=2*4-1*3=5. Challenge: A.inv() computes to exactly "
        "[[4/5,-1/5],[-3/5,2/5]], and A times this inverse gives the identity matrix exactly "
        "(see tests/test_notes_content.py).",
    ],
)
