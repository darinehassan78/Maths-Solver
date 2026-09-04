"""Fifty-eighth notes topic overall, and the third in the Functions
bucket (after composite_and_inverse_functions.py and
graph_transformations.py). Part of the batch finishing the gap-analysis
list (see standard_form.py's docstring for the general batch/free-tier-
quota reasoning). Deliberately covers non-quadratic standard graph
families — sketching_quadratic_graphs.py already owns the quadratic case
in full. Every claimed intercept/intersection below is independently
re-checked with SymPy in tests/test_notes_content.py.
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

SKETCHING_STANDARD_GRAPHS = NoteContent(
    topic_title="Sketching Standard Graphs: Cubic, Reciprocal & Exponential",
    topic="Functions",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Recognising a graph's family from its equation — before plotting a single point — is "
        "what lets you sketch confidently and check later algebraic work (like where two curves "
        "cross) against a picture that's already roughly right."
    ),
    key_ideas=[
        r"Cubic ($y=ax^3+\ldots$): an S-shaped curve. Positive $a$: starts bottom-left, ends "
        "top-right. Negative $a$: flips to start top-left, end bottom-right.",
        r"Reciprocal ($y=\dfrac{a}{x}$): two separate curved branches that never touch either "
        r"axis — as $x\to0$, $y\to\pm\infty$; as $x\to\pm\infty$, $y\to0$.",
        r"Exponential ($y=a^x$, $a>1$): always positive, always passes through $(0,1)$, and "
        "never crosses the $x$-axis (a horizontal asymptote at $y=0$).",
        "For any graph family, find the $y$-intercept (substitute $x=0$) and any "
        "$x$-intercepts (solve $y=0$) first — these two facts alone usually pin down enough of "
        "the sketch.",
    ],
    formulas=[
        r"$$y=ax^3+bx^2+cx+d \ (\text{cubic}), \quad y=\dfrac{a}{x} \ (\text{reciprocal}), "
        r"\quad y=a^x \ (\text{exponential})$$",
    ],
    visual_explanation=(
        "A cubic curve bends through up to two 'wiggles' before continuing off in opposite "
        "directions at each end — unlike a parabola, its two ends point in OPPOSITE directions "
        "(one up, one down), never the same way. A reciprocal graph splits into two separate "
        "pieces sitting in opposite quadrants, hugging both axes ever closer without ever "
        "touching them. An exponential graph climbs (or decays) smoothly from near-zero on one "
        "side toward infinity on the other, always staying on one side of the $x$-axis."
    ),
    graph=None,
    worked_example={
        "prompt": "Sketch $y=x^3-4x$, showing where the curve crosses the axes.",
        "steps": [
            {
                "step_number": 1,
                "work": "$x=0 \\implies y=0$",
                "explanation": "Substitute $x=0$ to find the $y$-intercept.",
            },
            {
                "step_number": 2,
                "work": "$x^3-4x=0$",
                "explanation": "Set $y=0$ to find where the curve crosses the $x$-axis.",
            },
            {
                "step_number": 3,
                "work": "$x(x^2-4)=0 \\implies x(x-2)(x+2)=0$",
                "explanation": "Factorise out $x$, then factorise the remaining difference of two squares.",
            },
            {
                "step_number": 4,
                "work": "$x=0,\\ x=2,\\ x=-2$",
                "explanation": "Solve each factor equal to zero.",
            },
        ],
        "result": "$$y\\text{-intercept}=(0,0), \\quad x\\text{-intercepts}=-2,\\,0,\\,2$$",
    },
    why_the_method_works=(
        "Finding intercepts works for every function family for the same reason: a "
        "$y$-intercept is simply asking 'what does the function output at $x=0$', and an "
        r"$x$-intercept is asking 'for which inputs does the function output zero' — factorising "
        "$x^3-4x$ into $x(x-2)(x+2)$ exposes exactly which $x$-values make the overall product "
        "zero, since a product is zero precisely when at least one factor is."
    ),
    common_mistakes=[
        "Sketching a cubic with both ends pointing the same way, like a parabola, instead of "
        "opposite directions.",
        "Drawing a reciprocal graph as one continuous curve through the origin, instead of two "
        "separate branches that never touch either axis.",
        r"Forgetting that $a^x$ is always positive and drawing the exponential curve crossing "
        "below the $x$-axis.",
        "Missing a repeated or negative root when factorising for $x$-intercepts.",
    ],
    exam_tips=[
        "Identify the graph family from the equation's highest power or structure FIRST, before "
        "attempting to find any specific points — this sets your expectations for the overall "
        "shape.",
        "Always find and label the $y$-intercept — it's usually the fastest point to find "
        "(just substitute $x=0$) and is often worth a mark on its own.",
        "For an exponential graph, state the horizontal asymptote explicitly (e.g. $y=0$, or "
        "shifted if the equation has a $+c$ term) — sketches are marked on this feature too.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: plot the equation in the Graph app to confirm the sketched shape "
        "and intercepts — a fast way to check a hand-drawn sketch, though exams still expect the "
        "intercepts found algebraically."
    ),
    memory_trick=(
        "\"Cubic: opposite ends. Reciprocal: never touches. Exponential: always positive.\" — "
        "one defining feature per family, enough to sketch confidently."
    ),
    quick_practice={
        "prompt": "State the equation of the horizontal asymptote of $y=3^x-5$, and find its $y$-intercept.",
        "answer": "$$\\text{asymptote: } y=-5, \\quad y\\text{-intercept}=(0,-4)$$",
    },
    challenge_question={
        "prompt": "Find the coordinates of all points where $y=\\dfrac{6}{x}$ intersects the line $y=x-1$.",
        "answer": "$$(3,2) \\quad \\text{and} \\quad (-2,-3)$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: x**3-4*x factors to exactly x*(x-2)*(x+2), giving "
        "roots -2, 0, 2, and 0**3-4*0=0 confirms the y-intercept. Quick practice: as x tends to "
        "negative infinity, 3**x tends to 0, so the asymptote is y=-5; at x=0, 3**0-5=1-5=-4. "
        "Challenge: solving 6/x=x-1 gives x**2-x-6=0, factoring to (x-3)(x+2)=0, giving x=3 "
        "(y=2) and x=-2 (y=-3), both independently checked against 6/x=y and x-1=y "
        "(see tests/test_notes_content.py).",
    ],
)
