"""Sixteenth notes topic, part of the batch completing the core "Number and
Algebra" GCSE/IGCSE syllabus area (see standard_form.py's docstring for the
batch context). Every numeric answer independently re-derived with plain
arithmetic in tests/test_notes_content.py rather than trusted from the
worked-example prose.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# GCSE/IGCSE and American curricula teach this as explicit content; IB AI
# SL/HL leans heavily on modelling relationships between real-world
# quantities, so proportion is genuinely part of its own syllabus content
# too (unlike IB AA/A-Level/Edexcel IAL, which assume it as GCSE-level
# prior knowledge rather than re-teaching it).
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
    Curriculum.IB_AI_SL.value,
    Curriculum.IB_AI_HL.value,
]

DIRECT_AND_INVERSE_PROPORTION = NoteContent(
    topic_title="Direct & Inverse Proportion",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Proportion questions model how one real-world quantity changes as another does — cost "
        "scaling with quantity, speed scaling with journey time, force scaling with distance. The "
        "method is always the same regardless of the context: find the constant, then substitute."
    ),
    key_ideas=[
        r"$y$ is directly proportional to $x$ ($y\propto x$) means $y=kx$ for a constant $k$ — "
        "double $x$, and $y$ doubles too.",
        r"$y$ is inversely proportional to $x$ ($y\propto\frac1x$) means $y=\dfrac{k}{x}$ — "
        "double $x$, and $y$ halves.",
        "Find $k$ FIRST using the one pair of values you're given, then use that same $k$ to "
        "answer the rest of the question.",
        r"More generally, $y\propto x^n$ means $y=kx^n$, and $y\propto\frac{1}{x^n}$ means "
        r"$y=\dfrac{k}{x^n}$ — exactly the same method, just with a different power.",
    ],
    formulas=[
        r"$$y=kx \quad (\text{direct})$$",
        r"$$y=\dfrac{k}{x} \quad (\text{inverse})$$",
    ],
    visual_explanation=(
        "Direct proportion graphs as a straight line through the origin — double the $x$-value and "
        "you slide to exactly double the $y$-value along that line. Inverse proportion graphs as a "
        "curve that swoops down and never touches either axis: as $x$ grows huge, $y$ shrinks "
        "toward (but never reaches) zero, and as $x$ shrinks toward zero, $y$ grows without limit."
    ),
    graph=None,
    worked_example={
        "prompt": "$y$ is directly proportional to $x^2$. When $x=3$, $y=45$. Find $y$ when $x=5$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$y=kx^2$",
                "explanation": "Write the general relationship implied by \"directly proportional to $x^2$\".",
            },
            {
                "step_number": 2,
                "work": "$45=k(3)^2=9k \\implies k=5$",
                "explanation": "Substitute the given pair $x=3,\\,y=45$ and solve for $k$.",
            },
            {
                "step_number": 3,
                "work": "$y=5x^2$",
                "explanation": "Write the specific formula now that $k$ is known.",
            },
            {
                "step_number": 4,
                "work": "$y=5(5)^2=125$",
                "explanation": "Substitute $x=5$ into the specific formula.",
            },
        ],
        "result": "$$y=125$$",
    },
    why_the_method_works=(
        r"$y=kx^n$ (or $y=k/x^n$) is a whole family of curves, one for each value of $k$. Any "
        "single known pair $(x,y)$ turns the formula into ONE linear equation in the single "
        "unknown $k$, which pins it down exactly — after that, the formula is completely "
        "determined and can be evaluated at any other $x$-value with no ambiguity left."
    ),
    common_mistakes=[
        r"Writing $y=kx$ when the question says 'proportional to $x^2$' (or another power) — "
        "the power in the formula must match the wording exactly.",
        r"Mixing up direct and inverse: 'inversely proportional to' means dividing by the "
        "variable, not multiplying.",
        "Skipping the step of finding $k$ and instead trying to scale directly between the two "
        "given values — this only ever works for simple direct proportion, never for inverse or "
        "power relationships.",
        "Using the value being solved for, instead of the given pair, to calculate $k$.",
    ],
    exam_tips=[
        "Always write the general relationship with $k$ first, even if the question doesn't "
        "explicitly ask for it — it's usually its own method mark.",
        "For inverse proportion, sanity-check the direction of your answer: if $x$ got bigger, $y$ "
        "should have gotten smaller, and vice versa.",
        r"Translate wording like 'proportional to the square/cube/square root of...' into the "
        "correct power of $x$ before writing anything else down.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: once $k$ is found, just substitute directly — there's no dedicated "
        "proportion tool, so the algebra above is the fastest route either way."
    ),
    memory_trick=(
        "\"Find $k$ first, always\" — every direct or inverse proportion question, however it's "
        "dressed up in words, reduces to exactly two steps: find $k$, then substitute."
    ),
    quick_practice={
        "prompt": "$y$ is inversely proportional to $x$. When $x=4$, $y=15$. Find $y$ when $x=10$.",
        "answer": "$$y=6$$",
    },
    challenge_question={
        "prompt": "$p$ is inversely proportional to $q^2$. When $q=2$, $p=9$. Find $q$ when $p=1$ (assume $q>0$).",
        "answer": "$$q=6$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with plain arithmetic: k=45/9=5, y=5*5**2=125 (worked example). "
        "Quick practice: k=4*15=60, y=60/10=6. Challenge: k=9*2**2=36, q**2=36/1=36, q=6 "
        "(see tests/test_notes_content.py).",
    ],
)
