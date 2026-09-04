"""Third approved notes topic, part of the Algebra batch. Generated via
app/services/notes_service.py, then hand-reviewed: the generated content's
maths was correct (independently re-checked with SymPy, see
tests/test_notes_content.py), but several fields crammed multiple display
($$) equations into one sentence, which reads badly and clips on narrow
screens. Converted sentence-embedded maths to inline ($) delimiters, kept
$$ only for standalone equation lines (worked-example steps, results,
final answers) — see prompts.py's NOTES_SYSTEM_PROMPT for the rule this
was fixed to follow going forward.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# GCSE/IGCSE, A-Level, Edexcel IAL, and both IB courses (SL and HL) all
# teach laws of exponents and surd simplification as explicit syllabus
# content (IB AA/AI Topic 1 opens with exactly this).
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
]

INDICES_AND_SURDS = NoteContent(
    topic_title="Indices & Surds",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Indices and surds are non-negotiable for higher-tier exams: they let you manipulate "
        "algebraic expressions, solve exponential equations, and rationalise denominators "
        "without a calculator — and they're the launchpad for logarithms and exact trig values."
    ),
    key_ideas=[
        "Fractional indices combine a power and a root: $a^{1/n}=\\sqrt[n]{a}$ — the numerator "
        "is the power, the denominator is the root.",
        "A negative index means reciprocal: $a^{-m}=\\dfrac{1}{a^m}$ — flip the base, make the "
        "power positive.",
        "Surds only combine directly under multiplication/division when they share the same "
        "root degree: $\\sqrt{a}\\times\\sqrt{b}=\\sqrt{ab}$ — never under addition.",
        "Rationalising a denominator means removing surds from the bottom of a fraction, by "
        "multiplying by the surd itself (single-term) or its conjugate (two-term).",
    ],
    formulas=[
        r"$$a^m\times a^n = a^{m+n} \qquad \dfrac{a^m}{a^n} = a^{m-n} \qquad (a^m)^n = a^{mn}$$",
        r"$$a^{-m} = \dfrac{1}{a^m}$$",
        r"$$a^{1/n} = \sqrt[n]{a} \qquad a^{m/n} = \left(\sqrt[n]{a}\right)^m = \sqrt[n]{a^m}$$",
        r"$$\sqrt{ab} = \sqrt{a}\times\sqrt{b} \qquad \sqrt{\dfrac{a}{b}} = \dfrac{\sqrt{a}}{\sqrt{b}}$$",
    ],
    visual_explanation=(
        "Picture a number line where whole numbers sit at neat marks, but $\\sqrt2$, $\\sqrt3$, "
        "$\\sqrt5$ land at irregular, never-repeating positions between them — surds are exact "
        "lengths that can never be written as a fraction, unlike the decimals a calculator shows. "
        "Alongside it, picture fractional powers as a two-step machine: the denominator of the "
        "power takes a root first, then the numerator raises the result to that power."
    ),
    graph=None,
    worked_example={
        "prompt": "Simplify completely: $\\dfrac{(8x^3)^{-1/3}\\times 4x^2}{\\sqrt{x}}$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$$(8x^3)^{-1/3} = \\dfrac{1}{(8x^3)^{1/3}} = \\dfrac{1}{8^{1/3}x^{3\\times\\frac{1}{3}}} = \\dfrac{1}{2x}$$",
                "explanation": (
                    "Apply the negative-power rule to flip it into a fraction, then distribute "
                    "the power $\\frac13$ across both the coefficient $8$ and $x^3$."
                ),
            },
            {
                "step_number": 2,
                "work": "$$\\sqrt{x} = x^{1/2}$$",
                "explanation": "Rewrite the denominator surd as a fractional index, so everything shares the same notation.",
            },
            {
                "step_number": 3,
                "work": "$$\\dfrac{\\frac{1}{2x}\\times 4x^2}{x^{1/2}} = \\dfrac{2x}{x^{1/2}}$$",
                "explanation": "Multiply the numerator terms: $\\frac{1}{2x}\\times 4x^2=\\frac{4x^2}{2x}=2x$.",
            },
            {
                "step_number": 4,
                "work": "$$2x^{1-1/2} = 2x^{1/2} = 2\\sqrt{x}$$",
                "explanation": "Subtract the powers ($1-\\frac12=\\frac12$) and convert back to surd form.",
            },
        ],
        "result": "$$2\\sqrt{x}$$",
    },
    why_the_method_works=(
        "Index laws all fall out of the definition of a power as repeated multiplication: "
        "$a^m\\times a^n$ is $m$ copies of $a$ times $n$ copies of $a$, which is $m+n$ copies "
        "in total. A fractional power is defined so this same rule still works when the power "
        "isn't a whole number — $a^{1/n}$ has to be \"the thing that, raised to the $n$th "
        "power, gives $a$\" precisely so $(a^{1/n})^n=a^1=a$ stays consistent."
    ),
    common_mistakes=[
        "Applying a power to only the variable, not the coefficient: $(8x)^{1/3}$ is NOT "
        "$2x^{1/3}$ — the power applies to the whole bracket, so it's $8^{1/3}\\times x^{1/3} = "
        "2x^{1/3}$.",
        "Adding surds by combining the numbers under one root: $\\sqrt2+\\sqrt3\\neq\\sqrt5$ — "
        "surds add like unlike terms (only $a\\sqrt{n}+b\\sqrt{n}$ combines, never under addition "
        "across different roots).",
        "Rationalising a two-term (binomial) denominator by multiplying by the surd alone "
        "instead of the conjugate — this only clears a single surd, not a sum/difference of two.",
    ],
    exam_tips=[
        "When a question says 'write in the form $2^k$', rewrite every term with base $2$ "
        "before applying any index laws — mixed bases can't be combined.",
        "Always check whether a number under a surd has a square-number factor: "
        "$\\sqrt{75}=\\sqrt{25\\times3}=5\\sqrt3$.",
        "If a question says 'hence or otherwise', your previous part almost always hands you "
        "the exact substitution or factorisation needed here — check it first.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50, type the original expression and your simplified answer side by "
        "side and compare their decimal values — a match is a good sanity check, though the "
        "exam still requires the algebraic simplification shown."
    ),
    memory_trick=(
        "“Negative? Flip it. Fraction? Root on the bottom, power on top.” — a negative index "
        "means reciprocal, and in $a^{m/n}$ the denominator $n$ is the root you take first."
    ),
    quick_practice={
        "prompt": "Evaluate and simplify fully: $\\left(\\dfrac{27}{8}\\right)^{-2/3}$.",
        "answer": "$$\\dfrac{4}{9}$$",
    },
    challenge_question={
        "prompt": "Rationalise the denominator and simplify fully: $\\dfrac{2\\sqrt3}{\\sqrt5-\\sqrt2}$.",
        "answer": "$$\\dfrac{2\\sqrt{15}+2\\sqrt{6}}{3}$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: (8*x**3)**Rational(-1,3) * 4*x**2 / sqrt(x) "
        "simplifies to 2*sqrt(x); Rational(27,8)**Rational(-2,3) == Rational(4,9); "
        "2*sqrt(3)/(sqrt(5)-sqrt(2)) - (2*sqrt(15)+2*sqrt(6))/3 simplifies to 0 "
        "(see tests/test_notes_content.py).",
    ],
)
