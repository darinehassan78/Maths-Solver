"""Thirty-first notes topic overall, and the first in the Mechanics bucket
(previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every numeric answer below was computed with Python, not by
hand, and independently re-verified in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Mechanics as a pure-maths content area (SUVAT, not physics-course
# treatment) sits in A-Level Mathematics' Mechanics component and Edexcel
# IAL's Mechanics units as explicit new syllabus content; American
# curricula cover the same equations within physics/pre-calculus courses.
# Not included for IB AA/AI (mechanics was removed from the current IB DP
# Maths syllabus, no longer core or optional content) or Further
# Mathematics (assumes this as A-Level Mechanics prerequisite).
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

SUVAT_KINEMATICS = NoteContent(
    topic_title="Kinematics: The SUVAT Equations",
    topic="Mechanics",
    curriculum="A-Level Mathematics",
    level="Mechanics",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Four short equations describe the motion of anything moving with constant "
        "acceleration — a dropped ball, a braking car, a launched rocket in its simplest model — "
        "letting you find any one of displacement, velocity, acceleration, or time from the "
        "other three, without needing calculus at all."
    ),
    key_ideas=[
        r"SUVAT letters: $s$ = displacement, $u$ = initial velocity, $v$ = final velocity, "
        r"$a$ = acceleration (constant), $t$ = time.",
        "Four equations link these five quantities; each equation is missing exactly one letter "
        "— pick whichever equation doesn't need the value you weren't given.",
        "These equations only apply when acceleration is CONSTANT throughout the motion — they "
        "don't hold if acceleration changes partway through.",
        "Direction matters: choose one direction as positive at the start, and use negative "
        "values consistently for anything opposite (deceleration, falling vs rising, and so on).",
    ],
    formulas=[
        r"$$v=u+at$$",
        r"$$s=ut+\tfrac12at^2$$",
        r"$$v^2=u^2+2as$$",
        r"$$s=\tfrac12(u+v)t$$",
    ],
    visual_explanation=(
        "Picture a velocity-time graph: a straight line (constant acceleration means constant "
        "gradient) from $u$ up or down to $v$ over time $t$. The gradient of that line is exactly "
        "$a$, and the AREA under it — a trapezium — is the displacement $s$. Every SUVAT equation "
        "is really just reading a different fact off this one picture: the gradient, the "
        "trapezium's area formula, or a combination of the two."
    ),
    graph=None,
    worked_example={
        "prompt": "A car accelerates from rest at $2\\,\\text{m/s}^2$ for 6 seconds. Find the distance travelled.",
        "steps": [
            {
                "step_number": 1,
                "work": "$u=0,\\ a=2,\\ t=6,\\ \\text{want } s$",
                "explanation": "'From rest' means the initial velocity is 0. List the known values and the one you need.",
            },
            {
                "step_number": 2,
                "work": "$s=ut+\\tfrac12at^2$",
                "explanation": "This is the only SUVAT equation that doesn't require $v$, which isn't given.",
            },
            {
                "step_number": 3,
                "work": "$s=(0)(6)+\\tfrac12(2)(6)^2$",
                "explanation": "Substitute the known values.",
            },
            {
                "step_number": 4,
                "work": "$s=0+36=36$",
                "explanation": "Evaluate: $\\tfrac12\\times2\\times36=36$.",
            },
        ],
        "result": "$$s=36\\text{ m}$$",
    },
    why_the_method_works=(
        r"$v=u+at$ comes directly from the definition of constant acceleration: velocity changes "
        r"at a steady rate $a$ every second, so after $t$ seconds it has changed by exactly $at$. "
        r"$s=ut+\tfrac12at^2$ is the area under the velocity-time graph split into a rectangle "
        r"(constant part $u$, area $ut$) and a triangle (the extra speeding-up part, area "
        r"$\tfrac12at\times t$) — adding those two areas together gives the total displacement."
    ),
    common_mistakes=[
        "Mixing up which quantity is missing and picking an equation that needs a value you don't "
        "actually have.",
        "Forgetting a negative sign for deceleration or a downward/upward direction — SUVAT "
        "answers are frequently wrong purely from a sign slip, not a formula error.",
        r"Using $s=ut+\tfrac12at^2$ but forgetting the $\tfrac12$, or squaring $t$ incorrectly.",
        "Applying SUVAT to a situation where the acceleration clearly isn't constant (e.g. "
        "air resistance increasing with speed) — the equations simply don't apply there.",
    ],
    exam_tips=[
        "Write out ALL FIVE letters first (s, u, v, a, t) and fill in what's known, a question "
        "mark for what's wanted, and 'n/a' for whatever the question doesn't mention — this "
        "instantly reveals which equation to use.",
        "Define your positive direction explicitly at the start of the working, especially for "
        "vertical motion problems (thrown/dropped objects) — it prevents sign confusion later.",
        r"If a quantity comes out negative, interpret it physically before writing a final answer "
        "— e.g. a negative velocity might mean 'moving in the opposite direction', not 'the "
        "answer is wrong'.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: rearrange the needed SUVAT equation algebraically first, then use "
        "the calculator purely for the final arithmetic — there's no dedicated SUVAT solver, so "
        "showing the correct equation and substitution is where the marks are."
    ),
    memory_trick=(
        "\"SUVAT: 5 letters, 4 equations, each missing one\" — write the five letters down every "
        "time and cross off the one the question doesn't mention to find your equation instantly."
    ),
    quick_practice={
        "prompt": (
            "A ball is thrown upward at $15\\,\\text{m/s}$. Using $g=9.8\\,\\text{m/s}^2$ as its "
            "deceleration, find its velocity after 2 seconds (take upward as positive)."
        ),
        "answer": "$$v=-4.6\\,\\text{m/s} \\text{ (i.e. } 4.6\\,\\text{m/s downward)}$$",
    },
    challenge_question={
        "prompt": (
            "A train decelerates from $30\\,\\text{m/s}$ to rest over a distance of 225 m. Find "
            "its deceleration."
        ),
        "answer": "$$a=-2\\,\\text{m/s}^2 \\text{ (a deceleration of } 2\\,\\text{m/s}^2\\text{)}$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: 0*6+0.5*2*6**2=36. Quick practice: 15+(-9.8)*2=-4.6. "
        "Challenge: (0**2-30**2)/(2*225)=-2.0.",
    ],
)
