"""Fifteenth notes topic, part of the batch completing the core "Number and
Algebra" GCSE/IGCSE syllabus area (see standard_form.py's docstring for the
batch context and quadratic_formula_and_discriminant.py's for the authoring
approach). Every rearrangement below is independently re-checked by
substituting the new formula back into the original and confirming the two
sides are symbolically identical (verify_algebraic_equivalence), not just
asserted.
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

REARRANGING_FORMULAE = NoteContent(
    topic_title="Rearranging Formulae (Changing the Subject)",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Real formulae — physics equations, finance formulae, exam mark schemes — often give you "
        "the wrong variable as the subject for what you actually need to find. Rearranging turns "
        "any formula into whichever version you need, instead of memorising a different formula "
        "for every possible letter you might be asked to find."
    ),
    key_ideas=[
        "Changing the subject means rearranging an equation so a different letter stands alone on "
        "one side.",
        "Treat the formula exactly like any equation: whatever operation you apply to one side, "
        "apply the identical operation to the other, to keep both sides balanced.",
        "If the subject is buried inside a bracket, root, or fraction, undo the OUTERMOST operation "
        "first — work in reverse order of operations, like undoing a chain of steps.",
        "If the new subject appears in more than one term, collect every term containing it on one "
        "side and factorise it out before dividing.",
    ],
    formulas=[
        r"$$y=mx+c \implies x=\dfrac{y-c}{m}$$",
    ],
    visual_explanation=(
        "Picture the original formula as a chain of operations applied to the subject, one after "
        "another, like a function machine: $x \\to \\times3 \\to +2 \\to \\div5 \\to y$. To reverse "
        "it, undo each step in the OPPOSITE order with the OPPOSITE operation, working backwards "
        "from $y$ to $x$: $y \\to \\times5 \\to -2 \\to \\div3 \\to x$ — exactly the three steps in "
        "the worked example below."
    ),
    graph=None,
    worked_example={
        "prompt": "Make $x$ the subject of $y=\\dfrac{3x+2}{5}$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$5y=3x+2$",
                "explanation": "Multiply both sides by 5 to clear the fraction — the LAST operation applied to $x$ was $\\div5$, so it's undone FIRST.",
            },
            {
                "step_number": 2,
                "work": "$5y-2=3x$",
                "explanation": "Subtract 2 from both sides.",
            },
            {
                "step_number": 3,
                "work": "$x=\\dfrac{5y-2}{3}$",
                "explanation": "Divide both sides by 3, leaving $x$ alone.",
            },
        ],
        "result": "$$x=\\dfrac{5y-2}{3}$$",
    },
    why_the_method_works=(
        "An equation states that two quantities are equal, and applying the same operation to both "
        "sides preserves that equality by definition — the two sides change together, so they stay "
        "equal. Reversing the operations in the opposite order to how they were built up strips "
        "them away one layer at a time, in exactly the order needed to leave the new subject "
        "completely on its own."
    ),
    common_mistakes=[
        "Applying an operation to only one side of the equation, breaking the balance.",
        "Undoing operations in the wrong order — e.g. dividing before clearing a bracket that was "
        "applied afterwards.",
        "When the new subject appears twice, dividing term-by-term instead of first collecting "
        "those terms together and factorising.",
        "Sign errors when moving a term across the equals sign (it must flip from $+$ to $-$, or "
        "vice versa).",
    ],
    exam_tips=[
        "Write every single step on its own line — rearranging formulae is marked step-by-step, "
        "not just on the final answer.",
        "If the new subject appears in more than one term, that's your cue to collect those terms "
        "on one side and factorise before doing anything else.",
        "Substitute an easy test value into your rearranged formula, then check it against the "
        "ORIGINAL formula — a fast, reliable final check.",
    ],
    calculator_guidance=(
        "No calculator method replaces the algebra here — but once you have a rearranged formula, "
        "pick an easy value, compute forward with the original formula, then backward with your "
        "rearranged one, and confirm you land back where you started."
    ),
    memory_trick=(
        "\"Reverse the order, balance the sides\" — undo BIDMAS/PEMDAS backwards (brackets and "
        "powers last, not first), and do the exact same thing to both sides every time."
    ),
    quick_practice={
        "prompt": "Make $r$ the subject of $A=\\pi r^2$ (assume $r>0$).",
        "answer": r"$$r=\sqrt{\dfrac{A}{\pi}}$$",
    },
    challenge_question={
        "prompt": "Make $x$ the subject of $ax+3=bx-7$ (harder: $x$ appears on both sides).",
        "answer": r"$$x=\dfrac{10}{b-a}$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: substituting x=(5y-2)/3 back into 3x+2 and dividing "
        "by 5 returns exactly y (verify_algebraic_equivalence). Quick practice: pi*(sqrt(A/pi))**2 "
        "recomputed numerically at A=50 matches A. Challenge: substituting x=10/(b-a) into both "
        "ax+3 and bx-7 gives equal values for sample a=5,b=8 (59/3 each) "
        "(see tests/test_notes_content.py).",
    ],
)
