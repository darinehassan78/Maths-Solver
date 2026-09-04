"""Thirty-sixth notes topic overall, and the first in the Hypothesis
Testing bucket (previously empty). Deliberately built on top of
normal_distribution.py's standardisation and cumulative-probability
foundations rather than repeating them. Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every z-value and p-value below was computed with SciPy, not
by hand or a printed table, and independently re-verified in
tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# Hypothesis testing for a mean is IB AA HL content (not AA SL, which
# doesn't cover it), and appears in both AI SL and AI HL, plus A-Level
# Statistics and Edexcel IAL.
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_HL.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

HYPOTHESIS_TESTING_MEAN = NoteContent(
    topic_title="Hypothesis Testing: Testing a Population Mean",
    topic="Hypothesis Testing",
    curriculum="IB Mathematics AI SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "A single sample can never PROVE a claim about a whole population, but hypothesis testing "
        "gives a rigorous way to decide whether sample evidence is strong enough to doubt an "
        "assumed claim — exactly how new drugs, manufacturing processes, and scientific results "
        "get evaluated before anyone trusts them."
    ),
    key_ideas=[
        r"A hypothesis test checks whether sample evidence is strong enough to reject an assumed "
        r"claim (the null hypothesis, $H_0$) in favour of an alternative ($H_1$).",
        "The p-value is the probability of getting a result at least as extreme as the one "
        "observed, ASSUMING $H_0$ is true — a small p-value means the observed result would be "
        "surprising if $H_0$ were actually correct.",
        r"Reject $H_0$ if the p-value is less than the significance level (commonly 5% or 1%); "
        r"otherwise, there isn't enough evidence to reject $H_0$ — which is NOT the same as "
        r"proving $H_0$ true.",
        "A one-tailed test checks for a change in one specific direction ('greater than' or "
        "'less than'); a two-tailed test checks for any change at all ('not equal to').",
    ],
    formulas=[
        r"$$z=\dfrac{\bar{x}-\mu_0}{\sigma/\sqrt{n}}$$",
    ],
    visual_explanation=(
        "Picture the normal distribution $H_0$ predicts the sample mean should follow, centred on "
        r"the claimed value $\mu_0$. The test statistic $z$ measures how many standard errors the "
        "OBSERVED sample mean sits from that claimed centre. The p-value is the area in the tail "
        "beyond that point — a sample mean way out in the tail is exactly the kind of surprising "
        "result that casts doubt on the original claim."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "A machine is supposed to fill bottles with mean volume 500 ml, with known standard "
            "deviation 12 ml. A random sample of 36 bottles has a mean of 495 ml. Test, at the 5% "
            "significance level, whether the machine is underfilling bottles."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$H_0:\\mu=500, \\quad H_1:\\mu<500$",
                "explanation": "'Underfilling' means a DECREASE, so this is a one-tailed test in the lower direction.",
            },
            {
                "step_number": 2,
                "work": "$z=\\dfrac{495-500}{12/\\sqrt{36}}=\\dfrac{-5}{2}=-2.5$",
                "explanation": "Standardise the sample mean using the known population standard deviation and sample size.",
            },
            {
                "step_number": 3,
                "work": "$p\\text{-value}=P(Z<-2.5)\\approx0.0062$",
                "explanation": "Find the area in the lower tail beyond this $z$-value.",
            },
            {
                "step_number": 4,
                "work": "$0.0062<0.05$",
                "explanation": "Compare the p-value to the 5% significance level.",
            },
        ],
        "result": (
            "$$p\\approx0.0062<0.05 \\implies \\text{reject } H_0\\text{: significant evidence "
            "the machine is underfilling.}$$"
        ),
    },
    why_the_method_works=(
        r"If $H_0$ were true, the sample mean would follow a known, specific normal distribution "
        r"— so a probability CAN be attached to how unusual the observed sample mean is under "
        "that assumption. A very small p-value means the observed data would be a genuinely rare "
        r"event if $H_0$ were true, which is exactly the logical trigger for doubting $H_0$ rather "
        "than accepting an implausible coincidence."
    ),
    common_mistakes=[
        r"Concluding a hypothesis test 'proves' $H_0$ is true when the p-value is large — "
        r"failing to reject $H_0$ only means there isn't enough evidence against it, not that "
        "it's confirmed.",
        "Using a one-tailed p-value when the question actually describes a two-tailed test (or "
        "vice versa) — always check the wording ('increased'/'decreased' vs 'changed') first.",
        r"Comparing the TEST STATISTIC $z$ directly to the significance level instead of "
        "comparing the p-value (or comparing $z$ to the correct critical value).",
        "Forgetting to state the conclusion in the context of the original problem, not just as "
        "'reject $H_0$' with no explanation of what that means practically.",
    ],
    exam_tips=[
        r"Always state $H_0$ and $H_1$ explicitly and clearly before any calculation — this is "
        "almost always its own mark.",
        "Decide one-tailed vs two-tailed from the wording of $H_1$ BEFORE finding a p-value or "
        "critical value — the direction changes which one you need.",
        "Write a final conclusion in words, referencing the actual context (not just 'reject "
        "$H_0$') — a bare symbolic conclusion often loses the final mark.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Statistics app's Test menu (Z-Test, for a known population "
        "standard deviation) computes the test statistic and p-value directly from the sample "
        "mean, size, and hypothesised mean — enter values directly rather than standardising by "
        "hand."
    ),
    memory_trick=(
        "\"Small p, say bye to $H_0$\" — a small p-value is the trigger to reject the null "
        "hypothesis; a p-value that isn't small means the evidence just isn't strong enough."
    ),
    quick_practice={
        "prompt": (
            "A factory claims its light bulbs last a mean of 1200 hours, with known standard "
            "deviation 80 hours. A sample of 64 bulbs has a mean lifetime of 1180 hours. Find the "
            "test statistic $z$ for testing $H_0:\\mu=1200$ against $H_1:\\mu<1200$."
        ),
        "answer": "$$z=-2$$",
    },
    challenge_question={
        "prompt": (
            "Using the quick practice's $z=-2$, find the p-value, to 4 decimal places, and state "
            "whether $H_0$ is rejected at the 5% significance level."
        ),
        "answer": "$$p\\approx0.0228<0.05 \\implies \\text{reject } H_0$$",
    },
    verified=True,
    verification_notes=[
        "Every value computed with SciPy (not by hand or a table) and re-verified in "
        "tests/test_notes_content.py: (495-500)/(12/6)=-2.5, and norm.cdf(-2.5)=0.0062096..., "
        "rounds to 0.0062. Quick practice: (1180-1200)/(80/8)=-2. Challenge: "
        "norm.cdf(-2)=0.0227501..., rounds to 0.0228.",
    ],
)
