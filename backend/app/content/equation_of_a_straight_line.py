"""Twenty-second notes topic overall, and the first in the Coordinate
Geometry bucket (previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every claimed line/point below is independently re-checked in
tests/test_notes_content.py: gradients recomputed from the raw
coordinates, and every point that should lie on a resulting line checked
by direct substitution.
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

EQUATION_OF_A_STRAIGHT_LINE = NoteContent(
    topic_title="Equation of a Straight Line",
    topic="Coordinate Geometry",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "A straight line is fully pinned down by just two pieces of information — its steepness "
        "and one point it passes through — and that same idea underpins coordinate geometry proof "
        "questions, calculus tangent lines, and modelling constant rates of change."
    ),
    key_ideas=[
        r"Gradient measures steepness: $m=\dfrac{y_2-y_1}{x_2-x_1}$ between any two points on the line.",
        r"$y=mx+c$: $m$ is the gradient, $c$ is the $y$-intercept — the value of $y$ when $x=0$.",
        r"Point-gradient form $y-y_1=m(x-x_1)$ builds a line's equation directly from ONE point "
        "and the gradient, without needing to find $c$ first.",
        r"Parallel lines share the same gradient ($m_1=m_2$); perpendicular lines have gradients "
        r"that multiply to $-1$ ($m_1 m_2=-1$), i.e. one is the negative reciprocal of the other.",
        r"The midpoint of $(x_1,y_1)$ and $(x_2,y_2)$ is $\left(\dfrac{x_1+x_2}{2},\,\dfrac{y_1+y_2}{2}\right)$.",
    ],
    formulas=[
        r"$$m=\dfrac{y_2-y_1}{x_2-x_1}$$",
        r"$$y=mx+c$$",
        r"$$y-y_1=m(x-x_1)$$",
    ],
    visual_explanation=(
        "Picture a line climbing across the grid: gradient is 'rise over run' — how far up you go "
        "for every step across. A gradient of 2 means climbing 2 units for every 1 unit moved "
        "right; a gradient of $-\\tfrac13$ means falling gently. Two lines are parallel when they "
        "climb at the exact same rate, and perpendicular when one climbs as steeply as the other "
        "falls, rotated a quarter turn — which is exactly what the negative-reciprocal gradient "
        "relationship captures algebraically."
    ),
    graph=None,
    worked_example={
        "prompt": "Find the equation of the straight line passing through $(1,2)$ and $(5,10)$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$m=\\dfrac{10-2}{5-1}=\\dfrac{8}{4}=2$",
                "explanation": "Compute the gradient from the two given points.",
            },
            {
                "step_number": 2,
                "work": "$y-2=2(x-1)$",
                "explanation": "Substitute the gradient and one point (here $(1,2)$) into point-gradient form.",
            },
            {
                "step_number": 3,
                "work": "$y-2=2x-2$",
                "explanation": "Expand the right-hand side.",
            },
            {
                "step_number": 4,
                "work": "$y=2x$",
                "explanation": "Simplify — the constants cancel, so the $y$-intercept happens to be 0.",
            },
        ],
        "result": "$$y=2x$$",
    },
    why_the_method_works=(
        "A straight line's defining property is that its gradient is the SAME between any two "
        "points on it — that's what makes it straight rather than curved. Point-gradient form "
        r"$y-y_1=m(x-x_1)$ is just that constant-gradient condition written algebraically: "
        r"$\dfrac{y-y_1}{x-x_1}=m$ for ANY point $(x,y)$ on the line, rearranged to avoid dividing "
        "by $x-x_1$."
    ),
    common_mistakes=[
        "Swapping the order of coordinates in the gradient formula inconsistently — e.g. computing "
        r"$\dfrac{y_2-y_1}{x_1-x_2}$, which flips the sign.",
        r"Confusing the perpendicular gradient rule: perpendicular means $m_2=-\dfrac{1}{m_1}$ "
        "(negative reciprocal), NOT simply the negative of $m_1$.",
        "Forgetting to substitute the point back in correctly, mixing up which coordinate is "
        r"$x_1$ and which is $y_1$ in $y-y_1=m(x-x_1)$.",
        r"Reading off $c$ directly from an equation not yet in $y=mx+c$ form — e.g. misreading "
        r"$2y=4x+6$ as having gradient 4 instead of rearranging to $y=2x+3$ first.",
    ],
    exam_tips=[
        "If given two points, find the gradient first, then use point-gradient form with "
        "whichever point looks easiest to substitute.",
        "For parallel-line questions, the new line's gradient is free — you already know it "
        "matches the original line's; for perpendicular questions, flip and negate that gradient "
        "before doing anything else.",
        "Always rearrange your final answer into the form the question asks for (often "
        r"$y=mx+c$ or $ax+by=c$ with integer coefficients) — an algebraically correct but "
        "differently-formatted answer can still lose a mark.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: plot two points in the Graph app's table, or use the Equation app to "
        "solve simultaneous equations if a line is defined by two conditions — useful for "
        "checking, but exams expect the gradient/point-gradient method shown."
    ),
    memory_trick=(
        "\"Rise over run\" for gradient; \"same, same\" for parallel (same gradient); \"flip and "
        "negate\" for perpendicular — three short phrases cover the whole topic."
    ),
    quick_practice={
        "prompt": "Find the equation of the line perpendicular to $y=3x+1$ that passes through $(6,2)$.",
        "answer": r"$$y=-\dfrac{1}{3}x+4$$",
    },
    challenge_question={
        "prompt": (
            "Find the equation of the perpendicular bisector of the line segment joining "
            "$A(2,-1)$ and $B(8,7)$."
        ),
        "answer": r"$$3x+4y=27$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked: gradient (10-2)/(5-1)=2 recomputed directly from the points; "
        "y=2x passes through both (1,2) and (5,10). Quick practice: gradient of y=3x+1 is 3, "
        "perpendicular gradient -1/3 confirmed by 3*(-1/3)=-1, and (6,2) satisfies "
        "y=-1/3*x+4 exactly. Challenge: midpoint of A,B is (5,3), gradient AB=(7-(-1))/(8-2)=4/3, "
        "perpendicular gradient -3/4, and (5,3) satisfies 3x+4y=27 (15+12=27) "
        "(see tests/test_notes_content.py).",
    ],
)
