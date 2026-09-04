"""Twenty-eighth notes topic overall, and the first in the Complex
Numbers bucket (previously empty). Also the first topic in this content
library pitched to include Further Mathematics in applicable_curricula —
that curriculum previously had zero coverage anywhere in the library.
Authored directly (see quadratic_formula_and_discriminant.py's docstring
for the free-tier-quota reasoning). Every claimed result below is
independently re-checked with SymPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Complex numbers sit in IB AA HL only (not AA SL, which never covers
# them), plus A-Level, Edexcel IAL, and Further Mathematics — all of which
# teach it as explicit new syllabus content, unlike American high school
# curricula, which don't standardly reach complex-number arithmetic.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.FURTHER_MATHS.value,
]

INTRODUCTION_TO_COMPLEX_NUMBERS = NoteContent(
    topic_title="Introduction to Complex Numbers",
    topic="Complex Numbers",
    curriculum="IB Mathematics AA HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Complex numbers fill in the gap real numbers leave behind — no real number squares to "
        "give a negative result, so equations like $x^2+1=0$ have no real solution at all. "
        "Complex numbers give every polynomial equation a solution, and turn out to be essential "
        "in electrical engineering, quantum mechanics, and signal processing."
    ),
    key_ideas=[
        r"$i=\sqrt{-1}$, so $i^2=-1$ — this single definition is genuinely all you need to do "
        "arithmetic with complex numbers.",
        r"A complex number $z=a+bi$ has a real part $a$ and an imaginary part $b$; add or "
        "subtract complex numbers by combining real and imaginary parts separately.",
        r"Multiply complex numbers exactly like expanding two brackets, then simplify using "
        r"$i^2=-1$ wherever it appears.",
        r"The modulus $|z|=\sqrt{a^2+b^2}$ measures a complex number's distance from the origin "
        "on an Argand diagram.",
        r"The complex conjugate $\bar{z}=a-bi$ flips the sign of the imaginary part only; "
        r"$z\bar{z}=a^2+b^2$ is always REAL and non-negative — the key trick for dividing complex "
        "numbers.",
    ],
    formulas=[
        r"$$i^2=-1$$",
        r"$$|a+bi|=\sqrt{a^2+b^2}$$",
        r"$$(a+bi)(a-bi)=a^2+b^2$$",
    ],
    visual_explanation=(
        "Picture a normal number line, then add a second axis at right angles to it for "
        "imaginary numbers — together they form the Argand diagram. A complex number $a+bi$ "
        "plots as the point $(a,b)$: the real part along the horizontal axis, the imaginary part "
        "along the vertical one. Its modulus is then just the straight-line distance from the "
        "origin to that point, found by Pythagoras exactly as with a 2D vector."
    ),
    graph=None,
    worked_example={
        "prompt": "Simplify $(3+2i)(1-4i)$, giving your answer in the form $a+bi$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$(3+2i)(1-4i)=3-12i+2i-8i^2$",
                "explanation": "Expand the brackets exactly like any two linear expressions.",
            },
            {
                "step_number": 2,
                "work": "$-8i^2=-8(-1)=8$",
                "explanation": "Replace $i^2$ with $-1$ and simplify.",
            },
            {
                "step_number": 3,
                "work": "$3-12i+2i+8$",
                "explanation": "Substitute that back into the expanded expression.",
            },
            {
                "step_number": 4,
                "work": "$11-10i$",
                "explanation": "Combine the real parts ($3+8$) and the imaginary parts ($-12i+2i$) separately.",
            },
        ],
        "result": "$$11-10i$$",
    },
    why_the_method_works=(
        r"Complex numbers obey all the same algebraic rules as ordinary expressions (expanding "
        "brackets, collecting like terms) because $a+bi$ behaves exactly like a two-term "
        r"expression in $i$ — the ONLY extra rule needed is $i^2=-1$, which is simply what "
        "distinguishes $i$ from an ordinary unknown. Every complex-number computation is ordinary "
        "algebra plus that one substitution."
    ),
    common_mistakes=[
        r"Forgetting to simplify $i^2$ to $-1$, leaving an answer with $i^2$ still sitting in it "
        "unresolved.",
        r"Sign errors when $-8i^2$ becomes $+8$ — a double negative that's easy to lose track of "
        "mid-calculation.",
        "Adding a real part to an imaginary part directly, e.g. treating $3+8i$ as if it could "
        "simplify further — real and imaginary parts can never combine into one term.",
        r"Computing $|a+bi|$ as $a+b$ or $a-b$ instead of $\sqrt{a^2+b^2}$.",
    ],
    exam_tips=[
        r"Treat every complex-number multiplication as bracket expansion, then do a SEPARATE "
        r"final step to replace $i^2$ with $-1$ — splitting it into two steps avoids sign slips.",
        "Always give a final answer in the form $a+bi$ unless the question asks for the modulus "
        "or another specific form.",
        r"To divide by a complex number, multiply top and bottom by its CONJUGATE — this always "
        "turns the denominator into a real number.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: switch to Complex mode (SET UP → Complex Mode → a+bi) to add, "
        "multiply, and find the modulus of complex numbers directly — a fast way to check "
        "hand-worked answers."
    ),
    memory_trick=(
        r"'$i$ squared is minus one' — the whole topic is ordinary algebra plus that one rule, "
        "repeated as often as $i^2$ shows up."
    ),
    quick_practice={
        "prompt": "Find the modulus of $z=5-12i$.",
        "answer": "$$|z|=13$$",
    },
    challenge_question={
        "prompt": "Simplify $\\dfrac{4+3i}{1+i}$, giving your answer in the form $a+bi$.",
        "answer": r"$$\dfrac{7}{2}-\dfrac{1}{2}i$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: (3+2*I)*(1-4*I) expands to exactly 11-10*I. Quick "
        "practice: sqrt(5**2+12**2)=13 exactly. Challenge: (4+3*I)/(1+I) simplifies to exactly "
        "7/2-I/2 (see tests/test_notes_content.py).",
    ],
)
