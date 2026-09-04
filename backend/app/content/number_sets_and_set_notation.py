"""Fiftieth notes topic overall, part of the batch finishing the
gap-analysis list (see standard_form.py's docstring for the general batch/
free-tier-quota reasoning). Deliberately distinct from
tree_and_venn_diagrams.py: this page covers number classification and set
notation as a topic in its own right (an explicit Edexcel spec line item),
not Venn diagrams applied to probability specifically. Every claimed set
below is independently re-derived in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.IB_AA_SL.value,
    Curriculum.IB_AA_HL.value,
    Curriculum.AMERICAN.value,
]

NUMBER_SETS_AND_SET_NOTATION = NoteContent(
    topic_title="Number Sets & Set Notation",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Every number belongs to a family — knowing which one tells you what operations are "
        "even possible (you can't take the square root of $-4$ within the reals), and set "
        "notation is the compact shorthand mathematicians actually use to describe collections "
        "of numbers precisely."
    ),
    key_ideas=[
        r"Number sets nest inside each other: natural numbers $\mathbb{N}\subset$ integers "
        r"$\mathbb{Z}\subset$ rational numbers $\mathbb{Q}\subset$ real numbers $\mathbb{R}$.",
        "A rational number can always be written as a fraction of two integers; an irrational "
        "number (like $\\sqrt2$ or $\\pi$) cannot, and its decimal expansion never terminates "
        "or repeats.",
        r"Set notation: $A\cup B$ ('or', everything in either set), $A\cap B$ ('and', only "
        r"what's in both), $A'$ (complement, 'not in $A$'), $\varnothing$ (the empty set).",
        r"$\xi$ (or $U$) denotes the UNIVERSAL set — everything under consideration; $A'$ is "
        r"everything in $\xi$ that ISN'T in $A$.",
    ],
    formulas=[
        r"$$\mathbb{N}\subset\mathbb{Z}\subset\mathbb{Q}\subset\mathbb{R}$$",
    ],
    visual_explanation=(
        "Picture four nested circles, smallest to largest: natural numbers inside integers "
        "inside rationals inside reals — every natural number is automatically also an integer, "
        "a rational, and a real number, but not the reverse. Irrational numbers sit in the "
        "reals but OUTSIDE the rationals entirely — a separate, non-overlapping region, since a "
        "number can't be both rational and irrational at once."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "$\\xi=\\{1,2,3,4,5,6,7,8,9,10\\}$, $A=\\{2,4,6,8,10\\}$, $B=\\{1,2,3,5,7\\}$. List "
            "the elements of $A\\cap B$, $A\\cup B$, and $A'$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$A\\cap B=\\{2\\}$",
                "explanation": "Find the elements that appear in BOTH $A$ and $B$ — only 2 is in both lists.",
            },
            {
                "step_number": 2,
                "work": "$A\\cup B=\\{1,2,3,4,5,6,7,8,10\\}$",
                "explanation": "Combine every element that's in EITHER set, listing each element once even if it's in both.",
            },
            {
                "step_number": 3,
                "work": "$A'=\\xi\\setminus A$",
                "explanation": "The complement of $A$ is everything in the universal set $\\xi$ that isn't in $A$.",
            },
            {
                "step_number": 4,
                "work": "$A'=\\{1,3,5,7,9\\}$",
                "explanation": "List every element of $\\xi$ not appearing in $A=\\{2,4,6,8,10\\}$.",
            },
        ],
        "result": (
            "$$A\\cap B=\\{2\\}, \\quad A\\cup B=\\{1,2,3,4,5,6,7,8,10\\}, \\quad "
            "A'=\\{1,3,5,7,9\\}$$"
        ),
    },
    why_the_method_works=(
        r"Set operations are defined directly by membership: an element belongs to $A\cap B$ "
        r"precisely when it satisfies BOTH conditions, to $A\cup B$ when it satisfies AT LEAST "
        r"ONE, and to $A'$ when it fails $A$'s condition while still belonging to $\xi$. Working "
        "through each element of the universal set and checking these conditions directly is "
        "always guaranteed to produce the correct answer, since it's exactly what the notation "
        "is defined to mean."
    ),
    common_mistakes=[
        r"Listing an element twice in $A\cup B$ if it appears in both original sets — a set "
        "never repeats an element.",
        r"Confusing $A\cap B$ (intersection, 'and') with $A\cup B$ (union, 'or') — a single "
        "symbol mix-up that changes the entire answer.",
        r"Forgetting that $A'$ depends on the universal set $\xi$ — the same set $A$ has a "
        "different complement depending on what $\\xi$ actually contains.",
        r"Claiming a number like $\sqrt4$ is irrational just because it involves a square root "
        "— $\\sqrt4=2$, which is rational; it's the VALUE that matters, not the appearance.",
    ],
    exam_tips=[
        "Draw a quick Venn diagram alongside any set notation question — visualising the "
        "regions makes union, intersection, and complement questions far less error-prone.",
        r"To decide if a number is rational, try to write it as a fraction $\dfrac{p}{q}$ of "
        "integers — if you succeed (including for terminating or recurring decimals), it's "
        "rational.",
        "List set elements in a consistent order (usually ascending) to make it easy to check "
        "nothing's been missed or duplicated.",
    ],
    calculator_guidance=(
        "No calculator method replaces classifying numbers or applying set operations directly "
        "— this topic is entirely about definitions and logical reasoning, not computation."
    ),
    memory_trick=(
        "\"Cup is 'or', cap is 'and'\" — the union symbol $\\cup$ looks like a cup catching "
        "everything from both sets; the intersection symbol $\\cap$ looks like a cap sitting "
        "only where they overlap."
    ),
    quick_practice={
        "prompt": (
            "State whether each number is rational or irrational: (a) $0.75$ (b) $\\sqrt{16}$ "
            "(c) $\\pi$ (d) $\\sqrt{7}$."
        ),
        "answer": (
            "$$0.75:\\text{ rational}, \\quad \\sqrt{16}=4:\\text{ rational}, \\quad "
            "\\pi:\\text{ irrational}, \\quad \\sqrt{7}:\\text{ irrational}$$"
        ),
    },
    challenge_question={
        "prompt": (
            "$\\xi=\\{x: 1\\le x\\le20, x\\in\\mathbb{Z}\\}$. $P$ is the set of prime numbers in "
            "$\\xi$, and $E$ is the set of even numbers in $\\xi$. Find $n(P\\cap E)$."
        ),
        "answer": "$$n(P\\cap E)=1$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-derived by listing elements directly: A intersect B = {2}, A union B "
        "= {1,2,3,4,5,6,7,8,10} (9 correctly excluded, present in neither set), A complement = "
        "{1,3,5,7,9}. Quick practice: 0.75=3/4 (rational), sqrt(16)=4 (rational), pi and sqrt(7) "
        "have non-terminating non-repeating decimals (irrational). Challenge: primes 1-20 are "
        "2,3,5,7,11,13,17,19; only 2 is also even, so n(P intersect E)=1 "
        "(see tests/test_notes_content.py).",
    ],
)
