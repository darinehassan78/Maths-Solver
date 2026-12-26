"""A "toolkit" reference page in the same MethodsGuideContent shape as
factorising_methods.py: every arithmetic and geometric sequence/series
formula (nth term, sum of n terms, sum to infinity) side by side, each with
its own exam-style worked example. Requested by the user 2026-10-02. The
two full single-topic pages (arithmetic-sequences, geometric-sequences)
already exist and are linked from here rather than re-explained.

Hand-authored, not run through the live generate pipeline (there is no live
generator for MethodsGuideContent yet; see factorising_methods.py). Every
answer was computed with Python and is independently re-verified in
tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import MethodEntry, MethodsGuideContent

# Sum-of-n-terms and sum-to-infinity formulas are A-Level / IB / Algebra 2
# content. GCSE only covers nth terms, so GCSE is deliberately left out.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

SEQUENCES_AND_SERIES_EXAM_GUIDE = MethodsGuideContent(
    topic_title="Arithmetic & Geometric Sequences: Formulas & Exam-Style Questions",
    topic="Sequences and Series",
    curriculum="IB Mathematics AA SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="reference",
    why_it_matters=(
        "Sequences and series come up in almost every paper, and nearly every question is one "
        "of the six formulas below. The hard part is not the algebra but picking the right "
        "formula: arithmetic or geometric, a single term or a sum, a finite sum or an infinite "
        "one. This page puts every formula on one sheet, gives a checklist for choosing between "
        "them, and works through one exam-style question for each. Notation: "
        r"$u_1$ is the first term (some textbooks write $a$), $d$ is the common difference, "
        r"$r$ is the common ratio, $u_n$ is the $n$th term and $S_n$ is the sum of the first $n$ "
        "terms."
    ),
    decision_guide=[
        "Subtract consecutive terms. Is the difference always the same? Then it is ARITHMETIC: "
        r"$d=u_2-u_1$.",
        "Divide consecutive terms. Is the ratio always the same? Then it is GEOMETRIC: "
        r"$r=\dfrac{u_2}{u_1}$.",
        "Does the question ask for ONE term ('the 20th term', 'the value of $u_{10}$')? Use the "
        r"$n$th-term formula: $u_n=u_1+(n-1)d$ or $u_n=u_1r^{n-1}$.",
        "Does it ask for a TOTAL ('the sum of the first 30 terms', 'total distance', 'total "
        r"saved')? Use a sum formula: $S_n$.",
        "Does it say 'sum to infinity', 'converges', or 'the series continues forever'? It must "
        r"be geometric with $|r|<1$. Use $S_\infty=\dfrac{u_1}{1-r}$.",
        "Two pieces of information and two unknowns (e.g. two terms given)? Write two equations "
        r"and solve them simultaneously, dividing for geometric ($r^{k}$) and subtracting for "
        r"arithmetic ($kd$).",
        "Asked for 'the least $n$' or 'how many terms'? Form an inequality with $S_n$, solve "
        "it (or use the calculator's table), and round UP to the next whole number.",
    ],
    methods=[
        MethodEntry(
            name="Arithmetic: nth term",
            when_to_use=(
                "The terms go up or down by the same amount each time, and you need one "
                "particular term, or you are given two terms and need $u_1$ and $d$."
            ),
            formula=r"$$u_n=u_1+(n-1)d$$",
            mini_example={
                "prompt": (
                    "The 3rd term of an arithmetic sequence is 13 and the 8th term is 33. Find "
                    "the first term, the common difference, and the 20th term."
                ),
                "steps": [
                    {
                        "step_number": 1,
                        "work": r"$u_1+2d=13,\qquad u_1+7d=33$",
                        "explanation": "Write each given term with the nth-term formula (n = 3 and n = 8).",
                    },
                    {
                        "step_number": 2,
                        "work": r"$5d=20 \;\Rightarrow\; d=4$",
                        "explanation": "Subtract the first equation from the second to remove the first term.",
                    },
                    {
                        "step_number": 3,
                        "work": r"$u_1=13-2(4)=5$",
                        "explanation": "Substitute back into either equation.",
                    },
                    {
                        "step_number": 4,
                        "work": r"$u_{20}=5+19\times4=81$",
                        "explanation": "Use the formula with n = 20. The bracket is (n − 1) = 19, not 20.",
                    },
                ],
                "result": r"$$u_1=5,\quad d=4,\quad u_{20}=81$$",
            },
            common_pitfall=(
                r"Writing $u_n=u_1+nd$. The first term has had NO differences added yet, so the "
                r"$n$th term has only $(n-1)$ of them."
            ),
            see_also_slug="arithmetic-sequences",
        ),
        MethodEntry(
            name="Arithmetic: sum of n terms",
            when_to_use=(
                "You need the total of the first n terms of an arithmetic sequence. Use the "
                r"$(u_1+u_n)$ version when you already know the last term."
            ),
            formula=r"$$S_n=\dfrac{n}{2}\big(2u_1+(n-1)d\big)=\dfrac{n}{2}\big(u_1+u_n\big)$$",
            mini_example={
                "prompt": "Find the sum of all the multiples of 7 between 100 and 500.",
                "steps": [
                    {
                        "step_number": 1,
                        "work": r"$u_1=105,\quad u_n=497,\quad d=7$",
                        "explanation": (
                            "The first multiple of 7 above 100 is 7 × 15 = 105. The last below "
                            "500 is 7 × 71 = 497."
                        ),
                    },
                    {
                        "step_number": 2,
                        "work": r"$105+(n-1)7=497 \;\Rightarrow\; n-1=56 \;\Rightarrow\; n=57$",
                        "explanation": "Use the nth-term formula to count how many terms there are.",
                    },
                    {
                        "step_number": 3,
                        "work": r"$S_{57}=\dfrac{57}{2}(105+497)=\dfrac{57}{2}\times602=17157$",
                        "explanation": "First and last terms are both known, so use the (u₁ + uₙ) form.",
                    },
                ],
                "result": r"$$S_{57}=17157$$",
            },
            common_pitfall=(
                "Counting the terms as (497 − 105) ÷ 7 = 56. That counts the GAPS between terms. "
                "There is always one more term than gaps, so n = 57."
            ),
            see_also_slug="arithmetic-sequences",
        ),
        MethodEntry(
            name="Arithmetic: finding n from a sum",
            when_to_use=(
                "'How many terms are needed for the sum to exceed…?' The unknown is n itself, so "
                r"the sum formula becomes a quadratic inequality in $n$."
            ),
            formula=r"$$\dfrac{n}{2}\big(2u_1+(n-1)d\big)>\text{target}$$",
            mini_example={
                "prompt": (
                    "For the arithmetic series 3 + 7 + 11 + …, find the least number of terms "
                    "needed for the sum to exceed 1000."
                ),
                "steps": [
                    {
                        "step_number": 1,
                        "work": r"$S_n=\dfrac{n}{2}\big(6+4(n-1)\big)=n(2n+1)=2n^2+n$",
                        "explanation": "Substitute u₁ = 3 and d = 4, then simplify.",
                    },
                    {
                        "step_number": 2,
                        "work": r"$2n^2+n-1000>0 \;\Rightarrow\; n>22.11\ldots$",
                        "explanation": (
                            "Solve the quadratic 2n² + n − 1000 = 0 (formula or GDC). Only the "
                            "positive root matters, since n counts terms."
                        ),
                    },
                    {
                        "step_number": 3,
                        "work": r"$S_{22}=990<1000,\qquad S_{23}=1081>1000$",
                        "explanation": "n must be a whole number, so round UP and check both sides.",
                    },
                ],
                "result": r"$$n=23$$",
            },
            common_pitfall=(
                "Rounding 22.11 to the nearest whole number (22). At n = 22 the sum is only 990, "
                "so the answer must be rounded UP to 23."
            ),
            see_also_slug="arithmetic-sequences",
        ),
        MethodEntry(
            name="Geometric: nth term",
            when_to_use=(
                "Each term is multiplied by the same number to get the next, and you need one "
                "particular term, or you are given two terms and need $u_1$ and $r$."
            ),
            formula=r"$$u_n=u_1r^{\,n-1}$$",
            mini_example={
                "prompt": (
                    "In a geometric sequence the 2nd term is 12 and the 5th term is −96. Find the "
                    "common ratio, the first term, and the 10th term."
                ),
                "steps": [
                    {
                        "step_number": 1,
                        "work": r"$u_1r=12,\qquad u_1r^{4}=-96$",
                        "explanation": "Write each given term with the nth-term formula (n = 2 and n = 5).",
                    },
                    {
                        "step_number": 2,
                        "work": r"$r^{3}=\dfrac{-96}{12}=-8 \;\Rightarrow\; r=-2$",
                        "explanation": "DIVIDE the equations to cancel the first term.",
                    },
                    {
                        "step_number": 3,
                        "work": r"$u_1=\dfrac{12}{-2}=-6$",
                        "explanation": "Substitute r back into the first equation.",
                    },
                    {
                        "step_number": 4,
                        "work": r"$u_{10}=-6\times(-2)^{9}=-6\times(-512)=3072$",
                        "explanation": "Put the negative ratio in brackets before raising it to a power.",
                    },
                ],
                "result": r"$$r=-2,\quad u_1=-6,\quad u_{10}=3072$$",
            },
            common_pitfall=(
                r"Typing $-2^{9}$ instead of $(-2)^{9}$ on the calculator. Without brackets only "
                "the 2 is raised to the power, and the sign of the answer can come out wrong."
            ),
            see_also_slug="geometric-sequences",
        ),
        MethodEntry(
            name="Geometric: sum of n terms",
            when_to_use=(
                "You need the total of the first n terms of a geometric sequence (any r except 1). "
                r"Use the $(r^n-1)$ form when $r>1$ and the $(1-r^n)$ form when $r<1$, so the "
                "numbers stay positive."
            ),
            formula=r"$$S_n=\dfrac{u_1\left(r^{n}-1\right)}{r-1}=\dfrac{u_1\left(1-r^{n}\right)}{1-r},\quad r\neq1$$",
            mini_example={
                "prompt": (
                    "For the geometric series 2 + 6 + 18 + …, find the least value of n for which "
                    "the sum of the first n terms exceeds 10 000."
                ),
                "steps": [
                    {
                        "step_number": 1,
                        "work": r"$u_1=2,\quad r=\dfrac{6}{2}=3$",
                        "explanation": "Find the ratio by dividing consecutive terms.",
                    },
                    {
                        "step_number": 2,
                        "work": r"$S_n=\dfrac{2\left(3^{n}-1\right)}{3-1}=3^{n}-1$",
                        "explanation": "Substitute into the sum formula (r > 1, so use the (rⁿ − 1) form).",
                    },
                    {
                        "step_number": 3,
                        "work": r"$3^{n}-1>10000 \;\Rightarrow\; n>\dfrac{\ln10001}{\ln3}=8.38\ldots$",
                        "explanation": "Solve the inequality with logarithms (or the GDC table).",
                    },
                    {
                        "step_number": 4,
                        "work": r"$S_8=6560<10000,\qquad S_9=19682>10000$",
                        "explanation": "Round UP to the next whole number and check both sides.",
                    },
                ],
                "result": r"$$n=9$$",
            },
            common_pitfall=(
                r"Using $r^{\,n-1}$ (the nth-term power) inside the sum formula. The SUM formula "
                r"uses $r^{n}$."
            ),
            see_also_slug="geometric-sequences",
        ),
        MethodEntry(
            name="Geometric: sum to infinity",
            when_to_use=(
                r"The geometric series goes on forever and $|r|<1$ (the terms shrink towards 0), "
                "so the total settles down to a fixed value. Key words: 'sum to infinity', "
                "'converges', 'total distance travelled'."
            ),
            formula=r"$$S_\infty=\dfrac{u_1}{1-r},\quad \text{only if } |r|<1$$",
            mini_example={
                "prompt": (
                    "A geometric series has first term 24 and sum to infinity 96. Find the common "
                    "ratio and the 4th term."
                ),
                "steps": [
                    {
                        "step_number": 1,
                        "work": r"$\dfrac{24}{1-r}=96$",
                        "explanation": "Substitute u₁ = 24 into the sum-to-infinity formula.",
                    },
                    {
                        "step_number": 2,
                        "work": r"$1-r=\dfrac{24}{96}=0.25 \;\Rightarrow\; r=0.75$",
                        "explanation": "Rearrange for r. Check: |0.75| < 1, so the sum to infinity exists.",
                    },
                    {
                        "step_number": 3,
                        "work": r"$u_4=24\times0.75^{3}=10.125$",
                        "explanation": "Use the nth-term formula with n = 4.",
                    },
                ],
                "result": r"$$r=0.75,\quad u_4=10.125$$",
            },
            common_pitfall=(
                r"Using $S_\infty$ when $|r|\ge1$. The terms never shrink, so there is no sum to "
                r"infinity. Always state the condition $|r|<1$ in your answer: it is often worth "
                "a mark on its own."
            ),
            see_also_slug="geometric-sequences",
        ),
    ],
    memory_trick=(
        "\"Arithmetic ADDS, geometric MULTIPLIES.\" A difference (d) comes from subtracting, a "
        "ratio (r) comes from dividing. Infinity only works when the terms SHRINK: |r| < 1."
    ),
    quick_practice={
        "prompt": r"Evaluate $\displaystyle\sum_{k=1}^{20}(3k+2)$.",
        "answer": r"$$u_1=5,\ u_{20}=62,\ S_{20}=\dfrac{20}{2}(5+62)=670$$",
    },
    challenge_question={
        "prompt": (
            r"The geometric series $1+(2x-1)+(2x-1)^{2}+\cdots$ has a sum to infinity. "
            r"(a) Find the set of possible values of $x$. (b) Find the sum to infinity when $x=0.8$."
        ),
        "answer": r"$$\text{(a) } |2x-1|<1 \Rightarrow 0<x<1 \qquad \text{(b) } r=0.6,\ S_\infty=\dfrac{1}{1-0.6}=2.5$$",
    },
    verified=True,
    verification_notes=[
        "Every answer computed with Python (not by hand) and re-verified in "
        "tests/test_notes_content.py. Arithmetic nth term: u1+2d=13, u1+7d=33 gives d=4, u1=5, "
        "u20=81. Multiples of 7 from 105 to 497: 57 terms, sum 17157. 3+7+11+...: S22=990, "
        "S23=1081, so n=23. Geometric nth term: r^3=-8, r=-2, u1=-6, u10=3072. 2+6+18+...: "
        "S8=6560, S9=19682, so n=9. Sum to infinity: r=0.75, u4=10.125. Quick practice: 670. "
        "Challenge: 0<x<1; x=0.8 gives r=0.6, S_inf=2.5.",
    ],
)
