"""Twelfth notes topic, second in the Quadratics bucket alongside
completing_the_square.py. Authored directly rather than via the live
app/services/notes_service.py Gemini pipeline (see the free-tier quota note
in the project's own setup docs — no point spending quota on a page whose
content is this standard/well-defined), but held to the exact same bar:
every number in the worked example, quick practice, and challenge question
is independently re-derived and checked with SymPy in
tests/test_notes_content.py, not just asserted here.

why_the_method_works ties back to completing_the_square.py's own derivation
(the formula falls straight out of completing the square on ax^2+bx+c=0) —
referenced in prose since NoteContent has no generic cross-topic link field
(unlike MethodEntry.see_also_slug on the MethodsGuideContent shape).
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# GCSE/IGCSE Higher tier, Edexcel IAL Pure 1, and domestic A-Level all teach
# the formula and the discriminant as explicit syllabus content. IB AA SL/HL
# and AI SL/HL both use the quadratic formula and reference the discriminant
# in their own Number & Algebra / Functions topics. American Algebra 1/2
# covers both directly. Excludes Further Mathematics and AP Calculus, which
# assume this as prerequisite skill rather than listing it as new content
# (same reasoning as completing_the_square.py).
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

QUADRATIC_FORMULA_AND_DISCRIMINANT = NoteContent(
    topic_title="The Quadratic Formula & the Discriminant",
    topic="Quadratics",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Not every quadratic factorises nicely — the quadratic formula solves ANY quadratic, "
        "every time, no guessing required. Its engine room, the discriminant, also tells you how "
        "many real solutions an equation has before you even solve it, which is exactly what "
        "'show that this equation has no real roots'-style exam questions are testing."
    ),
    key_ideas=[
        r"For any $ax^2+bx+c=0$ with $a\neq 0$: $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$.",
        r"The discriminant $\Delta=b^2-4ac$ is just the bit under the square root — its sign, "
        "not its exact value, is what tells you about the roots.",
        r"$\Delta>0$: two distinct real roots (the parabola crosses the $x$-axis twice). "
        r"$\Delta=0$: one repeated root (the parabola just touches the $x$-axis). "
        r"$\Delta<0$: no real roots (the parabola never meets the $x$-axis at all).",
        "The formula works even when the equation doesn't factorise over the integers — that's "
        "precisely the situation it's built for.",
    ],
    formulas=[
        r"$$x = \dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$$",
        r"$$\Delta = b^2-4ac$$",
    ],
    visual_explanation=(
        "Picture three parabolas with the same shape but shifted up or down. One dips below the "
        "$x$-axis and comes back up, crossing it at two clearly separate points — that's "
        r"$\Delta>0$. One is nudged up just enough that its lowest point sits exactly ON the "
        r"$x$-axis, touching but not crossing — that's $\Delta=0$, a repeated root, and the "
        "worked example below is this exact case's opposite (a comfortably positive $\\Delta$ "
        "with two roots either side of the vertex). The third is nudged up further still and "
        r"floats entirely above the $x$-axis, never touching it — that's $\Delta<0$, no real "
        "roots at all."
    ),
    graph={
        "a": 2, "b": -7, "c": 3,
        "x_min": -0.5, "x_max": 4, "y_min": -4, "y_max": 6,
        "vertex": {"x": 1.75, "y": -3.125, "label": "VERTEX (1.75, -3.125)"},
        "roots": [
            {"x": 0.5, "y": 0, "label": "x = 0.5"},
            {"x": 3, "y": 0, "label": "x = 3"},
        ],
        "y_intercept": {"x": 0, "y": 3, "label": "(0, 3)"},
        "axis_of_symmetry_x": 1.75,
    },
    worked_example={
        "prompt": "Solve $2x^2-7x+3=0$ using the quadratic formula.",
        "steps": [
            {
                "step_number": 1,
                "work": "$a=2,\\ b=-7,\\ c=3$",
                "explanation": "Identify the coefficients in standard form $ax^2+bx+c=0$, keeping track of signs.",
            },
            {
                "step_number": 2,
                "work": "$\\Delta = (-7)^2-4(2)(3) = 49-24 = 25$",
                "explanation": "Compute the discriminant first — since $25>0$, we already know to expect two distinct real roots.",
            },
            {
                "step_number": 3,
                "work": "$x = \\dfrac{-(-7)\\pm\\sqrt{25}}{2(2)} = \\dfrac{7\\pm5}{4}$",
                "explanation": "Substitute $a$, $-b$, and $\\sqrt{\\Delta}$ into the formula. Note $-b=-(-7)=7$.",
            },
            {
                "step_number": 4,
                "work": "$x = \\dfrac{7+5}{4}=3 \\quad \\text{or} \\quad x=\\dfrac{7-5}{4}=0.5$",
                "explanation": "Evaluate the $+$ and $-$ cases separately to get both roots.",
            },
        ],
        "result": "$$x=3 \\quad \\text{or} \\quad x=0.5$$",
    },
    why_the_method_works=(
        "The formula isn't a separate trick — it's completing the square (see the Completing the "
        "Square notes) done once, in general, for every $a$, $b$, $c$ at the same time. Dividing "
        r"$ax^2+bx+c=0$ by $a$ and completing the square on $x^2+\tfrac{b}{a}x$ leads straight to "
        r"$\left(x+\tfrac{b}{2a}\right)^2=\tfrac{b^2-4ac}{4a^2}$; square-rooting both sides and "
        "rearranging for $x$ produces exactly the formula above — which is also why a real square "
        "root only exists, and hence real solutions only exist, when $b^2-4ac\\ge 0$."
    ),
    common_mistakes=[
        "Forgetting the $\\pm$: writing only one value of $x$ instead of two.",
        "Sign slips substituting a negative $b$ — with $b=-7$, the formula needs $-b=7$, not $-7$.",
        "Only dividing part of the numerator by $2a$: the ENTIRE $-b\\pm\\sqrt{b^2-4ac}$ must sit "
        "over $2a$, not just the square-root term.",
        "Reading $\\Delta<0$ as 'the equation is wrong' rather than 'no real roots' — the equation "
        "is fine, it simply doesn't cross the $x$-axis.",
    ],
    exam_tips=[
        "For a 'show that/find the values of $k$ for which this equation has equal/no real roots' "
        "question, you almost never need to solve the equation at all — set $\\Delta=0$ (or "
        "$\\Delta<0$, or $\\Delta>0$) and solve for $k$ instead, as in the challenge question below.",
        "If the discriminant comes out as a perfect square, the quadratic would also have "
        "factorised nicely — a quick way to check your arithmetic.",
        "Write the discriminant on its own line before substituting into the full formula — it's "
        "worth method marks by itself and catches sign errors early.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Equation app's Polynomial solver (degree 2) gives both roots "
        "directly, and is a fast way to check a full worked solution — but 'show that'/discriminant "
        "questions still expect the algebraic method and the $\\Delta$ line shown explicitly."
    ),
    memory_trick=(
        "\"x equals negative b, plus or minus the square root of b squared minus four a c, all "
        "over two a\" — say the whole formula as one sentence in that order and the $2a$-under-"
        "everything and the $\\pm$ are much harder to forget."
    ),
    quick_practice={
        "prompt": "Solve $3x^2+5x-2=0$ using the quadratic formula.",
        "answer": r"$$x=\dfrac{1}{3} \quad \text{or} \quad x=-2$$",
    },
    challenge_question={
        "prompt": "Find the value(s) of $k$ for which $x^2+kx+9=0$ has equal roots.",
        "answer": "$$k=6 \\quad \\text{or} \\quad k=-6$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: for 2x^2-7x+3, substituting x=3 and x=0.5 both give "
        "0, and the discriminant 25 matches (-7)**2-4*2*3; the graph's vertex (1.75,-3.125), "
        "roots, and y-intercept were re-derived from a=2,b=-7,c=3 via verify_quadratic_graph_spec. "
        "Quick practice: 3*(1/3)**2+5*(1/3)-2=0 and 3*(-2)**2+5*(-2)-2=0. Challenge: k=6 and k=-6 "
        "both give discriminant k**2-4*1*9=0, and the resulting repeated roots x=-3 (k=6) and x=3 "
        "(k=-6) each satisfy the original equation (see tests/test_notes_content.py).",
    ],
)
