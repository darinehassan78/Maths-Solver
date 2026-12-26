"""Twenty-third notes topic overall, and the first in the Logarithms and
Exponentials bucket (previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every numeric answer was computed with Python, not by hand,
and independently re-verified in tests/test_notes_content.py by
substituting each answer back into the original exponential equation.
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

LAWS_OF_LOGARITHMS = NoteContent(
    topic_title="Laws of Logarithms & Solving Exponential Equations",
    topic="Logarithms and Exponentials",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Logarithms are the tool for solving equations where the unknown sits in the exponent — "
        "compound interest, population growth, radioactive decay, pH and the Richter scale are "
        "all exponential models, and logs are how you actually solve 'when' or 'how much' "
        "questions about them."
    ),
    key_ideas=[
        r"$\log_a x=y$ means exactly the same thing as $a^y=x$ — a logarithm IS an exponent, just "
        "written a different way.",
        r"Product law: $\log(xy)=\log x+\log y$. Quotient law: $\log\left(\dfrac{x}{y}\right)="
        r"\log x-\log y$. Power law: $\log(x^n)=n\log x$.",
        r"$\log_a a=1$ and $\log_a 1=0$ for any valid base $a$ — worth spotting instantly rather "
        "than computing.",
        r"To solve $a^x=b$ for $x$, take $\log$ of both sides and use the power law to bring the "
        r"exponent down: $x=\dfrac{\log b}{\log a}$.",
        "Harder equations: if both sides are powers of the same number, match the bases and equate the "
        "exponents. If the bases differ, take logs and collect the $x$ terms. If you see $a^{2x}$ and "
        "$a^x$ together, substitute $u=a^x$. After solving a log equation, reject any answer that makes "
        "a log argument zero or negative.",
    ],
    formulas=[
        r"$$\log_a x = y \iff a^y=x$$",
        r"$$\log(xy)=\log x+\log y, \quad \log\!\left(\dfrac{x}{y}\right)=\log x-\log y, \quad \log(x^n)=n\log x$$",
        r"$$a^x=b \implies x=\dfrac{\log b}{\log a}$$",
    ],
    visual_explanation=(
        "Think of a logarithm as answering the question \"what power do I need?\" — "
        r"$\log_2 8=3$ because $2$ needs to be cubed to reach $8$. Solving $a^x=b$ is exactly this "
        "question in reverse: $x$ is unknown, so taking logs of both sides turns the unknown "
        "EXPONENT into an unknown you can isolate with ordinary algebra, using the power law to "
        "pull it out of the exponent position."
    ),
    graph=None,
    worked_example={
        "prompt": "Solve $5^x=30$ for $x$, giving your answer to 3 significant figures.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\log(5^x)=\\log(30)$",
                "explanation": "Take $\\log$ of both sides — any consistent base works, since both sides stay equal.",
            },
            {
                "step_number": 2,
                "work": "$x\\log(5)=\\log(30)$",
                "explanation": "Apply the power law to bring the exponent $x$ down as a multiplier.",
            },
            {
                "step_number": 3,
                "work": "$x=\\dfrac{\\log(30)}{\\log(5)}$",
                "explanation": "Divide both sides by $\\log(5)$ to isolate $x$.",
            },
            {
                "step_number": 4,
                "work": "$x\\approx2.11$",
                "explanation": "Evaluate on a calculator and round to 3 significant figures.",
            },
        ],
        "result": "$$x\\approx2.11 \\text{ (3 s.f.)}$$",
    },
    # Harder exponential and log equations (added 2026-11-08 for the American
    # curriculum's Algebra 2 unit; each answer is re-checked in
    # tests/test_notes_content.py by substituting it back in).
    extra_worked_examples=[
        {
            "prompt": "Solve $8^x=4^{x+1}$ without a calculator.",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$(2^3)^x=(2^2)^{x+1}$",
                    "explanation": "Both $8$ and $4$ are powers of $2$, so write them with a common base.",
                },
                {
                    "step_number": 2,
                    "work": "$2^{3x}=2^{2x+2}$",
                    "explanation": "Multiply the powers.",
                },
                {
                    "step_number": 3,
                    "work": "$3x=2x+2$",
                    "explanation": "Equal powers of the same base have equal exponents.",
                },
            ],
            "result": "$$x=2$$",
        },
        {
            "prompt": "Solve $3^{x+1}=5^{x-2}$, giving your answer to 3 significant figures.",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$(x+1)\\ln3=(x-2)\\ln5$",
                    "explanation": "The bases are different, so take logs of both sides and use the power law. Keep the brackets.",
                },
                {
                    "step_number": 2,
                    "work": "$x\\ln3+\\ln3=x\\ln5-2\\ln5$",
                    "explanation": "Expand both sides.",
                },
                {
                    "step_number": 3,
                    "work": "$x(\\ln5-\\ln3)=\\ln3+2\\ln5$",
                    "explanation": "Collect the $x$ terms on one side and factor out $x$.",
                },
                {
                    "step_number": 4,
                    "work": "$x=\\dfrac{\\ln3+2\\ln5}{\\ln5-\\ln3}$",
                    "explanation": "Divide, then evaluate on a calculator.",
                },
            ],
            "result": "$$x\\approx8.45 \\text{ (3 s.f.)}$$",
        },
        {
            "prompt": "Solve $4^x-6\\cdot2^x+8=0$.",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$4^x=(2^x)^2$",
                    "explanation": "Spot that $4^x$ is the square of $2^x$: this is a quadratic in disguise.",
                },
                {
                    "step_number": 2,
                    "work": "Let $u=2^x$: $u^2-6u+8=0$",
                    "explanation": "Substitute to get an ordinary quadratic.",
                },
                {
                    "step_number": 3,
                    "work": "$(u-2)(u-4)=0$, so $u=2$ or $u=4$",
                    "explanation": "Factor and solve for $u$.",
                },
                {
                    "step_number": 4,
                    "work": "$2^x=2\\Rightarrow x=1$, and $2^x=4\\Rightarrow x=2$",
                    "explanation": "Go back to $x$. If a value of $u$ were negative or zero, it would give no solution, since $2^x>0$.",
                },
            ],
            "result": "$$x=1 \\text{ or } x=2$$",
        },
        {
            "prompt": "Solve $\\log_2(x+3)+\\log_2(x-3)=4$.",
            "steps": [
                {
                    "step_number": 1,
                    "work": "$\\log_2\\big[(x+3)(x-3)\\big]=4$",
                    "explanation": "Product law: combine into a single logarithm.",
                },
                {
                    "step_number": 2,
                    "work": "$x^2-9=2^4=16$",
                    "explanation": "Rewrite in exponential form: $\\log_2 N=4$ means $N=2^4$.",
                },
                {
                    "step_number": 3,
                    "work": "$x^2=25$, so $x=5$ or $x=-5$",
                    "explanation": "Solve the quadratic.",
                },
                {
                    "step_number": 4,
                    "work": "Reject $x=-5$",
                    "explanation": "At $x=-5$, $\\log_2(x-3)=\\log_2(-8)$ is undefined. Always check that every log argument is positive.",
                },
            ],
            "result": "$$x=5$$",
        },
    ],
    why_the_method_works=(
        r"Logarithms are defined so that $\log_a(a^k)=k$ for any $k$ — taking a log and raising "
        "to a power undo each other, exactly like square-rooting undoes squaring. Taking log of "
        "both sides of $a^x=b$ is a valid operation because applying the same function to two "
        "equal quantities keeps them equal, and the power law then legally extracts the exponent "
        "$x$ from its otherwise inaccessible position."
    ),
    common_mistakes=[
        r"Writing $\log(x+y)=\log x+\log y$ — the product law applies to a PRODUCT $xy$, never to "
        "a sum.",
        r"Computing $\dfrac{\log 30}{\log 5}$ as $\log 30-\log 5$ (confusing DIVISION of two log "
        r"values with the quotient LAW $\log(x/y)$, which is a different operation entirely).",
        r"Forgetting the power law only pulls out an exponent that applies to the WHOLE base — "
        r"$\log(2\cdot3^x)\neq x\log(2\cdot3)$, since the $2$ isn't raised to the power $x$.",
        r"Trying to take the log of a negative number or zero, which isn't defined for real logarithms.",
    ],
    exam_tips=[
        "Take logs of both sides as your very first move whenever the unknown is stuck in an "
        "exponent — it works for any base, so use whichever log button your calculator has (log "
        "or ln, doesn't matter which, as long as you use the SAME one on both sides).",
        "Simplify with the log laws BEFORE evaluating anything numerically — combining logs "
        "algebraically first avoids rounding errors building up across several steps.",
        r"Spot the freebies: $\log_a 1=0$ and $\log_a a=1$ instantly, without a calculator.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the log button computes base-10 logarithms directly, and ln computes "
        "natural logarithms — either works for solving $a^x=b$ since the base cancels in the "
        r"ratio $\dfrac{\log b}{\log a}$; just don't mix log and ln in the same calculation."
    ),
    memory_trick=(
        "\"Product adds, quotient subtracts, power multiplies out front\" — say the three laws in "
        "that order and they're hard to mix up."
    ),
    quick_practice={
        "prompt": "Solve $2^x=50$ for $x$, giving your answer to 3 significant figures.",
        "answer": "$$x\\approx5.64 \\text{ (3 s.f.)}$$",
    },
    challenge_question={
        "prompt": "Solve $3^{2x-1}=40$ for $x$, giving your answer to 3 significant figures.",
        "answer": "$$x\\approx2.18 \\text{ (3 s.f.)}$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py by substituting back into the original equation: "
        "log(30)/log(5)=2.1132... (5**2.1133 approx 30). Quick practice: log(50)/log(2)=5.6438... "
        "(2**5.6439 approx 50). Challenge: x=(log(40)/log(3)+1)/2=2.1789..., and "
        "3**(2*2.1789-1) evaluates to exactly 40 to within floating-point tolerance.",
    ],
)
