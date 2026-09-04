"""Fifth approved notes topic, part of the Algebra batch. Generated via
app/services/notes_service.py, then hand-reviewed: the maths itself was
correct and the graph genuinely matched its own visual_explanation text
(no mismatch this time), but applicable_curricula under-counted — Edexcel
IAL's Pure 1 syllabus explicitly has "3.4 Linear Inequalities" and "3.5
Quadratic Inequalities" as their own chapter sections (confirmed from the
real textbook contents), and American Algebra 1 covers this too; both were
missing from the generated list and added by hand, matching the reasoning
already used for expanding_and_factorising.py and simultaneous_equations.py.
topic_title was also renamed to match the taxonomy's plain "Inequalities"
naming, consistent with every other page.

This topic also drove a genuinely new piece of verification infrastructure:
inequalities don't have a single "equals" answer to check, so
verify_inequality_solution (app/tools/notes_verification.py) tests the
claimed solution region with sample points inside/outside it, the same way
a student would sanity-check an inequality by substitution.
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

INEQUALITIES = NoteContent(
    topic_title="Inequalities",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Inequalities model real-world constraints where an exact value isn't the point — budget "
        "limits, safe temperature ranges, manufacturing tolerances. They're tested constantly "
        "across both calculator and non-calculator papers, on their own and inside harder problems."
    ),
    key_ideas=[
        "Treat an inequality sign ($<,\\ >,\\ \\le,\\ \\ge$) just like an equals sign when "
        "rearranging — with one critical exception below.",
        "Flip the inequality sign whenever you multiply or divide both sides by a negative number.",
        "For quadratic inequalities, find the critical values by solving the \"=0\" case first, "
        "then sketch a quick parabola to see which region satisfies the inequality.",
        "On a number line, use an open circle for strict inequalities ($<,\\ >$) and a filled "
        "circle for inclusive ones ($\\le,\\ \\ge$).",
    ],
    formulas=[
        r"$$ax+b>c \implies x>\dfrac{c-b}{a} \quad (a>0)$$",
        r"$$ax^2+bx+c>0 \text{ with roots } \alpha<\beta: \quad x<\alpha \text{ or } x>\beta$$",
        r"$$ax^2+bx+c<0 \text{ with roots } \alpha<\beta: \quad \alpha<x<\beta$$",
    ],
    visual_explanation=(
        "For a linear inequality, a number line shows a marked value, a circle (hollow for "
        "strict, filled for inclusive), and an arrow pointing along the solution direction. For "
        "a quadratic inequality like $x^2-4x-5>0$, sketch a U-shaped parabola crossing the "
        "$x$-axis at $x=-1$ and $x=5$ — the solution is wherever the curve sits above the "
        "$x$-axis, i.e. $x<-1$ or $x>5$, the two \"outside\" arms of the graph shown below."
    ),
    graph={
        "a": 1, "b": -4, "c": -5,
        "x_min": -3, "x_max": 7, "y_min": -7, "y_max": 10,
        "vertex": {"x": 2, "y": -9, "label": "Vertex (2, -9)"},
        "roots": [
            {"x": -1, "y": 0, "label": "x = -1"},
            {"x": 5, "y": 0, "label": "x = 5"},
        ],
        "y_intercept": {"x": 0, "y": -5, "label": "(0, -5)"},
        "axis_of_symmetry_x": 2,
    },
    worked_example={
        "prompt": "Find the set of values satisfying $x^2-2x-8\\le 0$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$x^2-2x-8=0$",
                "explanation": "Replace the inequality with an equals sign to find the critical values.",
            },
            {
                "step_number": 2,
                "work": "$(x-4)(x+2)=0 \\implies x=4 \\text{ or } x=-2$",
                "explanation": "Factorise to find where the parabola crosses the $x$-axis.",
            },
            {
                "step_number": 3,
                "work": "$-2\\le x\\le 4$",
                "explanation": (
                    "The parabola opens upward, so it's below the $x$-axis (i.e. $\\le0$) "
                    "between the two roots, not outside them."
                ),
            },
        ],
        "result": "$$-2\\le x\\le 4$$",
    },
    why_the_method_works=(
        "A quadratic's graph is a continuous curve, so it can only change sign at the exact "
        "points where it crosses the $x$-axis — the roots. Between two consecutive roots the "
        "sign can't change, so testing which side of the parabola (above or below the axis) sits "
        "in that interval tells you instantly whether every point in it satisfies the inequality."
    ),
    common_mistakes=[
        "Forgetting to flip the inequality sign when dividing by a negative: $-2x<6$ gives "
        "$x>-3$, NOT $x<-3$.",
        "Giving the \"outside\" region ($x<\\alpha$ or $x>\\beta$) when the question's parabola "
        "opens upward and asks for $\\le0$ — that's the \"between\" region instead.",
        "Writing a combined inequality the wrong way round, e.g. $4<x<-2$, which is impossible "
        "since no number is both greater than $4$ and less than $-2$.",
    ],
    exam_tips=[
        "Always sketch a quick parabola for quadratic inequalities — never guess between the "
        "\"inside\" and \"outside\" regions.",
        "For a double inequality like $-3<2x+1\\le9$, apply each operation to all three parts at "
        "once to isolate $x$ safely.",
        "Substitute a number from your solution region back into the ORIGINAL inequality as a "
        "final check — it takes seconds and catches almost every sign error.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Inequality app (Menu → Inequality) solves both linear and "
        "quadratic inequalities directly — good for checking your answer, but exams still expect "
        "the algebraic method shown."
    ),
    memory_trick=(
        "“Less than: IN the roots. Greater than: OUT of the roots.” — for $<0$ the solution is "
        "sandwiched between the two roots; for $>0$ it splits into the two outer regions."
    ),
    quick_practice={
        "prompt": "Solve $5x-3\\ge 2x+9$.",
        "answer": "$$x\\ge 4$$",
    },
    challenge_question={
        "prompt": "Find all integer values of $x$ satisfying BOTH $3x-5<10$ and $x^2-8x+12>0$.",
        "answer": "$$x \\in \\{\\ldots,-1,0,1\\} \\quad (\\text{i.e. } x<2)$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy, testing sample points inside/outside each claimed "
        "region: x^2-2*x-8 is <=0 at x=-2,0,4 and >0 at x=-3,10 (worked example); "
        "(5x-3)-(2x+9) is >=0 at x=4,10 and <0 at x=0,3.9 (quick practice); the challenge's "
        "combined region x<2 was confirmed by solving 3x-5<10 (giving x<5) and x^2-8x+12>0 "
        "(giving x<2 or x>6) and intersecting them (see tests/test_notes_content.py).",
    ],
)
