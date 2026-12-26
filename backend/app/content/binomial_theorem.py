"""Binomial Theorem for positive integer powers — requested by the user
2026-10-07 as a separate page from binomial_expansion.py (which covers only
rational/negative powers). Written for every curriculum that teaches it, with
the places where Edexcel IAL / A-Level and IB AA SL / HL differ called out
inside the sections with UPPERCASE labels, the same convention as
financial_maths.py. Every number below was computed with SymPy, not by hand,
and is re-verified in tests/test_notes_content.py.

The calculator key sequences (fx-991EX, fx-CG50, TI-84) are written from the
manufacturers' documented layouts but haven't been checked on a physical
calculator.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
]

BINOMIAL_THEOREM = NoteContent(
    topic_title="The Binomial Theorem (Positive Integer Powers)",
    topic="Algebra",
    curriculum="Edexcel International A-Level",
    level="Pure 2 / A-Level Pure Year 1 / IB AA SL 1.9",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Multiplying out $(2-3x)^5$ bracket by bracket takes five long multiplications and "
        "is easy to get wrong. The Binomial Theorem writes down every term in one line, and "
        "lets you jump straight to a single term (say, the coefficient of $x^7$ in "
        "$(1+2x)^{12}$) without expanding the rest. It also underpins the binomial "
        "distribution in statistics, and the series for rational and negative powers you "
        "meet later."
    ),
    key_ideas=[
        "For a positive whole-number power $n$, $(a+b)^n$ has exactly $n+1$ terms. The power "
        "of $a$ counts DOWN from $n$ to $0$ while the power of $b$ counts UP from $0$ to $n$, "
        "and the two powers in every term always add to $n$.",
        r"The number in front of each term is a binomial coefficient $\binom{n}{r}$ (also "
        r"written ${}^nC_r$ or $_nC_r$), the number of ways to choose $r$ of the $n$ brackets "
        "to take $b$ from. You can read them off row $n$ of Pascal's triangle or work them out "
        "with the factorial formula.",
        r"The general term $\binom{n}{r}a^{n-r}b^r$ is the term containing $b^r$. It is the "
        r"$(r+1)$th term, because counting starts at $r=0$.",
        r"Keep signs and coefficients INSIDE the brackets: in $(2-3x)^5$, $a=2$ and "
        r"$b=-3x$, so every power of $b$ carries both the $-$ and the $3$.",
        "EDEXCEL IAL (P2) / A-LEVEL (PURE YEAR 1): questions use $(a+bx)^n$, usually asking "
        "for the first 3 or 4 terms in ascending powers of $x$, finding an unknown constant "
        "from a given coefficient, or using the expansion to estimate a number such as "
        "$1.97^5$. The formula and the $\\binom{n}{r}$ definition are in the formula booklet.",
        "IB AA SL (1.9): the same theorem, and IB also likes brackets with negative powers of "
        r"$x$ such as $\left(2x-\dfrac{1}{x^2}\right)^6$, where you use the general term to "
        "find the constant term or a given power of $x$. Paper 1 has no calculator, so you "
        r"must be able to work out $\binom{n}{r}$ by hand.",
        "IB AA HL (AHL 1.10): everything above, plus counting with permutations and "
        r"combinations (${}^nP_r$ and ${}^nC_r$), and extending the expansion to rational and "
        "negative powers (see the Binomial Expansion for Rational and Negative Powers page).",
    ],
    formulas=[
        r"$$(a+b)^n = a^n + \binom{n}{1}a^{n-1}b + \binom{n}{2}a^{n-2}b^2 + \cdots + \binom{n}{r}a^{n-r}b^r + \cdots + b^n, \quad n\in\mathbb{N}$$",
        r"$$\binom{n}{r} = {}^nC_r = \dfrac{n!}{r!\,(n-r)!}$$",
        r"$$\text{General term: } T_{r+1} = \binom{n}{r}a^{n-r}b^r$$",
        r"$$(1+x)^n = 1 + nx + \dfrac{n(n-1)}{2!}x^2 + \dfrac{n(n-1)(n-2)}{3!}x^3 + \cdots + x^n$$",
    ],
    visual_explanation=(
        "Follow the three steps below to see how $(a+b)^4$ is built: where the numbers come "
        "from, how they line up with the powers of $a$ and $b$, and why the middle number "
        "is $6$."
    ),
    graph=None,
    binomial_diagram={
        "n": 4,
        "pascal_rows": [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]],
        "addition_example": (4, 2),
        "choose_r": 2,
        "choose_selections": ["bbaa", "baba", "baab", "abba", "abab", "aabb"],
    },
    worked_example={
        "prompt": "(a) Find the first four terms of $(2-3x)^5$ in ascending powers of $x$. "
        "(b) Use your answer to estimate $1.97^5$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$a=2,\\quad b=-3x,\\quad n=5$",
                "explanation": "Identify $a$, $b$ and $n$. The minus sign belongs to $b$.",
            },
            {
                "step_number": 2,
                "work": "$\\binom{5}{0}=1,\\quad \\binom{5}{1}=5,\\quad \\binom{5}{2}=10,\\quad \\binom{5}{3}=10$",
                "explanation": "Coefficients from row $5$ of Pascal's triangle: $1,5,10,10,5,1$.",
            },
            {
                "step_number": 3,
                "work": "$(2-3x)^5 = 2^5 + 5(2^4)(-3x) + 10(2^3)(-3x)^2 + 10(2^2)(-3x)^3 + \\cdots$",
                "explanation": "Write each term as coefficient $\\times$ power of $a$ $\\times$ power of $b$.",
            },
            {
                "step_number": 4,
                "work": "$= 32 + 5(16)(-3x) + 10(8)(9x^2) + 10(4)(-27x^3) + \\cdots$",
                "explanation": "Work out each power separately: $(-3x)^2=9x^2$ and $(-3x)^3=-27x^3$.",
            },
            {
                "step_number": 5,
                "work": "$= 32 - 240x + 720x^2 - 1080x^3 + \\cdots$",
                "explanation": "Multiply out. The signs alternate because odd powers of $-3x$ are negative.",
            },
            {
                "step_number": 6,
                "work": "$(2-3x)^5 \\quad \\text{looks like} \\quad (1.97)^5$",
                "explanation": "Part (b): the idea is to make the bracket $2-3x$ equal $1.97$. Then $(2-3x)^5$ IS $1.97^5$, and we already have its expansion from part (a).",
            },
            {
                "step_number": 7,
                "work": "$2-3x = 1.97 \\implies 3x = 0.03 \\implies x = 0.01$",
                "explanation": "Solve for $x$. Check: $2 - 3(0.01) = 2 - 0.03 = 1.97$.",
            },
            {
                "step_number": 8,
                "work": "$-240(0.01) = -2.4,\\quad 720(0.01)^2 = 720(0.0001) = 0.072,\\quad -1080(0.01)^3 = -1080(0.000001) = -0.00108$",
                "explanation": "Put $x=0.01$ into each term ONE AT A TIME (the first term, $32$, has no $x$ so it stays $32$). Notice each term is much smaller than the one before, because $x$ is tiny.",
            },
            {
                "step_number": 9,
                "work": "$32 - 2.4 = 29.6, \\quad 29.6 + 0.072 = 29.672, \\quad 29.672 - 0.00108 = 29.67092$",
                "explanation": "Add the four terms ONE AT A TIME, keeping a running total and watching the signs: subtract $2.4$, add $0.072$, subtract $0.00108$. So $1.97^5 \\approx 29.67092$.",
            },
            {
                "step_number": 10,
                "work": "$\\text{next term} = \\binom{5}{4}(2)(-3x)^4 = 5 \\times 2 \\times 81x^4 = 810x^4 = 810(0.01)^4 = 0.0000081$",
                "explanation": "Why is it OK to stop after four terms? The expansion has more terms, but we ignored them. The next one is only $0.0000081$ (eight millionths), far too small to change our answer. A calculator gives $1.97^5 = 29.670928\\ldots$, so our estimate $29.67092$ matches it to $6$ significant figures.",
            },
        ],
        "result": "$$\\text{(a) } 32 - 240x + 720x^2 - 1080x^3 \\qquad \\text{(b) } 1.97^5 \\approx 29.67092$$",
    },
    why_the_method_works=(
        "Writing $(a+b)^n$ as $n$ brackets multiplied together, every term of the answer comes "
        "from picking either $a$ or $b$ from each bracket. A term with $b^r$ means you picked "
        "$b$ from $r$ brackets and $a$ from the other $n-r$, giving $a^{n-r}b^r$. The number of "
        "ways to choose which $r$ brackets is $\\binom{n}{r}$, so that is how many copies of "
        "$a^{n-r}b^r$ get added together. Pascal's rule "
        "$\\binom{n}{r}=\\binom{n-1}{r-1}+\\binom{n-1}{r}$ says the same thing: the last "
        "bracket either gives a $b$ or it doesn't."
    ),
    common_mistakes=[
        "Forgetting to raise the coefficient: writing $(-3x)^2$ as $-3x^2$ or $3x^2$ instead "
        "of $9x^2$. Always put $b$ in brackets before applying the power.",
        "Dropping the minus sign: in $(2-3x)^5$ the odd powers of $b$ are negative, so the "
        "terms must alternate in sign.",
        "Off-by-one on the general term: the term in $b^r$ is the $(r+1)$th term, so the 4th "
        "term uses $r=3$, not $r=4$.",
        "Giving the term when the question asks for the coefficient (or the other way "
        "round): the coefficient of $x^2$ in $720x^2$ is $720$, without the $x^2$.",
        "For brackets like $\\left(2x-\\dfrac{1}{x^2}\\right)^6$, guessing which term is "
        "constant instead of writing the power of $x$ in the general term and setting it "
        "equal to $0$.",
    ],
    exam_tips=[
        "Read whether the question wants ascending powers of $x$ (constant first) or "
        "descending (highest power first), and how many terms. Extra terms earn no marks.",
        "Find an unknown constant by writing the given coefficient as an equation, e.g. if "
        "the coefficient of $x^2$ in $(1+kx)^6$ is $60$, then $\\binom{6}{2}k^2=60$, so "
        "$15k^2=60$ and $k=\\pm 2$. Check whether the question rules out the negative root.",
        "EDEXCEL IAL / A-LEVEL: for an estimate like $1.97^5$, show the value of $x$ you "
        "substituted. It is usually worth a mark on its own.",
        "IB AA SL / HL Paper 1: work out $\\binom{n}{r}$ with the cancelled form "
        "$\\dfrac{n(n-1)\\cdots(n-r+1)}{r!}$, e.g. $\\binom{8}{3}=\\dfrac{8\\times7\\times6}{3\\times2\\times1}=56$, "
        "rather than full factorials.",
        "For a product such as $(1+x)(2-3x)^5$, you only need the terms of the expansion "
        "that can multiply to give the power you want. Write those down and ignore the rest.",
    ],
    calculator_guidance=(
        "Binomial coefficients: Casio fx-991EX, type $n$, press SHIFT then $\\div$ (nCr), "
        "type $r$, press $=$. Casio fx-CG50, in the Run-Matrix app type $n$, press OPTN, F6, "
        "F3 (PROB), F3 (nCr), type $r$, press EXE. TI-84, type $n$, press MATH, scroll right "
        "to PROB, choose nCr, type $r$, press ENTER. To check a full expansion, substitute a "
        "value such as $x=0.1$ into the original bracket and into your terms: they should "
        "agree closely. EDEXCEL IAL / A-LEVEL: a calculator is allowed on these papers. "
        "IB AA: Paper 2 allows the GDC, but Paper 1 does not, so practise by hand too."
    ),
    memory_trick=(
        "\"Down, up, choose\": the power of $a$ goes DOWN, the power of $b$ goes UP, and the "
        "number in front is $n$ CHOOSE $r$, where $r$ is the power of $b$. The two powers "
        "always add to $n$."
    ),
    quick_practice={
        "prompt": "Find the coefficient of $x^3$ in the expansion of $(1+2x)^7$.",
        "answer": "$$\\binom{7}{3}(2)^3 = 35\\times 8 = 280$$",
    },
    challenge_question={
        "prompt": "Find the constant term in the expansion of "
        "$\\left(2x-\\dfrac{1}{x^2}\\right)^6$.",
        "answer": "$$\\text{General term } \\binom{6}{r}(2x)^{6-r}\\left(-x^{-2}\\right)^r \\text{ has power } x^{6-3r}, \\text{ so } r=2: \\ \\binom{6}{2}(2)^4 = 240$$",
    },
    verified=True,
    verification_notes=[
        "Checked with SymPy: expand((2-3x)^5) gives 32-240x+720x^2-1080x^3+810x^4-243x^5, "
        "matching the first four terms. Substituting x=0.01 gives 29.67092, and 1.97^5 = "
        "29.6709280757, so the estimate is correct to 6 significant figures. Coefficient of "
        "x^3 in (1+2x)^7 is 280. The constant term of (2x-1/x^2)^6 is 240. All are re-checked "
        "in tests/test_notes_content.py.",
    ],
)
