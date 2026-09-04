"""Twenty-fourth notes topic overall, and the first in the Vectors bucket
(previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every claimed component, magnitude, and unit vector below was
computed with Python, not by hand, and independently re-verified in
tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.AMERICAN.value,
]

VECTOR_BASICS = NoteContent(
    topic_title="Vector Basics: Magnitude, Addition & Position Vectors",
    topic="Vectors",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Vectors describe anything with both a size and a direction — displacement, velocity, "
        "force — and column-vector notation here is exactly what later grows into 3D vectors, "
        "mechanics, and vector proof questions in A-Level and IB."
    ),
    key_ideas=[
        r"A vector has both magnitude (size) and direction, written as a column vector "
        r"$\binom{x}{y}$ — $x$ is the horizontal component, $y$ the vertical one.",
        r"Magnitude comes straight from Pythagoras: $|\mathbf{v}|=\sqrt{x^2+y^2}$.",
        "To add or subtract vectors, add or subtract their components directly; geometrically "
        "this is 'tip-to-tail' — draw the second vector starting where the first one ends.",
        "Multiplying a vector by a positive scalar scales its magnitude and keeps its direction; "
        "a negative scalar also reverses the direction.",
        r"A position vector locates a point relative to the origin $O$; the vector from point $A$ "
        r"to point $B$ is $\vec{AB}=\vec{OB}-\vec{OA}$.",
    ],
    formulas=[
        r"$$|\mathbf{v}|=\sqrt{x^2+y^2}$$",
        r"$$\vec{AB}=\vec{OB}-\vec{OA}$$",
    ],
    visual_explanation=(
        "Draw an arrow from the origin to a point — that's a position vector. To find "
        r"$\vec{AB}$, imagine walking from $A$ to $B$: the components of $\vec{AB}$ are simply "
        "how far you moved right/left and up/down along the way, which is exactly "
        r"$B$'s coordinates minus $A$'s. The magnitude of that arrow is its straight-line length, "
        "found by treating the components as the two shorter sides of a right-angled triangle."
    ),
    graph=None,
    worked_example={
        "prompt": "Given $A(2,3)$ and $B(7,-5)$, find $\\vec{AB}$ and its magnitude, to 3 decimal places.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\vec{AB}=\\vec{OB}-\\vec{OA}=\\binom{7}{-5}-\\binom{2}{3}$",
                "explanation": "Subtract the position vector of the start point from the position vector of the end point.",
            },
            {
                "step_number": 2,
                "work": "$\\vec{AB}=\\binom{7-2}{-5-3}=\\binom{5}{-8}$",
                "explanation": "Subtract corresponding components.",
            },
            {
                "step_number": 3,
                "work": "$|\\vec{AB}|=\\sqrt{5^2+(-8)^2}=\\sqrt{25+64}=\\sqrt{89}$",
                "explanation": "Apply Pythagoras to the two components.",
            },
            {
                "step_number": 4,
                "work": "$|\\vec{AB}|\\approx9.434$",
                "explanation": "Evaluate the square root and round to 3 decimal places.",
            },
        ],
        "result": "$$\\vec{AB}=\\binom{5}{-8}, \\quad |\\vec{AB}|\\approx9.434$$",
    },
    why_the_method_works=(
        r"$\vec{OB}-\vec{OA}$ works because vector subtraction undoes the journey from $O$ to $A$ "
        r"before making the journey from $O$ to $B$ — whatever's left over is exactly the "
        "displacement from $A$ to $B$, independent of where the origin happens to sit. The "
        "magnitude formula is just Pythagoras' theorem applied to the right-angled triangle formed "
        "by the vector's horizontal component, vertical component, and the vector itself as the "
        "hypotenuse."
    ),
    common_mistakes=[
        r"Computing $\vec{AB}$ as $\vec{OA}-\vec{OB}$ instead of $\vec{OB}-\vec{OA}$ — this gives "
        r"$\vec{BA}$, the exact opposite vector, pointing the wrong way.",
        "Adding magnitudes directly instead of adding components first — magnitude is NOT "
        "additive; you must combine the vectors as components, then find the magnitude of the "
        "result.",
        "Forgetting the negative sign inside the square when a component is negative — "
        r"$(-8)^2=64$, not $-64$.",
        "Treating a column vector's top and bottom entries as coordinates rather than components "
        "— a vector describes a displacement, not a fixed point.",
    ],
    exam_tips=[
        "Sketch the vector on a quick grid whenever the direction matters — it catches sign "
        "errors that pure algebra can miss.",
        r"For any vector geometry question, write EVERY unknown vector in terms of the same two "
        "base vectors (or position vectors) before comparing or combining them.",
        "Leave magnitudes as an exact surd (e.g. $\\sqrt{89}$) unless the question specifically "
        "asks for a decimal — it's often worth more marks and avoids rounding errors in later parts.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: enter vectors in the Vector/Matrix mode to add, subtract, and find "
        "magnitudes directly — a fast way to check hand-worked answers on longer multi-part "
        "questions."
    ),
    memory_trick=(
        "\"End minus start\" for any vector between two points, and \"Pythagoras on the "
        "components\" for magnitude — two short phrases cover almost every vector-basics question."
    ),
    quick_practice={
        "prompt": r"Find the magnitude of $\mathbf{u}=\binom{3}{4}$, and hence write the unit vector in the same direction.",
        "answer": r"$$|\mathbf{u}|=5, \quad \hat{\mathbf{u}}=\binom{3/5}{4/5}$$",
    },
    challenge_question={
        "prompt": (
            r"$OABC$ is a parallelogram with $O$ the origin, $\vec{OA}=\binom{4}{1}$ and "
            r"$\vec{OC}=\binom{2}{5}$. Find $\vec{OB}$."
        ),
        "answer": r"$$\vec{OB}=\binom{6}{6}$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: (7-2,-5-3)=(5,-8), sqrt(5**2+8**2)=sqrt(89)=9.4339... "
        "rounds to 9.434. Quick practice: sqrt(3**2+4**2)=5 exactly, unit vector (3/5,4/5) has "
        "magnitude 1. Challenge: in parallelogram OABC the diagonal OB=OA+OC=(4+2,1+5)=(6,6).",
    ],
)
