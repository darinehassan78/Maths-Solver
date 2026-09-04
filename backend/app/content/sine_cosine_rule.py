"""Fortieth notes topic overall, and the second in the Trigonometry
bucket (after right_angled_trigonometry.py). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning) in response to a gap-analysis pass over the user's own resource
library (Edexcel IGCSE spec, CorbettMaths, IB lecture notes), which flagged
this as a high-priority gap. Every numeric answer below was computed with
Python, not by hand, and independently re-verified in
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

SINE_COSINE_RULE = NoteContent(
    topic_title="Sine Rule, Cosine Rule & Area of a Triangle",
    topic="Trigonometry",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "SOHCAHTOA only works inside a right angle — the sine rule, cosine rule, and the "
        r"$\tfrac12ab\sin C$ area formula extend trigonometry to EVERY triangle, right-angled or "
        "not, which is most of them. Navigation, surveying, and any real triangle you'd actually "
        "measure in the field rely on these three tools."
    ),
    key_ideas=[
        r"Sine rule: $\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}$ — use when you know "
        "two angles and a side, or two sides and a non-included angle.",
        r"Cosine rule: $a^2=b^2+c^2-2bc\cos A$ — use when you know all three sides, or two sides "
        "and the INCLUDED angle between them.",
        r"Area of a triangle: $\text{Area}=\tfrac12ab\sin C$ — use when you know two sides and "
        "the included angle, with no need to find the height first.",
        "In every case, the side/angle labelling is consistent: side $a$ is always opposite angle "
        "$A$, side $b$ opposite angle $B$, and so on.",
    ],
    formulas=[
        r"$$\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}$$",
        r"$$a^2=b^2+c^2-2bc\cos A$$",
        r"$$\text{Area}=\tfrac12ab\sin C$$",
    ],
    visual_explanation=(
        "Label a triangle's three sides $a,b,c$ opposite their matching angles $A,B,C$. If the "
        "known information sits neatly opposite each other (an angle and its opposite side), "
        "reach for the sine rule. If the known information is 'wrapped around' one angle (two "
        "sides squeezing an angle between them, or three sides with no angle at all), reach for "
        "the cosine rule instead — it's built specifically for that 'included angle' situation."
    ),
    graph=None,
    worked_example={
        "prompt": "In triangle $ABC$, $a=7$ cm, $b=9$ cm, and angle $C=40°$. Find the length of side $c$, to 1 decimal place.",
        "steps": [
            {
                "step_number": 1,
                "work": "$a=7,\\ b=9,\\ C=40°, \\text{ want } c$",
                "explanation": "Two sides and the INCLUDED angle between them are known — this is a cosine rule setup.",
            },
            {
                "step_number": 2,
                "work": "$c^2=7^2+9^2-2(7)(9)\\cos(40°)$",
                "explanation": "Substitute into the cosine rule, using $c^2=a^2+b^2-2ab\\cos C$ (the version matching the known angle $C$).",
            },
            {
                "step_number": 3,
                "work": "$c^2=49+81-126\\cos(40°)\\approx33.49$",
                "explanation": "Evaluate on a calculator (degree mode).",
            },
            {
                "step_number": 4,
                "work": "$c=\\sqrt{33.49}\\approx5.8$",
                "explanation": "Square-root both sides and round to 1 decimal place.",
            },
        ],
        "result": "$$c\\approx5.8\\text{ cm (1 d.p.)}$$",
    },
    why_the_method_works=(
        "The cosine rule is Pythagoras' theorem with a correction term built in: drop a "
        "perpendicular from one vertex to split the triangle into two right-angled triangles, "
        "apply Pythagoras to each, and the extra $-2bc\\cos A$ term is exactly what accounts for "
        "the angle not being $90°$. When $A=90°$, $\\cos A=0$ and the formula collapses back to "
        "plain Pythagoras — the cosine rule is a strict generalisation of it, not a separate idea."
    ),
    common_mistakes=[
        "Using the cosine rule when the sine rule would work (or vice versa) — check whether the "
        "known angle sits BETWEEN the two known sides (cosine rule) or opposite a known side "
        "(sine rule) before starting.",
        r"Forgetting the minus sign in the cosine rule, writing $a^2=b^2+c^2+2bc\cos A$.",
        "Mislabelling which side is opposite which angle, especially when the triangle isn't "
        "drawn with the 'obvious' orientation.",
        r"Using $\tfrac12ab\sin C$ with an angle that ISN'T actually the included angle between "
        "sides $a$ and $b$.",
    ],
    exam_tips=[
        "Sketch and label the triangle first, marking exactly what's known — this makes choosing "
        "between sine rule, cosine rule, and the area formula almost automatic.",
        "When using the cosine rule to find an ANGLE, rearrange to "
        r"$\cos A=\dfrac{b^2+c^2-a^2}{2bc}$ first — trying to solve for the angle from the "
        "unrearranged version is far more error-prone.",
        "The sine rule can give two possible answers for an angle (the 'ambiguous case') when "
        "using it to find an angle from a side — always sanity-check against the given diagram.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: confirm degree mode first, then substitute directly into whichever "
        "rule applies — there's no dedicated triangle-solver, so showing the correct rule and "
        "substitution is where the marks are."
    ),
    memory_trick=(
        "\"Squeezed between: cosine. Opposite each other: sine.\" — if the known angle is "
        "sandwiched between two known sides, use the cosine rule; if it sits opposite a known "
        "side, use the sine rule."
    ),
    quick_practice={
        "prompt": "In triangle $ABC$, $a=8$, $b=10$, $c=6$. Find the size of angle $A$, to 1 decimal place.",
        "answer": "$$A\\approx53.1°\\text{ (1 d.p.)}$$",
    },
    challenge_question={
        "prompt": "In triangle $ABC$, $a=11$ cm, $b=14$ cm, and the included angle $C=63°$. Find the area of the triangle, to 1 decimal place.",
        "answer": "$$\\text{Area}\\approx68.6\\text{ cm}^2\\text{ (1 d.p.)}$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: 7**2+9**2-2*7*9*cos(40 deg)=33.49..., sqrt of that "
        "rounds to 5.8. Quick practice: acos((10**2+6**2-8**2)/(2*10*6)) in degrees = 53.13..., "
        "rounds to 53.1. Challenge: 0.5*11*14*sin(63 deg)=68.6075..., rounds to 68.6.",
    ],
)
