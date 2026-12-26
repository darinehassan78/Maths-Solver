"""Sketching polynomials from factored form (zeros, multiplicity, end
behavior, y-intercept) and the reverse: finding a cubic or quartic's
equation from its graph. Written for the American curriculum's Algebra 2 &
Precalculus functions unit (added 2026-11-08 to close a gap: the library
only sketched cubics from an equation). Authored directly; every
intercept, sign check and recovered equation is re-checked with SymPy in
tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.AMERICAN.value,
]

SKETCHING_POLYNOMIALS = NoteContent(
    topic_title="Sketching Polynomials & Finding the Equation from a Graph",
    topic="Functions",
    curriculum="American curriculum",
    level="Algebra 2",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "A factored polynomial tells you exactly where its graph meets the $x$-axis and how it behaves "
        "there. Reading that information both ways (equation to sketch, and sketch to equation) is "
        "one of the most common Algebra 2 exam questions."
    ),
    key_ideas=[
        "Each factor $(x-r)^k$ gives a zero at $x=r$ with multiplicity $k$. Remember the sign flip: "
        "a zero at $x=-3$ comes from the factor $(x+3)$.",
        "Multiplicity 1: the graph crosses the $x$-axis. Multiplicity 2 (any even number): the graph "
        "touches the axis and turns back. Multiplicity 3: the graph crosses but flattens out as it passes.",
        "The degree is the sum of the multiplicities, and the leading coefficient is $a$ times the "
        "leading coefficients of the brackets. Together they give the end behavior.",
        "The $y$-intercept is $P(0)$: substitute $x=0$ into the factored form.",
        "To find an equation from a graph: read the zeros and whether the curve crosses or touches at "
        "each, write $y=a(x-r_1)^{k_1}(x-r_2)^{k_2}\\cdots$, then substitute one more known point "
        "(often the $y$-intercept) to find $a$.",
    ],
    formulas=[
        r"$$y=a(x-r_1)^{k_1}(x-r_2)^{k_2}\cdots(x-r_m)^{k_m}$$",
        r"$$\text{degree}=k_1+k_2+\cdots+k_m$$",
        r"$$a=\dfrac{y_0}{(x_0-r_1)^{k_1}(x_0-r_2)^{k_2}\cdots}\quad\text{using a known point }(x_0,y_0)$$",
    ],
    visual_explanation=(
        "The quartic $y=(x+2)(x-1)^2(x-3)$ crosses the $x$-axis at $-2$ and $3$, touches it at $1$, and "
        "meets the $y$-axis at $-6$."
    ),
    graph=None,
    worked_example={
        "prompt": "Sketch $y=(x+2)(x-1)^2(x-3)$, showing where it meets the axes.",
        "steps": [
            {
                "step_number": 1,
                "work": "Zeros: $x=-2$ (multiplicity 1), $x=1$ (multiplicity 2), $x=3$ (multiplicity 1)",
                "explanation": "Set each factor equal to zero. The squared factor gives a repeated zero.",
            },
            {
                "step_number": 2,
                "work": "Crosses at $-2$ and $3$; touches at $1$",
                "explanation": "Odd multiplicity crosses the axis; even multiplicity touches and turns back.",
            },
            {
                "step_number": 3,
                "work": "$y=(2)(-1)^2(-3)=-6$",
                "explanation": "Substitute $x=0$ to get the $y$-intercept $(0,-6)$.",
            },
            {
                "step_number": 4,
                "work": "Leading term $x\\cdot x^2\\cdot x=x^4$",
                "explanation": "Degree $1+2+1=4$ (even) with a positive leading coefficient, so both ends go up.",
            },
            {
                "step_number": 5,
                "work": "Check: at $x=2$, $y=(4)(1)^2(-1)=-4<0$",
                "explanation": "Between $1$ and $3$ the curve is below the axis, which agrees with touching at $1$ from below and then crossing upward at $3$.",
            },
        ],
        "result": "$$\\text{Starts top-left, crosses at }(-2,0)\\text{, passes through }(0,-6)$$\n"
        "$$\\text{touches }(1,0)\\text{ from below, crosses upward at }(3,0)$$",
    },
    extra_worked_examples=[
        {
            "prompt": "A cubic graph touches the $x$-axis at $x=-1$, crosses it at $x=3$, and passes "
            "through $(0,6)$. Find its equation.",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$y=a(x+1)^2(x-3)$",
                    "explanation": "Touching at $-1$ means a squared factor; crossing at $3$ means a single factor. The degrees add to $3$, a cubic.",
                },
                {
                    "step_number": 2,
                    "work": "$6=a(0+1)^2(0-3)=-3a$",
                    "explanation": "Substitute the known point $(0,6)$.",
                },
                {
                    "step_number": 3,
                    "work": "$a=-2$",
                    "explanation": "A negative $a$ also matches the graph rising on the left and falling on the right.",
                },
            ],
            "result": "$$y=-2(x+1)^2(x-3)$$",
        },
        {
            "prompt": "A cubic graph crosses the $x$-axis at $x=-2$, $x=1$ and $x=4$, and passes through "
            "$(2,8)$. Find its equation.",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$y=a(x+2)(x-1)(x-4)$",
                    "explanation": "Three single zeros, so three single factors.",
                },
                {
                    "step_number": 2,
                    "work": "$8=a(4)(1)(-2)=-8a$",
                    "explanation": "The given point is not the $y$-intercept, but any point on the curve works.",
                },
                {
                    "step_number": 3,
                    "work": "$a=-1$",
                    "explanation": "Solve for $a$.",
                },
            ],
            "result": "$$y=-(x+2)(x-1)(x-4)$$",
        },
    ],
    why_the_method_works=(
        "Near a zero $x=r$, every other factor is roughly a fixed number, so the graph behaves like "
        "$c(x-r)^k$. When $k$ is odd, $(x-r)^k$ changes sign as $x$ passes $r$, so the curve crosses. "
        "When $k$ is even, $(x-r)^k$ never goes negative, so the curve stays on one side and only "
        "touches. To find an equation, the zeros fix every factor, and one extra point fixes the "
        "vertical stretch $a$; without it, $y=(x+1)^2(x-3)$ and $y=-2(x+1)^2(x-3)$ have the same zeros."
    ),
    common_mistakes=[
        "Writing the factor with the wrong sign: a zero at $x=-3$ is $(x+3)$, not $(x-3)$.",
        "Treating a touching point as a single zero, so the equation has the wrong degree and the "
        "graph crosses where it should bounce.",
        "Forgetting $a$: assuming the leading coefficient is $1$ instead of using a known point to find it.",
        "Drawing a turning point exactly at the touching zero but then crossing the axis there.",
    ],
    exam_tips=[
        "Check that your sketch's end behavior matches the degree and the sign of $a$.",
        "Label every intercept with coordinates, for example $(-2,0)$ and $(0,-6)$.",
        "For an equation from a graph, check your answer by substituting a second point you can read from the graph.",
        "Test one $x$-value between two zeros if you are unsure whether the curve is above or below the axis there.",
    ],
    calculator_guidance=(
        "Graph your answer and compare it with the given picture: same zeros, same crossings and touches, "
        "same $y$-intercept.\n"
        "Use the calculator's maximum and minimum tools only if the question asks for turning points; "
        "intercepts come from the factored form."
    ),
    memory_trick=(
        "'Odd goes through, even bounces off.' A single or cubed factor goes through the axis; a squared factor bounces."
    ),
    quick_practice={
        "prompt": "For $y=(x-2)^3(x+1)$, describe what the graph does at each zero, and give the "
        "$y$-intercept and the end behavior.",
        "answer": "$$x=2:\\ \\text{crosses, flattening (multiplicity 3)}$$\n"
        "$$x=-1:\\ \\text{crosses}$$\n"
        "$$(0,-8);\\ \\text{degree 4, both ends up}$$",
    },
    challenge_question={
        "prompt": "A quartic graph touches the $x$-axis at $x=-1$ and at $x=2$, and passes through "
        "$(0,-2)$. Find its equation.",
        "answer": "$$y=-\\tfrac12(x+1)^2(x-2)^2$$",
    },
    verified=True,
    verification_notes=[
        "Checked with SymPy in tests/test_notes_content.py: the zeros and multiplicities of "
        "(x+2)(x-1)^2(x-3), its y-intercept -6 and its value -4 at x=2; the recovered equations "
        "-2(x+1)^2(x-3) through (0,6), -(x+2)(x-1)(x-4) through (2,8), and -1/2(x+1)^2(x-2)^2 "
        "through (0,-2); and the quick-practice intercept (0-2)^3(0+1)=-8.",
    ],
)
