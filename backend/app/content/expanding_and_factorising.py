"""Second approved notes topic (after Completing the Square), part of the
Algebra batch. Generated via app/services/notes_service.py (generate ->
deterministic SymPy check -> AI check -> revise), then hand-reviewed here:
two issues were fixed before freezing that the automated pipeline doesn't
yet catch — a self-contradictory common-mistakes bullet ("+20 instead of
+20") and prompts wrapped in display ($$) math that read awkwardly
mid-sentence, changed to inline ($) math. The worked example, formulas, and
practice answers were independently re-checked with SymPy (see
tests/test_notes_content.py) rather than trusted from the generation pass.

Revised after user feedback, in two rounds:
1. The original "Picture it" section described a rectangle/area-model
   diagram in prose while the schema's `graph` field actually rendered an
   unrelated parabola curve (vertex/roots) underneath it — two different
   pictures bundled under one heading. QuadraticGraphSpec only knows how
   to plot a curve, not a grid, so the mismatched graph was dropped
   (graph=None) and the explanation rewritten around the grid/box method
   GCSE students already know for multiplying two-digit numbers.
2. The user then asked for the grid to actually be DRAWN, not just
   described. Rather than have the LLM hand-draw an SVG (unreliable and
   unverifiable), a new schema field `area_model_grid` was added
   (app/schemas/notes.py), rendered exactly by the AreaModelGrid frontend
   component and independently re-checked cell-by-cell with SymPy
   (verify_area_model_grid in app/tools/notes_verification.py) — the same
   "compute and verify, don't just describe" principle QuadraticGraphSpec
   already uses for curves.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

# GCSE/IGCSE and Edexcel IAL (Pure 1, Chapter 1 "Algebraic Expressions") both
# teach this as explicit syllabus content; American Algebra 1 does too. IB
# AA/AI and domestic A-Level assume it as GCSE-level prior knowledge rather
# than listing it as new DP/A-Level syllabus content (same reasoning as
# completing_the_square.py's own curriculum list).
_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

EXPANDING_AND_FACTORISING = NoteContent(
    topic_title="Expanding & Factorising",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Expanding and factorising are the grammar of algebra — you need them to solve "
        "equations, sketch curves, simplify fractions, and unlock every quadratics and "
        "calculus topic that follows. Get shaky here and everything downstream gets harder."
    ),
    key_ideas=[
        "Expanding means multiplying out brackets using the distributive law — single "
        "brackets by direct distribution, double brackets by FOIL (First, Outer, Inner, Last).",
        "Factorising is the exact reverse of expanding: writing an expression as a product "
        "of brackets instead of a sum of terms.",
        "The difference of two squares, $a^2-b^2=(a-b)(a+b)$, is a shortcut worth spotting "
        "instantly — no middle term means no splitting required.",
        "When factorising $ax^2+bx+c$ with $a\\neq 1$, find two numbers that multiply to "
        "$ac$ and add to $b$, then split the middle term and factorise by grouping.",
    ],
    formulas=[
        r"$$(x+p)(x+q) = x^2+(p+q)x+pq$$",
        r"$$(a+b)^2 = a^2+2ab+b^2$$",
        r"$$(a-b)^2 = a^2-2ab+b^2$$",
        r"$$a^2-b^2 = (a-b)(a+b)$$",
    ],
    visual_explanation=(
        "You already know the grid (box) method for multiplying two-digit numbers: to find "
        "$23\\times12$, split $23$ into $20+3$ and $12$ into $10+2$, draw a small 2-by-2 grid, "
        "and fill in the four products — $20\\times10=200$, $20\\times2=40$, $3\\times10=30$, "
        "$3\\times2=6$ — then add every cell: $200+40+30+6=276$.\n\n"
        "Expanding $(x+3)(x+2)$ is the exact same grid, just with $x$ playing the role of the "
        "\"tens\" part — see it drawn out below. Factorising just runs the same grid backwards: "
        "given the four terms, work out which two bracket \"headings\" would have produced them."
    ),
    graph=None,
    area_model_grid={
        "top_terms": ["x", "3"],
        "side_terms": ["x", "2"],
        "cells": [["x^2", "3x"], ["2x", "6"]],
        "result": "x^2+5x+6",
    },
    worked_example={
        "prompt": "Factorise completely $2x^2+7x+3$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$a=2,\\ b=7,\\ c=3$",
                "explanation": "Identify the coefficients in standard form $ax^2+bx+c$.",
            },
            {
                "step_number": 2,
                "work": "$a\\times c = 2\\times 3 = 6$",
                "explanation": (
                    "Find two numbers that multiply to $ac=6$ and add to $b=7$: the factor "
                    "pairs of $6$ are $1\\times 6$ and $2\\times 3$, and $1+6=7$ is the pair "
                    "that works."
                ),
            },
            {
                "step_number": 3,
                "work": "$2x^2+6x+x+3$",
                "explanation": "Split the middle term $7x$ into $6x+x$ using the pair just found.",
            },
            {
                "step_number": 4,
                "work": "$2x(x+3)+1(x+3)$",
                "explanation": (
                    "Factorise by grouping: take $2x$ out of the first pair of terms and $1$ "
                    "out of the second pair."
                ),
            },
            {
                "step_number": 5,
                "work": "$(2x+1)(x+3)$",
                "explanation": "Both groups share the bracket $(x+3)$ — factor it out to finish.",
            },
        ],
        "result": "$$(2x+1)(x+3)$$",
    },
    why_the_method_works=(
        "Splitting the middle term turns a three-term quadratic into a four-term expression "
        "with a common bracket hiding inside it, so factorising by grouping applies. Because "
        "multiplication distributes over addition, expanding $(2x+1)(x+3)$ is guaranteed to "
        "land back on $2x^2+7x+3$ — the process is fully reversible."
    ),
    common_mistakes=[
        "Sign errors when both brackets are negative: expanding $(x-4)(x-5)$, students often "
        "get the middle term wrong (writing $-20x$ or $+x$ instead of $-9x$) even though the "
        "constant term $(-4)\\times(-5)=+20$ is usually fine.",
        "Forgetting a common numerical factor before attempting harder factorising — e.g. "
        "trying to split the middle term of $4x^2+20x+24$ directly instead of taking out $4$ "
        "first to get $4(x^2+5x+6)$.",
        "Writing a factorised answer without checking the $x^2$ coefficient: $2x^2+7x+3$ "
        "factorises to $(2x+1)(x+3)$, NOT $(x+1)(x+3)$, which would only expand back to "
        "$x^2+4x+3$.",
    ],
    exam_tips=[
        "Always expand your factorised answer back out in the margin to confirm it matches "
        "the original expression — this catches almost every sign or grouping error.",
        "If a question says 'factorise completely', check for a common factor across ALL "
        "terms first, before trying the difference of two squares or middle-term splitting.",
        "Spot the difference of two squares by the giveaway signs: no middle term, and a minus "
        "between two things that are each a perfect square (e.g. $x^2-49$, not $x^2+49$).",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: use the Equation app's Polynomial solver (degree 2) to find the "
        "roots of $2x^2+7x+3$ — you'll get $x=-0.5$ and $x=-3$, which reconstruct the factors "
        "as $(2x+1)(x+3)$. Useful for checking your work, but exams still expect the algebraic "
        "method shown."
    ),
    memory_trick=(
        "“Times to $ac$, add to $b$” for splitting the middle term — and for expanding, "
        "FOIL: First, Outer, Inner, Last, like shaking hands with everyone in the other bracket."
    ),
    quick_practice={
        "prompt": "Expand and simplify $(3x-2)(x+5)$.",
        "answer": "$$3x^2+13x-10$$",
    },
    challenge_question={
        "prompt": "Factorise completely $6x^2-11x-10$.",
        "answer": "$$(3x+2)(2x-5)$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: (2*x+1)*(x+3) expands to 2*x**2+7*x+3 (exact "
        "match). Quick-practice and challenge answers checked the same way: "
        "(3*x-2)*(x+5) = 3*x**2+13*x-10 and (3*x+2)*(2*x-5) = 6*x**2-11*x-10 "
        "(see tests/test_notes_content.py).",
    ],
)
