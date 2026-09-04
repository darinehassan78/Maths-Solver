"""Forty-third notes topic overall, and the second in the Probability
bucket (after basic_probability_rules.py, whose addition/multiplication
rules this page builds on directly rather than re-deriving). Authored
directly (see quadratic_formula_and_discriminant.py's docstring for the
free-tier-quota reasoning). Every probability below is independently
recomputed with exact fraction arithmetic in tests/test_notes_content.py.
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

TREE_AND_VENN_DIAGRAMS = NoteContent(
    topic_title="Tree Diagrams & Venn Diagrams",
    topic="Probability",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "The addition and multiplication rules are easy to apply wrong once a problem has "
        "several steps or overlapping categories — tree diagrams and Venn diagrams organise that "
        "complexity visually, so the right combination of rules becomes almost automatic to spot."
    ),
    key_ideas=[
        "On a tree diagram, MULTIPLY probabilities ALONG a single branch path (one specific "
        "sequence of outcomes); ADD the results from DIFFERENT branch paths that all lead to the "
        "outcome you want.",
        "'Without replacement' problems change the probabilities on later branches, since the "
        "total pool shrinks — always update the denominator explicitly for the second set of "
        "branches.",
        "A Venn diagram sorts outcomes into overlapping circles for each event, with the "
        r"overlapping region showing $A\cap B$ — read a probability directly by counting (or "
        "summing) whichever regions the question describes.",
        r"Set notation translates directly onto Venn diagram regions: $A\cup B$ ('or', "
        r"everything in either circle), $A\cap B$ ('and', the overlap only), $A'$ ('not $A$', "
        "everything outside that circle).",
    ],
    formulas=[
        r"$$P(A\cap B) = P(A)\times P(B\,|\,\text{previous branch})$$",
    ],
    visual_explanation=(
        "A tree diagram branches outward at each stage — first event, then second event — with a "
        "probability labelled on every branch; following one path from left to right and "
        "multiplying its labels gives that one specific outcome's probability. A Venn diagram "
        "instead lays every outcome out at once inside overlapping circles: no multiplication "
        "needed, just identifying and adding up the right regions for whatever combination of "
        "events the question asks about."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "A bag contains 5 red and 3 blue balls. Two balls are drawn at random without "
            "replacement. Find the probability that both are red."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$P(\\text{1st red})=\\dfrac{5}{8}$",
                "explanation": "8 balls total at the start; 5 of them are red.",
            },
            {
                "step_number": 2,
                "work": "$P(\\text{2nd red}\\,|\\,\\text{1st red})=\\dfrac{4}{7}$",
                "explanation": "One red ball has been removed WITHOUT replacement, so only 4 red balls remain out of 7 total.",
            },
            {
                "step_number": 3,
                "work": "$P(\\text{RR})=\\dfrac{5}{8}\\times\\dfrac{4}{7}$",
                "explanation": "Multiply along the single branch path for 'red, then red'.",
            },
            {
                "step_number": 4,
                "work": "$P(\\text{RR})=\\dfrac{20}{56}=\\dfrac{5}{14}$",
                "explanation": "Simplify the fraction.",
            },
        ],
        "result": "$$P(\\text{both red})=\\dfrac{5}{14}$$",
    },
    why_the_method_works=(
        "Multiplying along a tree branch works because each stage's probability is conditional "
        "on everything that happened before it — the second branch's denominator (7, not 8) "
        "already accounts for the first ball being removed, which is precisely what conditional "
        "probability means. Adding across different branches works because those paths describe "
        "mutually exclusive ways of reaching the same overall outcome, so their probabilities "
        "combine by simple addition, just like any other mutually exclusive events."
    ),
    common_mistakes=[
        "Forgetting to update the denominator (and sometimes the numerator) on later branches "
        "for a 'without replacement' problem, and reusing the first branch's probabilities.",
        "Adding along a single path instead of multiplying, or multiplying across different "
        "paths instead of adding.",
        r"On a Venn diagram, double-counting the overlap region by adding $P(A)+P(B)$ directly "
        r"instead of using $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.",
        "Forgetting that probabilities from all branches leaving one point on a tree diagram "
        "must add to exactly 1 — a good way to catch an arithmetic slip.",
    ],
    exam_tips=[
        "Draw the full tree diagram even for a single-probability question — it's far easier to "
        "see which paths to add once every branch and label is visible.",
        "For Venn diagram questions, fill in the OVERLAP region first, then work outward to the "
        "remaining parts of each circle — filling any region before the overlap leads to double-"
        "counting.",
        "State explicitly whether events are independent or 'without replacement' as your first "
        "line of working — it determines whether later branch probabilities change at all.",
    ],
    calculator_guidance=(
        "No calculator shortcut replaces setting up the tree or Venn diagram correctly — once "
        "the right fractions are identified, a calculator is only useful for the final "
        "multiplication/addition arithmetic."
    ),
    memory_trick=(
        "\"Along a branch: times. Across branches: plus.\" — the entire tree-diagram method in "
        "six words."
    ),
    quick_practice={
        "prompt": (
            "Using the same bag (5 red, 3 blue, no replacement), find the probability that the "
            "two balls drawn are different colours."
        ),
        "answer": "$$P(\\text{different colours})=\\dfrac{15}{28}$$",
    },
    challenge_question={
        "prompt": (
            "In a class of 40 students, 22 study French, 18 study Spanish, and 8 study both. "
            "Find the probability that a randomly selected student studies NEITHER French nor "
            "Spanish."
        ),
        "answer": "$$P(\\text{neither})=\\dfrac{1}{5}$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed with exact fraction arithmetic: (5/8)*(4/7)=5/14 (worked "
        "example). Quick practice: (5/8)*(3/7)+(3/8)*(5/7)=15/28. Challenge: students studying "
        "at least one subject = 22+18-8=32 out of 40, so neither = 40-32=8, giving 8/40=1/5 "
        "(see tests/test_notes_content.py).",
    ],
)
