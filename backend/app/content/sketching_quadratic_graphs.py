"""Thirteenth notes topic, third in the Quadratics bucket alongside
completing_the_square.py and quadratic_formula_and_discriminant.py.
Authored directly rather than via the live app/services/notes_service.py
Gemini pipeline (same free-tier quota reasoning as the other topic), but
held to the same bar: every coordinate in the worked example, quick
practice, and challenge question is independently re-derived and checked
with SymPy in tests/test_notes_content.py.

Distinct from quadratic_formula_and_discriminant.py on purpose: that page
is about SOLVING ax^2+bx+c=0 for its roots; this one is about the separate
skill of sketching the whole curve from its key features (shape, intercepts,
vertex) — a mark-schemed skill in its own right on GCSE/A-Level/IB papers,
which is why it gets its own page rather than being folded into the other
one. The worked example and challenge deliberately cover both an a>0 and an
a<0 case, since the sign of a is the first thing this topic asks a student
to read off correctly.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.GCSE_IGCSE.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

SKETCHING_QUADRATIC_GRAPHS = NoteContent(
    topic_title="Sketching Quadratic Graphs",
    topic="Quadratics",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "A good sketch is often worth as many marks as solving the equation itself — examiners "
        "want to see the $y$-intercept, both roots, and the vertex clearly labelled, not a "
        "vaguely curved line. Four quick pieces of information are enough to pin down the whole "
        "shape, no table of values required."
    ),
    key_ideas=[
        r"The sign of $a$ decides the shape: $a>0$ gives a 'u'-shaped curve with a minimum, "
        r"$a<0$ gives an 'n'-shaped curve with a maximum.",
        r"The $y$-intercept is always $(0,c)$ — read it straight off the equation, no working needed.",
        "The roots (where the curve crosses the $x$-axis) come from solving $y=0$, by factorising "
        "or the quadratic formula.",
        r"The vertex sits exactly halfway between the two roots horizontally — average them to get "
        "its $x$-coordinate, then substitute back in for its $y$-coordinate.",
        "If the discriminant is negative there are no real roots at all, so the whole curve sits "
        "entirely above or below the $x$-axis, decided by the sign of $a$.",
    ],
    formulas=[
        r"$$x_{\text{vertex}} = \dfrac{x_1+x_2}{2} = -\dfrac{b}{2a} \quad (x_1,x_2 \text{ the roots})$$",
        r"$$y\text{-intercept} = (0,\,c)$$",
    ],
    visual_explanation=(
        "Four landmarks, plotted in this order, are all a sketch needs: first the $y$-intercept "
        "on the vertical axis; then the two roots on the horizontal axis (or, if there are none, a "
        "note that the curve stays entirely above/below the axis); then the vertex, found by "
        "averaging the roots' $x$-coordinates and substituting back in. Join all of it with one "
        "smooth symmetric curve — never straight lines — using the vertical line through the "
        "vertex as a mirror line for the rest of the shape."
    ),
    graph={
        "a": 1, "b": -2, "c": -3,
        "x_min": -2, "x_max": 4, "y_min": -5, "y_max": 6,
        "vertex": {"x": 1, "y": -4, "label": "VERTEX (1, -4)"},
        "roots": [
            {"x": -1, "y": 0, "label": "x = -1"},
            {"x": 3, "y": 0, "label": "x = 3"},
        ],
        "y_intercept": {"x": 0, "y": -3, "label": "(0, -3)"},
        "axis_of_symmetry_x": 1,
    },
    worked_example={
        "prompt": "Sketch the graph of $y=x^2-2x-3$, showing the coordinates of the $y$-intercept, both roots, and the vertex.",
        "steps": [
            {
                "step_number": 1,
                "work": "$a=1,\\ b=-2,\\ c=-3$",
                "explanation": "Identify the coefficients — since $a=1>0$, the curve opens upward (a 'u' shape) with a minimum turning point.",
            },
            {
                "step_number": 2,
                "work": "$y\\text{-intercept} = (0,-3)$",
                "explanation": "The $y$-intercept is always $(0,c)$.",
            },
            {
                "step_number": 3,
                "work": "$x^2-2x-3=(x-3)(x+1) \\implies x=3 \\text{ or } x=-1$",
                "explanation": "Set $y=0$ and factorise to find where the curve crosses the $x$-axis.",
            },
            {
                "step_number": 4,
                "work": "$x_{\\text{vertex}} = \\dfrac{3+(-1)}{2} = 1$",
                "explanation": "Average the two roots to get the vertex's $x$-coordinate — the axis of symmetry.",
            },
            {
                "step_number": 5,
                "work": "$y = (1)^2-2(1)-3 = -4 \\implies \\text{vertex } (1,-4)$",
                "explanation": "Substitute that $x$-value back into the original equation for the vertex's $y$-coordinate.",
            },
        ],
        "result": "$$y\\text{-intercept } (0,-3), \\quad \\text{roots } x=-1,\\,3, \\quad \\text{vertex } (1,-4)$$",
    },
    why_the_method_works=(
        "A quadratic's graph is always a single smooth, symmetric curve — never anything jagged or "
        "multi-humped — because it's a continuous function with one turning point. That symmetry is "
        "exactly why averaging the two roots lands on the vertex: the curve is a mirror image of "
        "itself across the vertical line through the turning point, so the roots (both at height "
        "$y=0$) must sit the same horizontal distance from it on each side."
    ),
    common_mistakes=[
        "Joining the plotted points with straight line segments instead of one smooth curve.",
        r"Getting the vertex $x$-coordinate wrong by forgetting the minus sign in $x=-\dfrac{b}{2a}$, "
        "or by averaging the wrong pair of numbers.",
        "Drawing an upward-opening curve out of habit even when $a<0$ — always check the sign of "
        "$a$ first, before plotting anything.",
        "Trying to plot two $x$-intercepts when the discriminant is negative — there simply aren't "
        "any real roots to plot in that case.",
    ],
    exam_tips=[
        "Label every coordinate the question asks for directly on the sketch ($y$-intercept, roots, "
        "vertex) — an unlabelled curve, even if perfectly shaped, drops easy marks.",
        "A 'sketch' means show the correct shape and key features, not a to-scale plot from a table "
        "of values — don't waste time computing extra points you don't need.",
        "Once you have the vertex and one other point, its mirror image across the axis of symmetry "
        "is a second point for free, useful for a sanity check.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: plot the equation in the Graph app, then use G-Solv → ROOT, MIN/MAX, "
        "and Y-ICPT to confirm each key feature numerically — good for checking a hand-drawn sketch, "
        "but exams still expect the coordinates found and labelled algebraically."
    ),
    memory_trick=(
        "\"Y, X, middle\" — plot the Y-intercept first, the X-intercepts (roots) next, then the "
        "vertex sits exactly in the MIDDLE of the roots, horizontally."
    ),
    quick_practice={
        "prompt": "Sketch $y=x^2-5x+4$, showing the $y$-intercept, both roots, and the vertex.",
        "answer": r"$$y\text{-intercept } (0,4), \quad \text{roots } x=1,\,4, \quad \text{vertex } (2.5,\,-2.25)$$",
    },
    challenge_question={
        "prompt": "Sketch $y=-2x^2+8x-6$, showing the $y$-intercept, both roots, and the vertex (harder: $a<0$).",
        "answer": r"$$y\text{-intercept } (0,-6), \quad \text{roots } x=1,\,3, \quad \text{vertex } (2,\,2) \text{ (maximum, since } a<0\text{)}$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: for x^2-2x-3, x=-1 and x=3 both give y=0, x=0 gives "
        "y=-3, and x=1 gives y=-4 — the graph's vertex/roots/y-intercept were also re-derived from "
        "a=1,b=-2,c=-3 via verify_quadratic_graph_spec. Quick practice (x^2-5x+4): x=1,4 give y=0, "
        "x=0 gives y=4, x=2.5 gives y=-2.25. Challenge (-2x^2+8x-6): x=1,3 give y=0, x=0 gives "
        "y=-6, x=2 gives y=2 (see tests/test_notes_content.py).",
    ],
)
