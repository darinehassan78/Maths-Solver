"""Fifty-second notes topic overall, and the third in the Geometry bucket
(after circle_theorems.py and surface_area_and_volume.py). Part of the
batch finishing the gap-analysis list (see standard_form.py's docstring
for the general batch/free-tier-quota reasoning). Every value below was
computed with Python, not by hand, and independently re-verified in
tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

THREE_DIMENSIONAL_TRIGONOMETRY = NoteContent(
    topic_title="3D Trigonometry & Pythagoras",
    topic="Geometry",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="challenging",
    why_it_matters=(
        "Real objects — boxes, pyramids, buildings — exist in three dimensions, but every 3D "
        "problem reduces back to ordinary 2D Pythagoras and trigonometry once you spot the right "
        "flat triangle hiding inside the solid."
    ),
    key_ideas=[
        "3D problems are solved by identifying a RIGHT-ANGLED TRIANGLE hidden within the solid, "
        "then applying ordinary 2D Pythagoras or trigonometry to just that triangle.",
        "The space (long) diagonal of a cuboid is found in two steps: first the diagonal of the "
        "base (2D Pythagoras), then use that as one side of a second right-angled triangle with "
        "the vertical height.",
        "The angle between a line and a plane is measured between the line and its PROJECTION "
        "onto that plane — found by dropping a perpendicular from the line down to the plane.",
        "Draw a clear, separate 2D diagram of just the one right-angled triangle you're using — "
        "often the single most helpful step in an otherwise confusing 3D problem.",
    ],
    formulas=[
        r"$$d=\sqrt{l^2+w^2+h^2} \quad (\text{space diagonal of a cuboid})$$",
    ],
    visual_explanation=(
        "Picture a cuboid's base diagonal drawn flat across the bottom face — an ordinary 2D "
        "Pythagoras triangle using the length and width. Now stand a second right-angled "
        "triangle up vertically, using that base diagonal as one side and the cuboid's height as "
        "the other — the hypotenuse of THIS second triangle is the cuboid's full space "
        "diagonal, reaching from one bottom corner all the way to the opposite top corner."
    ),
    graph=None,
    worked_example={
        "prompt": "A cuboid has length 8 cm, width 6 cm, and height 5 cm. Find the length of the space diagonal, to 1 decimal place.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\text{base diagonal}=\\sqrt{8^2+6^2}=\\sqrt{100}=10$",
                "explanation": "Apply 2D Pythagoras to the base rectangle first.",
            },
            {
                "step_number": 2,
                "work": "$\\text{space diagonal}=\\sqrt{10^2+5^2}$",
                "explanation": "Apply Pythagoras again, this time to the vertical triangle formed by the base diagonal and the height.",
            },
            {
                "step_number": 3,
                "work": "$=\\sqrt{100+25}=\\sqrt{125}$",
                "explanation": "Simplify inside the square root.",
            },
            {
                "step_number": 4,
                "work": "$\\approx11.180\\ldots\\approx11.2$",
                "explanation": "Evaluate and round to 1 decimal place.",
            },
        ],
        "result": "$$\\text{space diagonal}\\approx11.2\\text{ cm (1 d.p.)}$$",
    },
    why_the_method_works=(
        "Applying Pythagoras twice in sequence is mathematically identical to the single 3D "
        "formula $d=\\sqrt{l^2+w^2+h^2}$: substituting the base diagonal's own Pythagoras "
        "expression ($\\sqrt{l^2+w^2}$) into the second triangle's hypotenuse formula gives "
        "$\\sqrt{(\\sqrt{l^2+w^2})^2+h^2}=\\sqrt{l^2+w^2+h^2}$ directly — the two-step method "
        "and the combined formula are exactly the same calculation."
    ),
    common_mistakes=[
        "Trying to apply Pythagoras directly in 3D without first finding the base diagonal as an "
        "intermediate step.",
        "Using the wrong pair of edges for the base diagonal (mixing up which two dimensions "
        "form the base versus the height).",
        "For angle-between-line-and-plane questions, using the full 3D length instead of the "
        "correct projected length when setting up the trig ratio.",
        "Rounding the base diagonal too early, which then compounds into a noticeably wrong "
        "final answer.",
    ],
    exam_tips=[
        "Always sketch the ONE flat triangle you're currently working with, separately from the "
        "full 3D diagram — trying to visualise everything in 3D at once is unnecessarily hard.",
        "Keep exact or high-precision values (like $\\sqrt{100}=10$ or a stored calculator "
        "value) through intermediate steps, only rounding the very final answer.",
        "For a sloping edge or angle question, identify the base of the relevant triangle first "
        "— often half a diagonal or half a side length — before applying Pythagoras or trig.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: use the ANS button to carry an unrounded intermediate result (like "
        "the base diagonal) directly into the next calculation, avoiding rounding errors from "
        "re-typing a truncated decimal."
    ),
    memory_trick=(
        "\"Base first, then up\" — find the flat base diagonal with Pythagoras first, then use "
        "it with the height for a second Pythagoras step to reach the true 3D diagonal."
    ),
    quick_practice={
        "prompt": (
            "Using the cuboid from the worked example (8 cm $\\times$ 6 cm $\\times$ 5 cm), find "
            "the angle between the space diagonal and the base, to 1 decimal place."
        ),
        "answer": "$$26.6°\\text{ (1 d.p.)}$$",
    },
    challenge_question={
        "prompt": (
            "A pyramid has a square base of side 10 cm and a vertical height of 12 cm from the "
            "centre of the base to the apex. Find the length of a sloping edge, to 1 decimal "
            "place."
        ),
        "answer": "$$13.9\\text{ cm (1 d.p.)}$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: sqrt(8**2+6**2)=10, sqrt(10**2+5**2)=sqrt(125)=11.180..., "
        "rounds to 11.2. Quick practice: atan(5/10) in degrees=26.565..., rounds to 26.6. "
        "Challenge: half-diagonal of the base=5*sqrt(2)=7.0711, sqrt(12**2+7.0711**2)=13.928..., "
        "rounds to 13.9.",
    ],
)
