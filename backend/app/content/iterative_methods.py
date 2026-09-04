"""Nineteenth notes topic, last in the batch completing the core "Number and
Algebra" GCSE/IGCSE syllabus area (see standard_form.py's docstring for the
batch context). Scoped deliberately to GCSE Higher-style fixed-point
iteration (x_{n+1}=g(x_n), from rearranging f(x)=0 into x=g(x)) — NOT
Newton-Raphson, which needs derivatives and belongs in a future
calculus/numerical-methods page instead. Every iteration value below was
computed with Python (not hand-calculated) and independently re-verified in
tests/test_notes_content.py by re-running the same iteration formula.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
]

ITERATIVE_METHODS = NoteContent(
    topic_title="Iterative Methods for Solving Equations",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="challenging",
    why_it_matters=(
        "Most equations you'll ever meet outside a textbook don't factorise or have a neat "
        "formula — iteration finds a solution to as many decimal places as you like anyway, by "
        "repeating one simple calculation over and over until the answer settles down."
    ),
    key_ideas=[
        r"To show $f(x)=0$ has a root between $x=a$ and $x=b$, show $f(a)$ and $f(b)$ have "
        "opposite signs — a continuous curve joining a negative value to a positive one must cross "
        "zero somewhere in between.",
        r"An iteration formula $x_{n+1}=g(x_n)$ comes from rearranging $f(x)=0$ into the form "
        "$x=g(x)$.",
        "Starting from a given $x_0$, repeatedly feed each output back in as the next input; the "
        "values should settle down (\"converge\") toward the root.",
        "Keep at least one extra decimal place throughout the iteration itself, and only round to "
        "the number of decimal places the question actually asks for on the FINAL answer.",
    ],
    formulas=[
        r"$$x_{n+1}=g(x_n)$$",
    ],
    visual_explanation=(
        "Plot $y=f(x)$ between $x=a$ and $x=b$: one end sits below the $x$-axis, the other above "
        "it, so the curve must cross zero somewhere between them — that crossing point is the root "
        "the iteration is chasing. Each iteration step nudges $x_n$ a little closer to that "
        "crossing point; plotted as a table, successive values crowd closer and closer together as "
        r"$n$ increases, exactly as in the worked example's $x_1,x_2,x_3$ below."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "Show that $x^3-x-1=0$ has a root between $x=1$ and $x=2$, then use the iteration "
            "$x_{n+1}=\\sqrt[3]{x_n+1}$ with $x_0=1.5$ to find $x_3$, giving your answer to 3 "
            "decimal places."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$f(1)=1^3-1-1=-1, \\quad f(2)=2^3-2-1=5$",
                "explanation": "Evaluate $f(x)=x^3-x-1$ at both ends of the interval.",
            },
            {
                "step_number": 2,
                "work": "$f(1)<0 \\text{ and } f(2)>0$",
                "explanation": "A sign change: since $f$ is continuous, it must cross zero somewhere between $x=1$ and $x=2$.",
            },
            {
                "step_number": 3,
                "work": "$x_1=\\sqrt[3]{1.5+1}=\\sqrt[3]{2.5}\\approx1.35721$",
                "explanation": "Substitute $x_0=1.5$ into the iteration formula.",
            },
            {
                "step_number": 4,
                "work": "$x_2=\\sqrt[3]{1.35721+1}\\approx1.33086$",
                "explanation": "Feed $x_1$ back in as the next input.",
            },
            {
                "step_number": 5,
                "work": "$x_3=\\sqrt[3]{1.33086+1}\\approx1.32588$",
                "explanation": "Repeat once more to get $x_3$.",
            },
        ],
        "result": "$$x_3\\approx1.326 \\text{ (3 d.p.)}$$",
    },
    why_the_method_works=(
        r"Rearranging $f(x)=0$ into $x=g(x)$ means any solution of the original equation is also a "
        r"point where the curve $y=g(x)$ meets the line $y=x$ — a 'fixed point' that maps to "
        "itself. For a well-chosen $g$, repeatedly applying it acts like a contraction that pulls "
        "each guess closer to that fixed point than the guess before it, which is exactly why the "
        "$x_n$ values settle down toward the root instead of wandering off."
    ),
    common_mistakes=[
        r"Rearranging $f(x)=0$ into $x=g(x)$ incorrectly — an algebra slip here invalidates every "
        "iteration that follows.",
        "Rounding too early during the iteration itself, which can drift the final answer off by "
        "enough to change the last decimal place.",
        "Forgetting to actually show the sign change ($f(a)$ and $f(b)$ with opposite signs) when "
        "a \"show that a root lies between...\" part is asked for separately.",
        "Starting from the wrong $x_0$ — always the exact value stated in the question, never the "
        "interval's midpoint or a guessed value.",
    ],
    exam_tips=[
        "Show every $x_n$ value explicitly, not just the final answer — the method is marked step "
        "by step, one iteration at a time.",
        "State clearly which decimal place your final answer is rounded to, exactly as the "
        "question asks.",
        "If successive iterations aren't getting closer together, that's a strong sign the "
        "rearrangement was set up wrong — stop and check before continuing.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: type the iteration formula using the ANS button (e.g. "
        "$(\\text{ANS}+1)^{\\wedge}(1\\div3)$), enter the starting value, then press $=$ "
        "repeatedly — each press generates the next $x_n$ automatically, far faster than "
        "retyping the formula by hand each time."
    ),
    memory_trick=(
        "\"Sign, start, spin\" — check the sign change first, start from the given $x_0$, then "
        "spin the iteration formula round and round, feeding each output straight back in as the "
        "next input."
    ),
    quick_practice={
        "prompt": (
            "Show that $x^3-3x-4=0$ has a root between $x=2$ and $x=3$, then use "
            "$x_{n+1}=\\sqrt[3]{3x_n+4}$ with $x_0=2$ to find $x_2$, giving your answer to 3 "
            "decimal places."
        ),
        "answer": "$$x_2\\approx2.187 \\text{ (3 d.p.)}$$",
    },
    challenge_question={
        "prompt": (
            "Show that $x^3-2x-5=0$ has a root between $x=2$ and $x=3$, then use "
            "$x_{n+1}=\\sqrt[3]{2x_n+5}$ with $x_0=2$ to find $x_3$, giving your answer to 3 "
            "decimal places."
        ),
        "answer": "$$x_3\\approx2.094 \\text{ (3 d.p.)}$$",
    },
    verified=True,
    verification_notes=[
        "Every iteration value was computed with Python (not hand-calculated) and independently "
        "re-run in tests/test_notes_content.py: x^3-x-1 with x0=1.5 gives x1=1.357209, "
        "x2=1.330861, x3=1.325884 (rounds to 1.326); the true root (SymPy nsolve) is 1.324718, "
        "confirming convergence in the right direction. x^3-3x-4 with x0=2 gives x2=2.187206 "
        "(rounds to 2.187). x^3-2x-5 with x0=2 gives x3=2.094217 (rounds to 2.094). Sign changes "
        "f(1)<0<f(2), f(2)<0<f(3), f(2)<0<f(3) confirmed by direct evaluation in each case.",
    ],
)
