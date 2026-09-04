"""Seventh approved notes topic, part of the Algebra batch. Generated via
app/services/notes_service.py, then hand-reviewed: two real problems found.
(1) The worked example's prompt asked to "hence find all factors
completely" after dividing by (x-3) — but the remainder is 3, not 0, so
(x-3) isn't actually a factor and the polynomial can't be fully factored
that way at all; the prompt was corrected to just ask for quotient and
remainder, matching what the steps actually show.
(2) The challenge question's answer (k=-2) was mathematically wrong —
independently solving f(-2)=0 for x^3+kx^2-7x+6 gives k=-3, which then
doesn't factor into nice linear factors. Rather than present a correct but
ugly answer, the question's middle coefficient was changed (-7x -> -5x) so
k=-2 is both correct AND gives a clean (x+2)(x-1)(x-3) factorisation — see
tests/test_notes_content.py for the independent SymPy checks.

Curriculum list widened by hand to include American curriculum (Algebra
2 covers polynomial division and the factor/remainder theorem), matching
the master taxonomy tags this content file was built against.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.AMERICAN.value,
]

POLYNOMIAL_DIVISION = NoteContent(
    topic_title="Polynomial Division & the Factor/Remainder Theorem",
    topic="Algebra",
    curriculum="Edexcel International A-Level",
    level="Pure 2",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Polynomial division and the factor theorem are algebraic crowbars: they break a "
        "monstrous cubic or quartic into linear and quadratic factors, unlocking roots and "
        "turning points that would otherwise stay hidden — essential for curve sketching and "
        "solving higher-degree equations."
    ),
    key_ideas=[
        "Algebraic long division works exactly like numerical long division: divide, multiply, "
        "subtract, bring down — repeat until the remainder's degree is less than the divisor's.",
        "Remainder Theorem: substituting $x=a$ into $P(x)$ directly gives the remainder when "
        "$P(x)$ is divided by $(x-a)$ — no division required just to find the remainder.",
        "Factor Theorem (a special case): if $P(a)=0$, then $(x-a)$ is a factor of $P(x)$.",
        "For a divisor $(ax-b)$, the remainder is $P\\left(\\dfrac{b}{a}\\right)$ — the root of "
        "the divisor, not necessarily an integer.",
    ],
    formulas=[
        r"$$P(x) = Q(x)\cdot D(x) + R$$",
        r"$$\text{Remainder} = P(a) \quad \text{for divisor } (x-a)$$",
        r"$$P(a)=0 \implies (x-a) \text{ is a factor of } P(x)$$",
    ],
    visual_explanation=(
        "Picture an algebraic long-division layout: the divisor $(x-k)$ sits outside a bracket "
        "with the dividend $P(x)$ inside. The quotient builds up term by term above the bracket, "
        "matching the highest remaining power of $x$ at each step, until what's left inside has "
        "a lower degree than the divisor — that's the remainder."
    ),
    graph=None,
    worked_example={
        "prompt": "Find the quotient and remainder when $P(x)=2x^3-5x^2-4x+6$ is divided by $(x-3)$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$2x^3 \\div x = 2x^2$",
                "explanation": "Divide the leading term of $P(x)$ by the leading term of the divisor.",
            },
            {
                "step_number": 2,
                "work": "$(2x^3-5x^2-4x+6) - 2x^2(x-3) = x^2-4x+6$",
                "explanation": "Multiply $2x^2$ by $(x-3)$ and subtract from $P(x)$.",
            },
            {
                "step_number": 3,
                "work": "$x^2 \\div x = x, \\quad (x^2-4x+6)-x(x-3) = -x+6$",
                "explanation": "Repeat: divide, multiply by $(x-3)$, subtract.",
            },
            {
                "step_number": 4,
                "work": "$-x \\div x = -1, \\quad (-x+6)-(-1)(x-3) = 3$",
                "explanation": "One more round — the result $3$ has lower degree than the divisor, so it's the final remainder.",
            },
        ],
        "result": "$$\\text{Quotient}=2x^2+x-1, \\quad \\text{Remainder}=3$$",
    },
    why_the_method_works=(
        "Polynomial division systematically strips away the highest-degree term at each step by "
        "matching it exactly, the same principle as numerical long division. It's guaranteed to "
        "terminate with a remainder of strictly lower degree than the divisor, and "
        "$Q(x)\\cdot D(x)+R$ always reconstructs the original $P(x)$ exactly — that's what makes "
        "it checkable."
    ),
    common_mistakes=[
        "Losing track of a negative sign during the subtraction step, e.g. subtracting $-6x^2$ "
        "as if it were $+6x^2$.",
        "Forgetting a placeholder term (like $0x^2$) when a power of $x$ is missing from the "
        "dividend — this misaligns every subsequent step.",
        "Mixing up the sign in the factor theorem: testing $(x+a)$ means substituting $x=-a$, "
        "not $x=a$.",
    ],
    exam_tips=[
        "Check your remainder with the Remainder Theorem ($P(a)$, a single substitution) before "
        "or after doing full long division — it catches almost every arithmetic slip.",
        "If a question says \"show that $(x-2)$ is a factor\", don't do full long division — "
        "substitute $x=2$, show $P(2)=0$, and state the conclusion.",
        "Always double-check by expanding $Q(x)\\cdot D(x)+R$ back out and confirming it matches "
        "the original polynomial.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: define $P(x)$ in the Run-Matrix or Graph menu and use CALC → "
        "Evaluate to instantly check $P(a)$ for the Remainder Theorem, without doing full "
        "division by hand."
    ),
    memory_trick=(
        "DMSB: Divide, Multiply, Subtract, Bring down — the same four steps as primary-school "
        "long division, just with $x$ instead of digits."
    ),
    quick_practice={
        "prompt": "Use the Remainder Theorem to find the remainder when $P(x)=3x^3-7x^2+2x-5$ "
        "is divided by $(x-2)$.",
        "answer": "$$P(2)=24-28+4-5=-5$$",
    },
    challenge_question={
        "prompt": "Given that $(x+2)$ is a factor of $f(x)=x^3+kx^2-5x+6$, find $k$ and hence "
        "factorise $f(x)$ completely into linear factors.",
        "answer": "$$k=-2$$\n$$f(x)=(x+2)(x-1)(x-3)$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: (2*x**2+x-1)*(x-3)+3 expands to "
        "2*x**3-5*x**2-4*x+6 (exact match, confirming quotient/remainder). "
        "Challenge question rebuilt after the generated version's k=-2 was found to be wrong for "
        "the original -7x coefficient (correct k there is -3, which doesn't factor nicely); with "
        "the coefficient changed to -5x, f(-2)=0 confirms k=-2, and "
        "x**3-2*x**2-5*x+6 == (x+2)*(x-1)*(x-3) exactly (see tests/test_notes_content.py).",
    ],
)
