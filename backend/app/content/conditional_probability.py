"""Fifty-seventh notes topic overall, and the third in the Probability
bucket (after basic_probability_rules.py and tree_and_venn_diagrams.py,
whose without-replacement tree diagrams this page names formally as
conditional probability). Part of the batch finishing the gap-analysis
list (see standard_form.py's docstring for the general batch/free-tier-
quota reasoning). Every probability below is independently recomputed
with exact fraction/decimal arithmetic in tests/test_notes_content.py.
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

CONDITIONAL_PROBABILITY = NoteContent(
    topic_title="Conditional Probability",
    topic="Probability",
    curriculum="IB Mathematics AA SL",
    level="SL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "'Without replacement' tree diagrams were already secretly conditional probability — "
        "this topic gives that idea a name and a formula, and two-way tables make it concrete: "
        "new information about what's already happened genuinely changes what's still possible."
    ),
    key_ideas=[
        r"$P(A\,|\,B)$ means 'the probability of $A$, GIVEN that $B$ has already happened' — "
        "the sample space shrinks to just the outcomes where $B$ occurred.",
        r"$P(A\,|\,B)=\dfrac{P(A\cap B)}{P(B)}$ — divide the probability both happen by the "
        "probability of the condition alone.",
        r"Two events are independent exactly when $P(A\,|\,B)=P(A)$ — knowing $B$ happened "
        "doesn't change the probability of $A$ at all.",
        "A two-way table organises conditional probability problems clearly: read the relevant "
        "ROW or COLUMN total as the new (conditional) sample space.",
    ],
    formulas=[
        r"$$P(A\,|\,B)=\dfrac{P(A\cap B)}{P(B)}$$",
    ],
    visual_explanation=(
        "Picture the full sample space as a large rectangle, with event $B$ as a smaller region "
        "inside it. Once you're told $B$ has happened, the 'universe' of possibility shrinks "
        "down to JUST that smaller region — $P(A\\,|\\,B)$ asks what fraction of that "
        "now-smaller region also satisfies $A$, which is exactly the overlap $A\\cap B$ divided "
        "by the size of $B$ alone."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "In a survey of 100 people, 60 own a car, 45 own a bike, and 30 own both. Find "
            "$P(\\text{owns a bike}\\,|\\,\\text{owns a car})$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$P(\\text{car})=\\dfrac{60}{100}, \\quad P(\\text{bike}\\cap\\text{car})=\\dfrac{30}{100}$",
                "explanation": "Identify the relevant probabilities directly from the survey counts.",
            },
            {
                "step_number": 2,
                "work": "$P(\\text{bike}\\,|\\,\\text{car})=\\dfrac{P(\\text{bike}\\cap\\text{car})}{P(\\text{car})}$",
                "explanation": "Apply the conditional probability formula.",
            },
            {
                "step_number": 3,
                "work": "$=\\dfrac{30/100}{60/100}=\\dfrac{30}{60}$",
                "explanation": "Substitute and simplify — the $/100$ cancels top and bottom.",
            },
            {
                "step_number": 4,
                "work": "$=0.5$",
                "explanation": "Simplify the fraction.",
            },
        ],
        "result": "$$P(\\text{bike}\\,|\\,\\text{car})=0.5$$",
    },
    why_the_method_works=(
        r"Restricting attention to only the people who own a car (60 out of 100) redefines the "
        "sample space to just that group — asking 'what fraction of car owners also own a "
        "bike' is directly asking for $\\dfrac{30}{60}$, the number owning both divided by the "
        "number owning a car. The formula "
        r"$P(A|B)=\dfrac{P(A\cap B)}{P(B)}$ is just this same idea written using probabilities "
        "(fractions of the whole 100) instead of raw counts — the 100 cancels out either way."
    ),
    common_mistakes=[
        r"Computing $P(B\,|\,A)$ when the question asks for $P(A\,|\,B)$ — these are generally "
        "NOT equal, and swapping them gives a different (wrong) answer.",
        r"Dividing by $P(A\cap B)$ instead of $P(B)$, or using the wrong event as the "
        "denominator.",
        "Using unconditional probabilities from a two-way table's grand total, when the "
        "question actually specifies a condition that restricts to one row or column.",
        r"Assuming two events are independent (and using $P(A)\times P(B)$) without checking "
        r"whether $P(A\,|\,B)$ actually equals $P(A)$ first.",
    ],
    exam_tips=[
        "For two-way table questions, physically circle or highlight the relevant row/column "
        "given by the condition first — it makes identifying the new, smaller sample space much "
        "clearer.",
        r"Write out $P(A\,|\,B)=\dfrac{P(A\cap B)}{P(B)}$ explicitly before substituting numbers "
        "— it's easy to swap $A$ and $B$ by mistake without this step.",
        "Double-check independence claims by actually computing both sides of "
        r"$P(A\,|\,B)=P(A)$ rather than assuming it from the context.",
    ],
    calculator_guidance=(
        "No calculator method replaces correctly identifying the conditioning event and "
        "restricting the sample space — a calculator is only useful for the final division "
        "once the right numbers have been identified."
    ),
    memory_trick=(
        "\"Given means shrink the world\" — whatever comes after the bar is the new, smaller "
        "sample space everything else is measured against."
    ),
    quick_practice={
        "prompt": "A card is drawn from a standard 52-card deck. Find $P(\\text{King}\\,|\\,\\text{face card})$.",
        "answer": r"$$P(\text{King}\,|\,\text{face card})=\dfrac{1}{3}$$",
    },
    challenge_question={
        "prompt": (
            "In a class, $P(\\text{French})=0.6$, $P(\\text{Spanish})=0.3$, and "
            "$P(\\text{French}\\cap\\text{Spanish})=0.15$. Find $P(\\text{Spanish}\\,|\\,\\text{French})$."
        ),
        "answer": "$$P(\\text{Spanish}\\,|\\,\\text{French})=0.25$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed: (30/100)/(60/100)=0.5 (worked example). Quick practice: 12 "
        "face cards in a deck (J,Q,K x4 suits), 4 of them are Kings, so 4/12=1/3. Challenge: "
        "0.15/0.6=0.25 (see tests/test_notes_content.py).",
    ],
)
