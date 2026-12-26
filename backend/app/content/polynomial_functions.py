"""Identifying polynomial functions: what counts as a polynomial, standard
form, degree, leading coefficient, names and end behavior. Written for the
American curriculum's Algebra 2 & Precalculus functions unit (added
2026-11-08 to close a gap). Authored directly; every expansion and leading
term is re-checked with SymPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.AMERICAN.value,
]

POLYNOMIAL_FUNCTIONS = NoteContent(
    topic_title="Polynomial Functions: Identifying, Degree & End Behavior",
    topic="Functions",
    curriculum="American curriculum",
    level="Algebra 2",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="foundation",
    why_it_matters=(
        "Before you can sketch, factor or solve a polynomial, you need to recognise one and read its "
        "vital signs: its degree, its leading coefficient and what its graph does at the far left and "
        "far right. These few facts tell you the shape of the graph before you plot a single point."
    ),
    key_ideas=[
        "A polynomial is a sum of terms $ax^n$ where every power $n$ is a whole number "
        "$(0,1,2,3,\\ldots)$. Negative powers, fractional powers, $x$ in a denominator, $x$ under a "
        "root and $x$ in an exponent are not allowed.",
        "Standard form lists the terms in descending powers. The degree is the highest power, the "
        "leading coefficient is the number in front of it, and the constant term is the term with no $x$.",
        "Names by degree: constant (0), linear (1), quadratic (2), cubic (3), quartic (4), quintic (5). "
        "Names by number of terms: monomial (1), binomial (2), trinomial (3).",
        "End behavior depends only on the leading term. Even degree: both ends go the same way. Odd "
        "degree: the ends go opposite ways. A positive leading coefficient makes the right-hand end go up.",
        "A polynomial of degree $n$ has at most $n$ real zeros and at most $n-1$ turning points.",
    ],
    formulas=[
        r"$$P(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$$",
        r"$$a_n\neq0,\quad n\in\{0,1,2,\ldots\}$$",
        r"$$\text{degree } n \Rightarrow \text{at most } n \text{ zeros and at most } n-1 \text{ turning points}$$",
    ],
    visual_explanation=(
        "Four graphs, one for each combination of even or odd degree and positive or negative leading "
        "coefficient, show the four possible end behaviors."
    ),
    graph=None,
    worked_example={
        "prompt": "For $f(x)=3x^2-2x^5+7+x$, write $f$ in standard form and state its degree, leading "
        "coefficient, constant term and end behavior.",
        "steps": [
            {
                "step_number": 1,
                "work": "Powers $2,\\ 5,\\ 0,\\ 1$",
                "explanation": "Every power is a whole number, so $f$ is a polynomial.",
            },
            {
                "step_number": 2,
                "work": "$f(x)=-2x^5+3x^2+x+7$",
                "explanation": "Standard form: rewrite in descending powers.",
            },
            {
                "step_number": 3,
                "work": "Degree $5$ (quintic), leading coefficient $-2$, constant term $7$",
                "explanation": "Read these off the standard form, not off the order the question wrote the terms in.",
            },
            {
                "step_number": 4,
                "work": "$x\\to+\\infty:\\ f(x)\\to-\\infty$, and $x\\to-\\infty:\\ f(x)\\to+\\infty$",
                "explanation": "Odd degree, so the ends point opposite ways. Negative leading coefficient, so the right end goes down.",
            },
        ],
        "result": "$$f(x)=-2x^5+3x^2+x+7$$\n$$\\text{degree }5,\\ \\text{leading coefficient }-2:\\ \\text{rises to the left, falls to the right}$$",
    },
    extra_worked_examples=[
        {
            "prompt": "Which of these are polynomials? $g(x)=4x^{-2}+1$, $h(x)=\\sqrt{x}+3$, "
            "$k(x)=\\dfrac{x^2+1}{3}$, $m(x)=2^x$, $p(x)=\\sqrt5\\,x^3-\\pi x$",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$g$: power $-2$",
                    "explanation": "A negative power is $x$ in a denominator, so $g$ is not a polynomial.",
                },
                {
                    "step_number": 2,
                    "work": "$h$: $\\sqrt{x}=x^{1/2}$",
                    "explanation": "A fractional power, so $h$ is not a polynomial.",
                },
                {
                    "step_number": 3,
                    "work": "$k(x)=\\tfrac13x^2+\\tfrac13$",
                    "explanation": "Dividing by a number is fine: the powers are whole numbers, so $k$ is a polynomial (a quadratic).",
                },
                {
                    "step_number": 4,
                    "work": "$m$: $x$ is in the exponent",
                    "explanation": "This is an exponential function, not a polynomial.",
                },
                {
                    "step_number": 5,
                    "work": "$p$: powers $3$ and $1$",
                    "explanation": "Irrational coefficients such as $\\sqrt5$ and $\\pi$ are allowed, so $p$ is a polynomial (a cubic).",
                },
            ],
            "result": "$$\\text{Polynomials: } k \\text{ and } p$$",
        },
    ],
    why_the_method_works=(
        "For very large $|x|$, the highest power grows far faster than all the others: when $x=100$, "
        "$x^5$ is ten billion while $3x^2$ is only thirty thousand. So the leading term alone decides "
        "the sign of $P(x)$ far out on either side. An even power is positive for both large positive "
        "and large negative $x$ (both ends match); an odd power keeps the sign of $x$ (the ends are "
        "opposite). A negative leading coefficient flips both ends."
    ),
    common_mistakes=[
        "Reading the degree or leading coefficient from the first term written instead of the highest power.",
        "Calling $\\dfrac{1}{x}$, $\\sqrt{x}$ or $2^x$ a polynomial. Only whole-number powers of $x$ are allowed.",
        "For a factored polynomial, forgetting a sign: $(1-x)$ contributes $-x$, which makes the leading "
        "coefficient negative.",
        "Saying a degree-$n$ polynomial has exactly $n-1$ turning points. It is at most $n-1$: "
        "$y=x^3$ has none.",
    ],
    exam_tips=[
        "Always rewrite in standard form before answering anything else.",
        "For a polynomial in factored form, find the leading term by multiplying only the highest-power "
        "part of each bracket. There is no need to expand fully.",
        "Describe end behavior with arrow notation: '$x\\to\\infty,\\ f(x)\\to\\infty$'. In a sketch, draw "
        "the two end arrows first.",
    ],
    calculator_guidance=(
        "Graph the polynomial with a wide window (for example $-10\\le x\\le10$) to see its end "
        "behavior, then zoom in to count zeros and turning points."
    ),
    memory_trick=(
        "Arms: an even degree raises or lowers both arms together, like a touchdown signal. An odd degree "
        "points the arms in opposite directions, like a disco pose. A positive leading coefficient puts "
        "the right arm up."
    ),
    quick_practice={
        "prompt": "State the degree, leading coefficient and end behavior of $P(x)=(2x-1)(x+3)^2$.",
        "answer": "$$\\text{Leading term } 2x^3:\\ \\text{degree }3,\\ \\text{leading coefficient }2$$\n"
        "$$\\text{falls to the left, rises to the right}$$",
    },
    challenge_question={
        "prompt": "For $P(x)=(1-x)(x+2)^2(x-4)$, find the degree and leading coefficient, describe the "
        "end behavior, and state the greatest possible number of turning points.",
        "answer": "$$\\text{Leading term }-x^4:\\ \\text{degree }4,\\ \\text{leading coefficient }-1$$\n"
        "$$\\text{both ends fall}$$\n$$\\text{at most 3 turning points}$$",
    },
    verified=True,
    verification_notes=[
        "Checked with SymPy in tests/test_notes_content.py: the standard form of 3x^2-2x^5+7+x, the "
        "expansion of (2x-1)(x+3)^2 (leading term 2x^3) and of (1-x)(x+2)^2(x-4) (leading term -x^4), "
        "and that k(x)=(x^2+1)/3 is a polynomial while x^-2, sqrt(x) and 2^x are not.",
    ],
)
