"""Fifty-fourth notes topic overall, and the fourth in the Statistics
bucket. Part of the batch finishing the gap-analysis list (see
standard_form.py's docstring for the general batch/free-tier-quota
reasoning). Every median/quartile below is independently recomputed
directly from the sorted data list in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

STEM_AND_LEAF_DIAGRAMS = NoteContent(
    topic_title="Stem-and-Leaf Diagrams",
    topic="Statistics",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="foundation",
    why_it_matters=(
        "Unlike a histogram or bar chart, a stem-and-leaf diagram keeps every individual data "
        "value fully visible while still showing the shape of the whole distribution at a "
        "glance — you never lose information the way a summary statistic alone would."
    ),
    key_ideas=[
        "A stem-and-leaf diagram splits each data value into a 'stem' (leading digit or digits) "
        "and a 'leaf' (the final digit), keeping every value individually readable.",
        "Always include a KEY explaining what one stem-leaf pair represents (e.g. '3 | 5 means "
        "35') — without it, the diagram is meaningless.",
        "Leaves are written in ascending order along each stem row, which makes reading off the "
        "median and quartiles directly from the diagram straightforward.",
        "A back-to-back stem-and-leaf diagram shares one stem column between two datasets, with "
        "leaves for one dataset reading outward to the left and the other to the right — this "
        "makes visually comparing two distributions easy.",
    ],
    formulas=[
        r"$$\text{stem} \,|\, \text{leaf} \implies \text{value} = \text{stem}\times10+\text{leaf}$$",
    ],
    visual_explanation=(
        "Picture the data value 23 split into a stem of 2 and a leaf of 3, written as '2 | 3'. "
        "Every value sharing the same tens digit sits on the same stem row, with its final digit "
        "added as a new leaf in ascending order along that row — the overall shape of the rows' "
        "lengths mirrors a histogram's shape, but every single original value is still there to "
        "read directly."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "The stem-and-leaf diagram below shows the ages of 11 people at a club "
            "(key: 1 | 2 means 12): stem 1: 2, 5, 5, 8; stem 2: 1, 3, 3, 5, 9; stem 3: 1, 4. "
            "Find the median and range."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$12,15,15,18,21,23,23,25,29,31,34$",
                "explanation": "Read every value off the diagram in order, combining each stem with its leaves.",
            },
            {
                "step_number": 2,
                "work": "$n=11 \\implies \\text{median is the 6th value}$",
                "explanation": "With 11 values (odd), the median sits exactly in the middle position.",
            },
            {
                "step_number": 3,
                "work": "$\\text{median}=23$",
                "explanation": "Count to the 6th value in the ordered list.",
            },
            {
                "step_number": 4,
                "work": "$\\text{range}=34-12=22$",
                "explanation": "Subtract the smallest value from the largest.",
            },
        ],
        "result": "$$\\text{median}=23, \\quad \\text{range}=22$$",
    },
    why_the_method_works=(
        "Because leaves are always written in ascending order along each stem, the entire "
        "diagram is already a fully sorted list of data in disguise — reading down the rows in "
        "order reproduces the sorted dataset exactly, which is precisely the ordering that "
        "median and quartile calculations require."
    ),
    common_mistakes=[
        "Forgetting to include a key, or including one that doesn't clearly state which digit "
        "is the stem and which is the leaf.",
        "Writing leaves out of order along a stem row, which then requires re-sorting before the "
        "median or quartiles can be read off correctly.",
        "Miscounting the position when finding the median — double-check whether $n$ is odd or "
        "even before deciding which position(s) to use.",
        "Losing track of which values belong to which side on a back-to-back diagram.",
    ],
    exam_tips=[
        "Count the total number of leaves before finding the median — it's an easy way to "
        "confirm you've read every value off the diagram correctly.",
        "For a back-to-back diagram, read the left-hand side from right to left (values increase "
        "moving away from the stem) — it's easy to misread this side's order at a glance.",
        "State a key explicitly in your own working even if not asked, especially if "
        "constructing a diagram from scratch — it's usually its own mark.",
    ],
    calculator_guidance=(
        "No calculator method replaces reading the diagram correctly — once every value is "
        "listed out in order, median/quartile calculations are the same simple counting used "
        "for any other ordered dataset."
    ),
    memory_trick=(
        "\"Stem holds the tens, leaf holds the ones\" (for two-digit data) — and always read "
        "leaves in order along each row."
    ),
    quick_practice={
        "prompt": (
            "Given the data 8, 11, 11, 14, 17, 19, 22, 22, 22, 26, 29 (already sorted from a "
            "stem-and-leaf diagram), find the mode and the interquartile range."
        ),
        "answer": "$$\\text{mode}=22, \\quad \\text{IQR}=11$$",
    },
    challenge_question={
        "prompt": (
            "A stem-and-leaf diagram (key: 1 | 2 means 12) has stem 1: 2, 4, 7, 9; stem 2: "
            "0, 0, 3, 5, 8; stem 3: 1, 2, 6 (12 values total). Find the median and the "
            "interquartile range."
        ),
        "answer": "$$\\text{median}=21.5, \\quad \\text{IQR}=11.5$$",
    },
    verified=True,
    verification_notes=[
        "Independently recomputed directly from the sorted data in tests/test_notes_content.py: "
        "11 values 12,15,15,18,21,23,23,25,29,31,34 give 6th value (median)=23, range=34-12=22. "
        "Quick practice: 22 appears 3 times (mode); Q1=11 (median of first 5), Q3=22 (median of "
        "last 5), IQR=11. Challenge: 12 values give median=avg(20,23)=21.5, Q1=18, Q3=29.5, "
        "IQR=11.5.",
    ],
)
