"""Twenty-first notes topic overall, and the first in the Trigonometry
bucket (previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every numeric answer below was computed with Python, not by
hand, and independently re-verified in tests/test_notes_content.py by
recomputing the same trig ratio.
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

RIGHT_ANGLED_TRIGONOMETRY = NoteContent(
    topic_title="Right-Angled Trigonometry (SOHCAHTOA)",
    topic="Trigonometry",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Right-angled trigonometry lets you find a missing side or angle in any right-angled "
        "triangle without measuring it — surveying, navigation, and construction all still run on "
        "exactly this. It's also the direct foundation for everything trigonometric that follows: "
        "the unit circle, non-right-angled triangles, and trig graphs all extend these same three ratios."
    ),
    key_ideas=[
        "In a right-angled triangle, the three trig ratios relate an angle to two of the "
        "triangle's sides — the opposite, adjacent, and hypotenuse, always labelled relative to "
        "whichever angle you're working with.",
        r"SOHCAHTOA: $\sin=\dfrac{\text{Opp}}{\text{Hyp}}$, $\cos=\dfrac{\text{Adj}}{\text{Hyp}}$, "
        r"$\tan=\dfrac{\text{Opp}}{\text{Adj}}$ — the same three ratios work for every right-angled "
        "triangle, whatever its size, because similar triangles always keep the same side ratios.",
        "To find a missing SIDE: identify which two sides the given angle connects, pick the "
        "matching ratio, then rearrange for the unknown.",
        r"To find a missing ANGLE: once you know the ratio of two sides, use the INVERSE trig "
        r"function ($\sin^{-1}$, $\cos^{-1}$, $\tan^{-1}$) to get back to the angle itself.",
    ],
    formulas=[
        r"$$\sin\theta=\dfrac{\text{opposite}}{\text{hypotenuse}}, \quad "
        r"\cos\theta=\dfrac{\text{adjacent}}{\text{hypotenuse}}, \quad "
        r"\tan\theta=\dfrac{\text{opposite}}{\text{adjacent}}$$",
    ],
    visual_explanation=(
        "Draw a right-angled triangle with the right angle marked, and pick one of the other two "
        "angles to call $\\theta$. The longest side, opposite the right angle, is always the "
        "hypotenuse. Of the two remaining sides, the one touching $\\theta$ (that isn't the "
        "hypotenuse) is the adjacent side, and the one directly across from $\\theta$ is the "
        "opposite side — relabel these two if you switch which angle you're using."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "A right-angled triangle has a hypotenuse of 12 cm and one angle of 35°. Find the "
            "length of the side opposite this angle, to 1 decimal place."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$\\theta=35°,\\ \\text{hyp}=12,\\ \\text{want: opposite}$",
                "explanation": "The angle connects the hypotenuse and the unknown opposite side — that pairing is sine.",
            },
            {
                "step_number": 2,
                "work": "$\\sin(35°)=\\dfrac{\\text{opp}}{12}$",
                "explanation": "Write SOHCAHTOA's sine ratio with the known values substituted in.",
            },
            {
                "step_number": 3,
                "work": "$\\text{opp}=12\\sin(35°)$",
                "explanation": "Rearrange to make the unknown side the subject.",
            },
            {
                "step_number": 4,
                "work": "$\\text{opp}=12\\times0.5736\\ldots\\approx6.9\\text{ cm}$",
                "explanation": "Evaluate on a calculator (degree mode) and round to 1 decimal place.",
            },
        ],
        "result": "$$\\text{opposite}\\approx6.9\\text{ cm (1 d.p.)}$$",
    },
    why_the_method_works=(
        "Any two right-angled triangles with the same angle $\\theta$ are similar (they have the "
        "same three angles), and similar triangles always keep the same ratio between "
        "corresponding sides no matter how big or small they are drawn. That's precisely why "
        r"$\sin\theta$, $\cos\theta$, and $\tan\theta$ can be looked up as fixed numbers for a "
        "given angle — they describe a ratio the triangle's actual size never changes."
    ),
    common_mistakes=[
        "Labelling opposite/adjacent relative to the wrong angle — these two labels swap if you "
        "switch which non-right angle you're using.",
        "Leaving the calculator in radian mode instead of degree mode (or vice versa), producing a "
        "wildly wrong numeric answer with no error message.",
        r"Rearranging the ratio equation incorrectly — writing $\text{opp}=\dfrac{12}{\sin(35°)}$ "
        r"instead of $\text{opp}=12\sin(35°)$.",
        "Forgetting an inverse trig function is needed to find an ANGLE from a ratio, and instead "
        "treating the ratio itself as the answer.",
    ],
    exam_tips=[
        "Draw and label the triangle first: mark the hypotenuse (opposite the right angle), then "
        "opposite/adjacent relative to the angle you're actually using.",
        "Use SOHCAHTOA to pick the ratio: cover the side you want to find and see which ratio uses "
        "the two sides/angle you already know.",
        "Sanity-check every answer: the hypotenuse must always be the longest side of the triangle.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: confirm degree mode first (check the status bar shows 'D', or "
        "SHIFT MENU/SETUP → Angle Unit → Degree) before using sin/cos/tan or their SHIFT "
        "(inverse) versions — the single most common cause of a wrong trig answer is the wrong "
        "angle mode."
    ),
    memory_trick=(
        "\"SOHCAHTOA\" — say it as one word, like a name: SOH-CAH-TOA. Sin-Opposite-Hypotenuse, "
        "Cos-Adjacent-Hypotenuse, Tan-Opposite-Adjacent, in that order."
    ),
    quick_practice={
        "prompt": "A right-angled triangle has a side of 8 cm adjacent to a 50° angle. Find the hypotenuse, to 1 decimal place.",
        "answer": "$$\\text{hypotenuse}\\approx12.4\\text{ cm (1 d.p.)}$$",
    },
    challenge_question={
        "prompt": (
            "A 6 m ladder leans against a wall, reaching 5.2 m up the wall. Find the angle the "
            "ladder makes with the ground, to 1 decimal place."
        ),
        "answer": "$$\\theta\\approx60.1° \\text{ (1 d.p.)}$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: 12*sin(35 deg)=6.8829... rounds to 6.9. Quick practice: "
        "8/cos(50 deg)=12.4458... rounds to 12.4. Challenge: asin(5.2/6) in degrees = 60.0736... "
        "rounds to 60.1.",
    ],
)
