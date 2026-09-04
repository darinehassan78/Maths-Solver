"""Thirty-second notes topic overall, and the first in the Binomial
Distribution bucket (previously empty). Deliberately built on top of
basic_probability_rules.py's independent/mutually-exclusive foundations
rather than repeating them. Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every probability below was computed with Python, not by
hand, and independently re-verified in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

BINOMIAL_DISTRIBUTION = NoteContent(
    topic_title="The Binomial Distribution",
    topic="Binomial Distribution",
    curriculum="IB Mathematics AA SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Repeated yes/no trials — coin flips, pass/fail tests, defective/working products off a "
        "production line — all follow the exact same probability pattern. The binomial "
        "distribution turns 'how many successes out of n tries' into a single formula, instead of "
        "listing every possible outcome by hand."
    ),
    key_ideas=[
        r"$X\sim B(n,p)$ describes $n$ independent trials, each with the same probability $p$ of "
        "'success'; $X$ counts the total number of successes.",
        r"$P(X=r)=\dbinom{n}{r}p^r(1-p)^{n-r}$ — choose which $r$ of the $n$ trials succeed "
        "$\\left(\\dbinom{n}{r}\\text{ ways}\\right)$, then multiply by the probability of that "
        "exact sequence.",
        r"$E(X)=np$ and $\text{Var}(X)=np(1-p)$ — quick formulas for the mean and variance, no "
        "need to build the whole distribution to find them.",
        "Four conditions must all hold: a FIXED number of trials, only TWO possible outcomes per "
        "trial, a CONSTANT probability of success, and INDEPENDENT trials.",
    ],
    formulas=[
        r"$$P(X=r)=\binom{n}{r}p^r(1-p)^{n-r}$$",
        r"$$E(X)=np, \quad \text{Var}(X)=np(1-p)$$",
    ],
    visual_explanation=(
        r"Picture a tree diagram with $n$ branching points, success or failure at each one. Any "
        r"ONE specific sequence with exactly $r$ successes has probability $p^r(1-p)^{n-r}$ "
        r"(multiply along that one path); $\dbinom{n}{r}$ then counts how many different paths "
        r"through the tree have exactly $r$ successes scattered among the $n$ trials. Multiplying "
        "the two together adds up every one of those equally-likely paths at once."
    ),
    graph=None,
    worked_example={
        "prompt": "A fair coin is tossed 8 times. Find the probability of getting exactly 5 heads.",
        "steps": [
            {
                "step_number": 1,
                "work": "$X\\sim B(8,0.5), \\quad \\text{want } P(X=5)$",
                "explanation": "8 independent tosses, constant $p=0.5$ each time — a binomial setup.",
            },
            {
                "step_number": 2,
                "work": "$\\dbinom{8}{5}=56$",
                "explanation": "Count the number of ways to choose which 5 of the 8 tosses are heads.",
            },
            {
                "step_number": 3,
                "work": "$P(X=5)=56\\times(0.5)^5\\times(0.5)^3$",
                "explanation": "Multiply by the probability of any one specific sequence with 5 heads and 3 tails.",
            },
            {
                "step_number": 4,
                "work": "$P(X=5)=56\\times(0.5)^8=\\dfrac{56}{256}=0.21875$",
                "explanation": "Simplify: $(0.5)^5\\times(0.5)^3=(0.5)^8$.",
            },
        ],
        "result": "$$P(X=5)=0.21875$$",
    },
    why_the_method_works=(
        r"Every specific ordered sequence of $r$ successes and $n-r$ failures has the SAME "
        r"probability $p^r(1-p)^{n-r}$, because the trials are independent — probabilities along "
        r"any single path just multiply. Since $P(X=r)$ doesn't care about the ORDER successes "
        r"happened in, only the total count, every one of those equally-probable sequences counts "
        r"toward the same event, and $\dbinom{n}{r}$ is exactly the number of such sequences."
    ),
    common_mistakes=[
        r"Forgetting the binomial coefficient $\dbinom{n}{r}$ entirely — computing only "
        r"$p^r(1-p)^{n-r}$, which is the probability of one specific ORDER, not the total "
        "probability of $r$ successes in any order.",
        r"Mixing up $p$ (probability of success) and $1-p$ (probability of failure) in the "
        "formula.",
        "Using the binomial distribution when trials aren't actually independent, or when $p$ "
        "changes between trials (e.g. drawing objects without replacement).",
        r"Computing $P(X\ge r)$ as $P(X=r)$ — 'at least' requires summing several individual "
        "probabilities (or using $1-P(X<r)$), not just one term.",
    ],
    exam_tips=[
        "Explicitly check and state all four binomial conditions when a question asks you to "
        "justify the model — this is often its own mark.",
        r"For 'at least one' questions, use the complement: $P(X\ge1)=1-P(X=0)$ is almost always "
        "faster than adding up every other case.",
        "Use your calculator's built-in binomial probability function for the arithmetic once "
        "you've correctly identified $n$, $p$, and $r$ — the setup is where the real marks are.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Statistics app's Distribution menu (DIST → Binomial → Bpd for "
        "exact $P(X=r)$, Bcd for cumulative $P(X\\le r)$) computes binomial probabilities "
        "directly — much faster than expanding the formula by hand once $n$, $p$, $r$ are known."
    ),
    memory_trick=(
        "\"Choose it, then chance it\" — first count the ways with the binomial coefficient, then "
        "multiply by the chance of one of those ways happening."
    ),
    quick_practice={
        "prompt": "$X\\sim B(10,0.3)$. Find $P(X=4)$, to 4 decimal places.",
        "answer": "$$P(X=4)\\approx0.2001$$",
    },
    challenge_question={
        "prompt": "$X\\sim B(6,0.25)$. Find $P(X\\ge1)$, to 4 decimal places.",
        "answer": "$$P(X\\ge1)\\approx0.8220$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py: C(8,5)*(0.5)**8=56/256=0.21875 exactly. Quick practice: "
        "C(10,4)*(0.3)**4*(0.7)**6=0.200120949, rounds to 0.2001. Challenge: "
        "1-(0.75)**6=0.822021484375, rounds to 0.8220.",
    ],
)
