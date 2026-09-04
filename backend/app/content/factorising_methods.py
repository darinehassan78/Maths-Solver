"""A "toolkit" reference page: not one topic but several factorising
methods side by side, with a decision guide for picking between them —
requested directly by the user after building Expanding & Factorising, to
give students a single place that surveys every method (Completing the
Square already has its own full page, linked from here rather than
re-explained).

This is hand-authored, not run through app/services/notes_service.py's
live generate pipeline: MethodsGuideContent is a genuinely different shape
from NoteContent (several mini worked examples instead of one), so there's
no live generator for it yet — that's future work if more guide pages like
this are wanted. Every worked example here was independently checked with
SymPy before freezing (see tests/test_notes_content.py), the same
standard as every generated topic in this app.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import MethodEntry, MethodsGuideContent

# Same reasoning as expanding_and_factorising.py: GCSE/IGCSE, Edexcel IAL,
# and American Algebra 1/2 all teach these as explicit syllabus content;
# IB AA/AI and domestic A-Level assume factorising as GCSE-level prior
# knowledge rather than new DP/A-Level content.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

FACTORISING_METHODS = MethodsGuideContent(
    topic_title="Factorising Methods",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="reference",
    why_it_matters=(
        "There's no single factorising method that handles every expression — exams mix all of "
        "these together, and picking the wrong one wastes time. This page is the toolkit: what "
        "each method is for, how to spot when to use it, and one worked example each."
    ),
    decision_guide=[
        "Common factor across every term? Always check this FIRST, before anything else below.",
        "Exactly two terms, separated by a minus sign, and both perfect squares? → Difference of Two Squares.",
        "Three terms (a trinomial) with the $x^2$ coefficient equal to $1$? → Product-Sum: two numbers multiplying to $c$, adding to $b$.",
        "Three terms with the $x^2$ coefficient NOT $1$? → Product-Sum using $ac$ (split the middle term) or Slip and Slide — same answer, different bookkeeping, use whichever you find easier.",
        "Doesn't factorise nicely over the integers — no matching pair of numbers exists? → Completing the Square (or the quadratic formula) instead of forcing a factorisation that isn't there.",
    ],
    methods=[
        MethodEntry(
            name="Common Factor",
            when_to_use=(
                "The very first thing to check on ANY expression, before trying anything else — "
                "is there a number or variable common to every term?"
            ),
            formula=r"$$ka+kb = k(a+b)$$",
            mini_example={
                "prompt": "Factorise completely $6x^2+9x$.",
                "steps": [
                    {
                        "step_number": 1,
                        "work": "$\\text{HCF of } 6x^2 \\text{ and } 9x \\text{ is } 3x$",
                        "explanation": "$6$ and $9$ share a factor of $3$; both terms share a factor of $x$.",
                    },
                    {
                        "step_number": 2,
                        "work": "$6x^2+9x = 3x(2x+3)$",
                        "explanation": "Divide each term by $3x$ to see what's left inside the bracket: $6x^2\\div3x=2x$, $9x\\div3x=3$.",
                    },
                ],
                "result": "$$3x(2x+3)$$",
            },
            common_pitfall=(
                "Skipping this check and jumping straight to a harder method on an expression "
                "that still has a common factor lurking in it — always the fastest method when "
                "it applies, and it can make a later step much easier."
            ),
            see_also_slug=None,
        ),
        MethodEntry(
            name="Product-Sum (splitting the middle term)",
            when_to_use=(
                "A three-term quadratic $ax^2+bx+c$ — works whether $a=1$ or not, which makes "
                "it the most general method here."
            ),
            formula=r"$$ax^2+bx+c: \text{ find } p,q \text{ with } p\times q=ac,\ p+q=b$$",
            mini_example={
                "prompt": "Factorise completely $3x^2+11x+6$.",
                "steps": [
                    {
                        "step_number": 1,
                        "work": "$a\\times c = 3\\times6=18$",
                        "explanation": "Multiply the leading coefficient by the constant term.",
                    },
                    {
                        "step_number": 2,
                        "work": "$9\\times2=18,\\ 9+2=11$",
                        "explanation": "Find two numbers multiplying to $18$ and adding to $b=11$.",
                    },
                    {
                        "step_number": 3,
                        "work": "$3x^2+9x+2x+6$",
                        "explanation": "Split the middle term $11x$ into $9x+2x$.",
                    },
                    {
                        "step_number": 4,
                        "work": "$3x(x+3)+2(x+3) = (3x+2)(x+3)$",
                        "explanation": "Factorise by grouping — both pairs share the bracket $(x+3)$.",
                    },
                ],
                "result": "$$(3x+2)(x+3)$$",
            },
            common_pitfall=(
                "Finding two numbers that multiply to $b$ and add to $ac$ — the roles are the "
                "other way round: multiply to $ac$, add to $b$."
            ),
            see_also_slug=None,
        ),
        MethodEntry(
            name="Difference of Two Squares",
            when_to_use=(
                "Exactly two terms, separated by a minus sign, and both are perfect squares "
                "(a number or a variable raised to an even power) — no middle term at all."
            ),
            formula=r"$$a^2-b^2 = (a-b)(a+b)$$",
            mini_example={
                "prompt": "Factorise completely $9x^2-25$.",
                "steps": [
                    {
                        "step_number": 1,
                        "work": "$9x^2=(3x)^2,\\ 25=5^2$",
                        "explanation": "Recognise both terms as perfect squares.",
                    },
                    {
                        "step_number": 2,
                        "work": "$9x^2-25 = (3x-5)(3x+5)$",
                        "explanation": "Apply $a^2-b^2=(a-b)(a+b)$ with $a=3x$, $b=5$.",
                    },
                ],
                "result": "$$(3x-5)(3x+5)$$",
            },
            common_pitfall=(
                "Trying to apply this to a SUM of two squares, like $x^2+25$ — that does NOT "
                "factorise over the real numbers at all; the minus sign is essential."
            ),
            see_also_slug=None,
        ),
        MethodEntry(
            name="Slip and Slide",
            when_to_use=(
                "An alternative to product-sum splitting for $ax^2+bx+c$ with $a\\neq1$ — some "
                "students find \"divide the numbers by $a$ at the end\" easier to keep track of "
                "than splitting the middle term."
            ),
            formula=None,
            mini_example={
                "prompt": "Factorise $2x^2+11x+12$ using slip and slide.",
                "steps": [
                    {
                        "step_number": 1,
                        "work": "$\\text{“Slip”: } x^2+11x+24$",
                        "explanation": "Multiply the constant by $a$ ($12\\times2=24$) and temporarily treat the leading coefficient as $1$.",
                    },
                    {
                        "step_number": 2,
                        "work": "$8\\times3=24,\\ 8+3=11 \\implies (x+8)(x+3)$",
                        "explanation": "Factorise this simpler expression normally.",
                    },
                    {
                        "step_number": 3,
                        "work": "$\\text{“Slide”: } \\left(x+\\dfrac{8}{2}\\right)\\left(x+\\dfrac{3}{2}\\right) = (x+4)\\left(x+\\dfrac{3}{2}\\right)$",
                        "explanation": "Divide both constants by the original $a=2$.",
                    },
                    {
                        "step_number": 4,
                        "work": "$(x+4)(2x+3)$",
                        "explanation": "Clear the remaining fraction by moving its denominator up to become $x$'s coefficient: $x+\\frac32 \\to 2x+3$.",
                    },
                ],
                "result": "$$(x+4)(2x+3)$$",
            },
            common_pitfall=(
                "Forgetting the final \"clear the fraction\" step and leaving an answer like "
                "$(x+4)\\left(x+\\frac32\\right)$ — technically equivalent, but not the expected "
                "integer-coefficient factorised form."
            ),
            see_also_slug=None,
        ),
        MethodEntry(
            name="Completing the Square",
            when_to_use=(
                "When none of the methods above find an integer pair — the expression still has "
                "a vertex form, even if it doesn't factorise neatly (or at all) over the integers."
            ),
            formula=r"$$ax^2+bx+c = a\left(x+\dfrac{b}{2a}\right)^2 + c - \dfrac{b^2}{4a}$$",
            mini_example={
                "prompt": "One-line preview — the full walkthrough is on its own page, linked below.",
                "steps": [
                    {
                        "step_number": 1,
                        "work": "$x^2+6x+5 = (x+3)^2-4$",
                        "explanation": "Halve the $x$-coefficient, square it, add and subtract it — same method regardless of whether the original expression factorises.",
                    },
                ],
                "result": "$$(x+3)^2-4$$",
            },
            common_pitfall=(
                "Reaching for the quadratic formula immediately instead of checking whether one "
                "of the faster methods above already applies."
            ),
            see_also_slug="completing-the-square",
        ),
    ],
    memory_trick=(
        "“Common factor first, squares by two, product-sum for three” — always strip a common "
        "factor first; two terms with a minus sign means difference of squares; three terms "
        "means product-sum (or slip and slide) unless nothing multiplies and adds right, in "
        "which case complete the square."
    ),
    quick_practice={
        "prompt": "Factorise completely $25x^2-4$.",
        "answer": "$$(5x-2)(5x+2)$$",
    },
    challenge_question={
        "prompt": "Factorise completely $8x^2+14x-15$.",
        "answer": "$$(4x-3)(2x+5)$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked every mini worked example with SymPy: 3*x*(2*x+3) = 6*x**2+9*x; "
        "(3*x+2)*(x+3) = 3*x**2+11*x+6; (3*x-5)*(3*x+5) = 9*x**2-25; (x+4)*(2*x+3) = 2*x**2+11*x+12. "
        "Practice answers: (5*x-2)*(5*x+2) = 25*x**2-4; (4*x-3)*(2*x+5) = 8*x**2+14*x-15 "
        "(see tests/test_notes_content.py).",
    ],
)
