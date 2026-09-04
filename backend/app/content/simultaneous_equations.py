"""Fourth approved notes topic, part of the Algebra batch. The first
generation drifted into linear-quadratic/circle systems (a different
taxonomy subtopic, "Quadratic Simultaneous Equations") and its graph field
mislabelled a derived quadratic's roots as if they were the system's (x,y)
solution points. Regenerated with a more precisely scoped subtopic prompt
to get plain two-equation linear systems instead — the actual scope of
this page. Applicable curricula were also widened by hand past what the
generation guessed: Edexcel IAL's Pure 1 syllabus explicitly opens with
"3.1 Linear Simultaneous Equations" (confirmed from the real textbook
contents), and this is standard Algebra 1 content in the American track too.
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

SIMULTANEOUS_EQUATIONS = NoteContent(
    topic_title="Simultaneous Equations",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Simultaneous equations solve problems where two conditions hold true at once — "
        "splitting a receipt total into two item prices, or finding exactly where two lines "
        "cross on a map — and they're the standard method behind every 'linear system' you'll "
        "meet from GCSE through to matrices at A-Level."
    ),
    key_ideas=[
        "A system of two linear equations usually has one unique $(x,y)$ pair that satisfies "
        "both equations at the same time.",
        "Elimination: add or subtract the two equations (after scaling if needed) so one "
        "variable cancels out completely.",
        "Substitution: isolate one variable in one equation, then substitute that expression "
        "into the other equation.",
        "The solution is the intersection point of the two lines — parallel lines give no "
        "solution, and identical lines give infinitely many.",
    ],
    formulas=[
        r"$$ax+by=c$$",
        r"$$y=mx+c$$",
    ],
    visual_explanation=(
        "Sketch two straight lines on the same axes, each representing one equation. Wherever "
        "they cross is the single point $(x,y)$ that satisfies both equations simultaneously — "
        "if the lines are parallel they never cross (no solution), and if they're the same line "
        "drawn twice, every point on it is a solution (infinitely many)."
    ),
    graph=None,
    worked_example={
        "prompt": "Solve by elimination:\n$$3x+2y=15$$\n$$x-2y=5$$",
        "steps": [
            {
                "step_number": 1,
                "work": "$$(3x+2y)+(x-2y) = 15+5$$",
                "explanation": "The $y$-coefficients are $+2$ and $-2$ — adding the equations eliminates $y$ completely.",
            },
            {
                "step_number": 2,
                "work": "$$4x = 20 \\implies x=5$$",
                "explanation": "Simplify the resulting one-variable equation and solve for $x$.",
            },
            {
                "step_number": 3,
                "work": "$$5-2y=5 \\implies y=0$$",
                "explanation": "Substitute $x=5$ into $x-2y=5$ to find $y$.",
            },
        ],
        "result": "$$x=5,\\ y=0$$",
    },
    why_the_method_works=(
        "Adding two true equations together, or multiplying one by a nonzero constant, always "
        "produces another equation that the same $(x,y)$ solution must satisfy — so the system's "
        "solution never changes. Elimination just engineers the combination so one variable's "
        "coefficients cancel, leaving one equation in one unknown."
    ),
    common_mistakes=[
        "Forgetting to distribute a negative sign to every term when subtracting one whole "
        "equation from another, not just the first term.",
        "Finding $x$ and stopping — forgetting to substitute back in to find $y$ as well.",
        "When scaling an equation to match coefficients, multiplying only one term instead of "
        "every term on both sides.",
    ],
    exam_tips=[
        "Substitute your final $(x,y)$ into the equation you did NOT use to find the second "
        "variable — that's an independent check, not a repeat of the same working.",
        "Turn word problems into equations immediately: '3 adult and 2 child tickets cost £45' "
        "becomes $3a+2c=45$ before anything else.",
        "If neither variable's coefficients match or are easy multiples, multiply BOTH "
        "equations by whatever makes one variable's coefficients equal (or opposite).",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: Menu → Equation → Simultaneous, choose 2 unknowns, enter the "
        "coefficients, and SOLVE to check your $x$ and $y$ values — useful for checking, but "
        "exams still require the algebraic method shown."
    ),
    memory_trick=(
        "“Same signs, subtract. Different signs, add.” — if the coefficients you're eliminating "
        "have the same sign, subtract the equations; if opposite signs, add them."
    ),
    quick_practice={
        "prompt": "Solve: $2x+y=7$ and $x+y=4$.",
        "answer": "$$x=3,\\ y=1$$",
    },
    challenge_question={
        "prompt": "Solve: $4x-3y=18$ and $2x+5y=-4$.",
        "answer": "$$x=3,\\ y=-2$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy (substituting the claimed solution back into both "
        "original equations for every example): (5,0) satisfies 3x+2y=15 and x-2y=5; (3,1) "
        "satisfies 2x+y=7 and x+y=4; (3,-2) satisfies 4x-3y=18 and 2x+5y=-4 "
        "(see tests/test_notes_content.py).",
    ],
)
