"""Eighth approved notes topic, completing the Algebra batch. Generated via
app/services/notes_service.py — the pipeline's own automated verifier
correctly flagged two real problems this time (verified=false on the raw
generation): a LaTeX typo missing a backslash ("-frac{4}{3}", which
check_latex_wrapping can't catch since there's no backslash at all to
detect — a different bug class from "command present but unwrapped"), and
a wrong/incomplete challenge-question answer. Both independently
re-verified and fixed here.

Also dropped a mismatched graph: the generation plotted y=(2x-1)^2 (a
smooth parabola, via QuadraticGraphSpec) as a stand-in for y=|2x-1|, but
the modulus function is piecewise LINEAR with a sharp corner — its own
visual_explanation text says so ("creates a sharp corner (cusp)"), which a
smooth curve actively contradicts. There's no V-shaped/piecewise-linear
graph component yet (same category of gap as the area-model grid before
one was built) — dropped here (graph=None) rather than show something
wrong; worth a dedicated component if more piecewise-function topics
want one.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AA_HL.value,
]

MODULUS_FUNCTION = NoteContent(
    topic_title="The Modulus Function",
    topic="Algebra",
    curriculum="Edexcel International A-Level",
    level="Pure 3",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "The modulus function shows up constantly wherever a distance or magnitude matters "
        "regardless of direction — error bounds, absolute-value inequalities, and the Argand "
        "diagram's $|z|$ later in complex numbers."
    ),
    key_ideas=[
        "$|x|$ outputs the non-negative magnitude of $x$ — its distance from $0$, ignoring sign.",
        "Graphically, $y=|f(x)|$ reflects any part of $y=f(x)$ below the $x$-axis up above it — "
        "everything already above stays exactly where it is.",
        "A modulus equation $|f(x)|=g(x)$ splits into two cases: $f(x)=g(x)$ and $f(x)=-g(x)$.",
        "Squaring both sides works as a shortcut for $|f(x)|=|g(x)|$ since $|a|^2=a^2$ for any "
        "real $a$ — but always check solutions in the ORIGINAL equation, since squaring can "
        "introduce extraneous ones.",
    ],
    formulas=[
        r"$$|x| = \begin{cases} x & x\ge 0 \\ -x & x<0 \end{cases}$$",
        r"$$|ab|=|a||b| \qquad \left|\dfrac{a}{b}\right|=\dfrac{|a|}{|b|}$$",
        r"$$|x|<a \iff -a<x<a$$",
        r"$$|x|>a \iff x<-a \text{ or } x>a$$",
    ],
    visual_explanation=(
        "For $y=|2x-1|$: sketch the line $y=2x-1$ first, then reflect the part where $x<0.5$ "
        "(where the line is negative) up above the $x$-axis, giving $y=1-2x$ there instead. The "
        "result is a V-shape with its sharp corner (cusp) sitting exactly on the $x$-axis at "
        "$x=0.5$, where the original line crossed zero — a straight-line graph, not a curve."
    ),
    graph=None,
    worked_example={
        "prompt": "Solve $|2x-3|=x+1$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$(2x-3)^2=(x+1)^2$",
                "explanation": "Square both sides to eliminate the modulus bars in one step, instead of splitting into cases.",
            },
            {
                "step_number": 2,
                "work": "$4x^2-12x+9=x^2+2x+1$",
                "explanation": "Expand both sides.",
            },
            {
                "step_number": 3,
                "work": "$3x^2-14x+8=0$",
                "explanation": "Rearrange onto one side to form a standard quadratic.",
            },
            {
                "step_number": 4,
                "work": "$(3x-2)(x-4)=0 \\implies x=\\dfrac23 \\text{ or } x=4$",
                "explanation": "Factorise and solve.",
            },
            {
                "step_number": 5,
                "work": "$x=\\dfrac23: \\ \\left|\\dfrac43-3\\right|=\\dfrac53=\\dfrac23+1 \\checkmark \\qquad x=4: \\ |5|=5=4+1 \\checkmark$",
                "explanation": "Check both solutions in the ORIGINAL (unsquared) equation — squaring can introduce extraneous roots, so this step is essential, not optional.",
            },
        ],
        "result": "$$x=\\dfrac23 \\text{ or } x=4$$",
    },
    why_the_method_works=(
        "Squaring works because $|a|^2=a^2$ for every real $a$ — the modulus bars vanish "
        "automatically once both sides are squared. But squaring is not reversible: it can turn "
        "a false equation into a true one (e.g. it can't distinguish $a=b$ from $a=-b$), so any "
        "solution found this way must be checked against the original, unsquared equation."
    ),
    common_mistakes=[
        "Forgetting to check solutions in the original equation after squaring — this misses "
        "extraneous roots that the squared equation accepts but the original doesn't.",
        "Reflecting $y=f(x)$ across the $y$-axis instead of the $x$-axis when sketching "
        "$y=|f(x)|$ — the reflection is always vertical (flipping negative $y$-values), never "
        "horizontal.",
        "Solving $|f(x)|=g(x)$ by only considering $f(x)=g(x)$ and missing the second case "
        "$f(x)=-g(x)$.",
    ],
    exam_tips=[
        "When sketching $y=|f(x)|$, always label the cusp's coordinates and the $y$-intercept "
        "clearly — examiners look for both.",
        "If an inequality gets messy, sketch both sides on the same axes and read off the "
        "intersection points — it turns algebra into a visual comparison.",
        "For $|f(x)|<a$ or $|f(x)|>a$, convert to the equivalent double/split inequality "
        "immediately rather than trying to reason about the modulus directly.",
    ],
    calculator_guidance=(
        "On a GDC: graph $y_1=|2x-3|$ and $y_2=x+1$ together and use the intersect tool to "
        "confirm your analytical solutions numerically."
    ),
    memory_trick=(
        "Modulus bars are an “abs-crusher” — anything negative that goes in comes out with its "
        "minus sign stripped off; anything already positive passes through unchanged."
    ),
    quick_practice={
        "prompt": "Solve $|3x-1|=5$.",
        "answer": "$$x=2 \\text{ or } x=-\\dfrac43$$",
    },
    challenge_question={
        "prompt": "Find the complete range of values of $x$ satisfying $|x-2|>2x+1$.",
        "answer": "$$x<\\dfrac13$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: (3x-2)(x-4) expands to 3x^2-14x+8, and both "
        "x=2/3 and x=4 satisfy the ORIGINAL equation |2x-3|=x+1 (not just the squared version). "
        "solve(Eq(Abs(3*x-1),5)) confirms {-4/3, 2} for quick practice (the generated answer had "
        "a LaTeX typo, '-frac' missing its backslash, fixed here). "
        "solve_univariate_inequality(Abs(x-2)>2*x+1) confirms x<1/3 for the challenge (the "
        "generated answer was incomplete/wrong) (see tests/test_notes_content.py).",
    ],
)
