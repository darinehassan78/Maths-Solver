"""Twenty-sixth notes topic overall, and the first in the Probability
bucket (previously empty). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every probability below is independently recomputed with plain
fraction arithmetic in tests/test_notes_content.py.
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

BASIC_PROBABILITY_RULES = NoteContent(
    topic_title="Basic Probability Rules",
    topic="Probability",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Every harder probability topic — tree diagrams, conditional probability, the binomial "
        "and normal distributions — is built entirely on these few combining rules. Get these "
        "solid and every 'more complicated-looking' probability question is really just this "
        "toolkit applied more than once."
    ),
    key_ideas=[
        r"$P(\text{event})=\dfrac{\text{favourable outcomes}}{\text{total possible outcomes}}$, "
        "always a number between 0 and 1 inclusive.",
        r"Addition rule: $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ — subtracting the overlap stops it "
        "being counted twice.",
        r"Mutually exclusive events can't both happen: $P(A\cap B)=0$, so the rule simplifies to "
        r"$P(A\cup B)=P(A)+P(B)$.",
        r"Independent events don't affect each other: $P(A\cap B)=P(A)\times P(B)$ — this "
        "shortcut only applies when the events are genuinely independent.",
        r"Complement rule: $P(\text{not }A)=1-P(A)$ — often the fastest route when 'at least one' "
        "is involved.",
    ],
    formulas=[
        r"$$P(A\cup B)=P(A)+P(B)-P(A\cap B)$$",
        r"$$P(A\cap B)=P(A)\times P(B) \quad (\text{independent events only})$$",
        r"$$P(\text{not }A)=1-P(A)$$",
    ],
    visual_explanation=(
        "Picture a Venn diagram with two overlapping circles, $A$ and $B$, inside a rectangle "
        "representing every possible outcome. Adding $P(A)$ and $P(B)$ counts the overlapping "
        "middle region TWICE, so subtracting $P(A\\cap B)$ once corrects it back to the true size "
        "of the combined shaded region. When the circles don't overlap at all (mutually "
        "exclusive), there's nothing to subtract."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "A bag contains 5 red, 3 blue, and 2 green balls. One ball is drawn at random. Find "
            "$P(\\text{red or blue})$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$P(\\text{red})=\\dfrac{5}{10}=0.5, \\quad P(\\text{blue})=\\dfrac{3}{10}=0.3$",
                "explanation": "There are 10 balls in total; find each individual probability first.",
            },
            {
                "step_number": 2,
                "work": "$\\text{red and blue are mutually exclusive}$",
                "explanation": "A single ball can't be both colours at once, so there's no overlap to subtract.",
            },
            {
                "step_number": 3,
                "work": "$P(\\text{red or blue})=P(\\text{red})+P(\\text{blue})=0.5+0.3$",
                "explanation": "Use the simplified addition rule for mutually exclusive events.",
            },
        ],
        "result": "$$P(\\text{red or blue})=0.8$$",
    },
    why_the_method_works=(
        "Probability is just a proportion of equally likely outcomes, so combining events is "
        "fundamentally a counting problem: 'red or blue' outcomes are simply the red outcomes "
        "together with the blue outcomes. When the two groups share no outcomes (mutually "
        "exclusive), counting them separately and adding is exact; when they DO overlap, adding "
        "double-counts the shared outcomes, which is precisely why the general addition rule "
        "subtracts that overlap back out."
    ),
    common_mistakes=[
        r"Adding $P(A)+P(B)$ without checking whether $A$ and $B$ overlap — this only works when "
        "they're mutually exclusive.",
        r"Multiplying $P(A)\times P(B)$ for events that AREN'T actually independent — this "
        "shortcut silently gives a wrong answer whenever one event affects the other.",
        "Giving a probability greater than 1 or less than 0 without noticing something has gone "
        "wrong in the working.",
        r"Confusing $P(A\cap B)$ (both happen) with $P(A\cup B)$ (at least one happens) — a "
        "single symbol swap that flips the entire answer.",
    ],
    exam_tips=[
        "Always check for the words 'mutually exclusive' or 'independent' in the question — they "
        "tell you exactly which simplified rule you're allowed to use.",
        "For 'at least one' questions, it's almost always faster to find the complement — "
        "P(none) — and subtract from 1, rather than adding up every individual case.",
        "Sketch a quick Venn diagram or two-way table for anything involving 'and'/'or' with "
        "overlapping groups — it makes the addition rule's subtraction visually obvious.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: there's no dedicated probability solver, but converting every "
        "probability to a fraction over a common total (as in the worked example) keeps "
        "arithmetic exact and easy to check by eye."
    ),
    memory_trick=(
        "\"Or means add, and means times — but only for independent, and don't double-count the "
        "overlap.\" — the whole topic compressed into one sentence."
    ),
    quick_practice={
        "prompt": "A fair die is rolled twice. Find the probability of getting a 6 on both rolls.",
        "answer": r"$$P(\text{6 and 6})=\dfrac{1}{36}$$",
    },
    challenge_question={
        "prompt": (
            "In a class of 30 students, 18 play football, 12 play basketball, and 7 play both. "
            "Find the probability that a randomly selected student plays football or basketball."
        ),
        "answer": r"$$P(F\cup B)=\dfrac{23}{30}$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with plain fraction arithmetic: 5/10+3/10=0.8 (mutually "
        "exclusive, worked example). Quick practice: (1/6)*(1/6)=1/36 (independent rolls). "
        "Challenge: 18/30+12/30-7/30=23/30 (addition rule correcting for the 7-student overlap) "
        "(see tests/test_notes_content.py).",
    ],
)
