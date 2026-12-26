"""Synthetic division and the Rational Root Theorem, written for the
American curriculum's Algebra 2 & Precalculus functions unit (added
2026-11-08 to close a gap: the library only taught long division).
Authored directly. The main worked example divides the same polynomial as
polynomial_division.py's long-division example, so the two pages give the
same quotient and remainder. Every table, root and factorisation is
re-checked with SymPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.AMERICAN.value,
]

SYNTHETIC_DIVISION = NoteContent(
    topic_title="Synthetic Division & the Rational Root Theorem",
    topic="Algebra",
    curriculum="American curriculum",
    level="Algebra 2",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Synthetic division is the fast way to divide a polynomial by $(x-c)$: no $x$'s, no long "
        "subtraction, just a row of numbers. Together with the Rational Root Theorem it gives a "
        "complete method for factoring a cubic or quartic and finding all of its zeros, which is "
        "what most Algebra 2 polynomial questions ask for."
    ),
    key_ideas=[
        "Synthetic division only works for a divisor of the form $(x-c)$. Write $c$ (the zero of the "
        "divisor) in the box: for $(x-3)$ write $3$, for $(x+2)$ write $-2$.",
        "List every coefficient in descending powers, writing $0$ for any missing power. Then repeat: "
        "bring down, multiply by $c$, add the column.",
        "The last number is the remainder, and it equals $P(c)$. The other numbers are the "
        "coefficients of the quotient, which is one degree lower than $P(x)$.",
        "A remainder of $0$ means $(x-c)$ is a factor and $c$ is a zero of $P(x)$.",
        "Rational Root Theorem: if $P(x)$ has integer coefficients, every rational zero $\\frac{p}{q}$ "
        "(in lowest terms) has $p$ a factor of the constant term and $q$ a factor of the leading "
        "coefficient. This gives a short list of candidates to test.",
    ],
    formulas=[
        r"$$P(x)=(x-c)\,Q(x)+R$$",
        r"$$R=P(c)$$",
        r"$$\text{possible rational zeros}=\pm\dfrac{\text{factors of the constant term}}{\text{factors of the leading coefficient}}$$",
    ],
    visual_explanation=(
        "Picture a short table: $c$ in a box on the left, the coefficients along the top row. Each "
        "column is filled by multiplying the number below the line by $c$ and adding."
    ),
    graph=None,
    worked_example={
        "prompt": "Use synthetic division to divide $P(x)=2x^3-5x^2-4x+6$ by $(x-3)$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$c=3$; coefficients $2,\\ -5,\\ -4,\\ 6$",
                "explanation": "The divisor is $(x-3)$, so $c=3$. No powers are missing, so no zeros are needed.",
            },
            {
                "step_number": 2,
                "work": "Bring down $2$",
                "explanation": "The first coefficient always drops straight below the line.",
            },
            {
                "step_number": 3,
                "work": "$2\\times3=6$, and $-5+6=1$",
                "explanation": "Multiply by $c$, write it under the next coefficient, and add the column.",
            },
            {
                "step_number": 4,
                "work": "$1\\times3=3$, and $-4+3=-1$",
                "explanation": "Repeat: multiply the new bottom number by $3$, then add.",
            },
            {
                "step_number": 5,
                "work": "$-1\\times3=-3$, and $6+(-3)=3$",
                "explanation": "The last column gives the remainder.",
            },
            {
                "step_number": 6,
                "work": r"$$\begin{array}{r|rrrr} 3 & 2 & -5 & -4 & 6\\ & & 6 & 3 & -3\\ \hline & 2 & 1 & -1 & 3\end{array}$$",
                "explanation": "The finished table. The bottom row $2,\\ 1,\\ -1$ is the quotient (degree 2), and $3$ is the remainder.",
            },
        ],
        "result": "$$\\text{Quotient}=2x^2+x-1$$\n$$\\text{Remainder}=3$$",
    },
    extra_worked_examples=[
        {
            "prompt": "Find all the zeros of $P(x)=2x^3+3x^2-11x-6$.",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$\\pm1,\\ \\pm2,\\ \\pm3,\\ \\pm6,\\ \\pm\\tfrac12,\\ \\pm\\tfrac32$",
                    "explanation": "Rational Root Theorem: $p$ divides $-6$ and $q$ divides $2$.",
                },
                {
                    "step_number": 2,
                    "work": "$P(1)=-12$, $P(-1)=6$, $P(2)=16+12-22-6=0$",
                    "explanation": "Test the easiest candidates first. $P(2)=0$, so $x=2$ is a zero.",
                },
                {
                    "step_number": 3,
                    "work": r"$$\begin{array}{r|rrrr} 2 & 2 & 3 & -11 & -6\\ & & 4 & 14 & 6\\ \hline & 2 & 7 & 3 & 0\end{array}$$",
                    "explanation": "Divide by $(x-2)$. The remainder is $0$, as expected, and the quotient is $2x^2+7x+3$.",
                },
                {
                    "step_number": 4,
                    "work": "$2x^2+7x+3=(2x+1)(x+3)$",
                    "explanation": "The quotient is a quadratic, so factor it (or use the quadratic formula).",
                },
            ],
            "result": "$$P(x)=(x-2)(2x+1)(x+3)$$\n$$x=2,\\quad x=-\\tfrac12,\\quad x=-3$$",
        },
        {
            "prompt": "Divide $x^4-3x^2+5x-2$ by $(x+2)$.",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$c=-2$; coefficients $1,\\ 0,\\ -3,\\ 5,\\ -2$",
                    "explanation": "The divisor $(x+2)$ is $(x-(-2))$, so $c=-2$. There is no $x^3$ term, so write a $0$ for it.",
                },
                {
                    "step_number": 2,
                    "work": r"$$\begin{array}{r|rrrrr} -2 & 1 & 0 & -3 & 5 & -2\\ & & -2 & 4 & -2 & -6\\ \hline & 1 & -2 & 1 & 3 & -8\end{array}$$",
                    "explanation": "Bring down, multiply by $-2$, add, all the way along.",
                },
                {
                    "step_number": 3,
                    "work": "$P(-2)=16-12-10-2=-8$",
                    "explanation": "Check: the remainder must equal $P(-2)$.",
                },
            ],
            "result": "$$\\text{Quotient}=x^3-2x^2+x+3$$\n$$\\text{Remainder}=-8$$",
        },
    ],
    why_the_method_works=(
        "Synthetic division is long division with the $x$'s taken out. Every step of long division "
        "by $(x-c)$ multiplies by $(x-c)$ and subtracts; writing $c$ instead of $-c$ in the box turns "
        "each subtraction into an addition, so only the coefficients need to be written down. The "
        "remainder equals $P(c)$ because $P(x)=(x-c)Q(x)+R$, and putting $x=c$ makes the first term zero."
    ),
    common_mistakes=[
        "Using the wrong sign for $c$: dividing by $(x+4)$ means $c=-4$, not $4$.",
        "Leaving out a missing power. $x^3-7x+6$ must be written as $1,\\ 0,\\ -7,\\ 6$, or every "
        "later column is wrong.",
        "Subtracting the column instead of adding it.",
        "Reading the quotient with the same degree as $P(x)$. It is always one degree lower: four "
        "numbers before the remainder in a quartic mean a cubic quotient.",
        "Dividing by $(2x-1)$ with $c=\\tfrac12$ and forgetting to divide the quotient by $2$ at the end.",
    ],
    exam_tips=[
        "Check every remainder with the Remainder Theorem: one substitution, $P(c)$, catches most slips.",
        "When hunting for zeros, list the Rational Root Theorem candidates first, then test $\\pm1$ and "
        "$\\pm2$ before the fractions. A graphing calculator shows which candidates are worth trying.",
        "Once you find one zero of a cubic, stop testing: the quotient is a quadratic, so factor it or "
        "use the quadratic formula to get the other two zeros (they may be irrational).",
        "If a question says 'show that $(x-c)$ is a factor', a remainder of $0$ in your table is the proof. "
        "Say so in words.",
    ],
    calculator_guidance=(
        "Graph $y=P(x)$ and look where it crosses the $x$-axis: the crossings tell you which Rational Root "
        "Theorem candidates to test first.\n"
        "Use the table of values to check $P(c)$ for the remainder."
    ),
    memory_trick=(
        "'Down, times, add.' Bring the first number down, times by $c$, add the column, and repeat."
    ),
    quick_practice={
        "prompt": "Use synthetic division to find the quotient and remainder when $x^3-6x^2+11x-6$ "
        "is divided by $(x-1)$.",
        "answer": "$$\\text{Quotient}=x^2-5x+6$$\n$$\\text{Remainder}=0$$",
    },
    challenge_question={
        "prompt": "Find all the zeros of $P(x)=3x^3-4x^2-17x+6$.",
        "answer": "$$P(x)=(x-3)(3x-1)(x+2)$$\n$$x=3,\\quad x=\\tfrac13,\\quad x=-2$$",
    },
    verified=True,
    verification_notes=[
        "Synthetic division rows recomputed in tests/test_notes_content.py: [2,-5,-4,6] by 3 gives "
        "[2,1,-1,3]; [2,3,-11,-6] by 2 gives [2,7,3,0]; [1,0,-3,5,-2] by -2 gives [1,-2,1,3,-8]; "
        "[1,-6,11,-6] by 1 gives [1,-5,6,0]; [3,-4,-17,6] by 3 gives [3,5,-2,0]. Every factorisation "
        "is checked with SymPy.",
    ],
)
