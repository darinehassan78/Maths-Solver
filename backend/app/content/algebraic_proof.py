"""Seventeenth notes topic, part of the batch completing the core "Number
and Algebra" GCSE/IGCSE syllabus area (see standard_form.py's docstring for
the batch context). Bucketed under topic="Algebra" (matching how GCSE specs
place "algebraic proof" within their Algebra strand) rather than the
taxonomy's separate "Proof" bucket, which is left free for a future,
more advanced page (proof by induction/contradiction/contrapositive,
IB AA HL-style) rather than conflating the two. Every claimed identity
below is independently re-checked by SymPy for symbolic equivalence
(verify_algebraic_equivalence), not just asserted in prose.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.GCSE_IGCSE.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AMERICAN.value,
]

ALGEBRAIC_PROOF = NoteContent(
    topic_title="Algebraic Proof",
    topic="Algebra",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Checking a claim on a few numbers can only ever suggest it's true — algebraic proof is "
        "what actually confirms it for EVERY possible number at once. It's a distinct GCSE Higher "
        "skill, and the exact same reasoning pattern (define, manipulate, conclude) reappears "
        "throughout A-Level and IB proof questions."
    ),
    key_ideas=[
        "An algebraic proof shows a general statement is true for EVERY value it claims to cover — "
        "checking a handful of numeric examples is never a valid proof by itself.",
        r"Represent 'any integer' as $n$, 'any even number' as $2n$, 'any odd number' as "
        r"$2n+1$, and 'consecutive integers' as $n,\,n+1,\,n+2,\ldots$ — the standard toolkit.",
        r"To prove an expression is always even, show it can be written as $2\times(\text{some "
        r"integer expression})$; for odd, show $2\times(\ldots)+1$.",
        "Finish every proof with a sentence stating clearly what's been shown and why it matches "
        "the definition being used.",
    ],
    formulas=[
        r"$$\text{even: } 2n \qquad \text{odd: } 2n+1 \qquad \text{consecutive integers: } n,\,n+1,\,n+2$$",
    ],
    visual_explanation=(
        "Picture $n$ as a placeholder standing for every integer simultaneously, not one specific "
        "number. Any line of algebra that holds true for the SYMBOL $n$ is automatically true for "
        "every integer it could be substituted with — that's the entire logical engine behind an "
        "algebraic proof, and exactly the gap that checking finitely many numbers can never close."
    ),
    graph=None,
    worked_example={
        "prompt": "Prove algebraically that the sum of any two consecutive odd numbers is always a multiple of 4.",
        "steps": [
            {
                "step_number": 1,
                "work": "$2n+1$ and $2n+3$",
                "explanation": "Let the first odd number be $2n+1$ for any integer $n$; the next consecutive odd number is 2 more, $2n+3$.",
            },
            {
                "step_number": 2,
                "work": "$(2n+1)+(2n+3) = 4n+4$",
                "explanation": "Add the two expressions together and simplify.",
            },
            {
                "step_number": 3,
                "work": "$4n+4 = 4(n+1)$",
                "explanation": "Factorise out the 4.",
            },
            {
                "step_number": 4,
                "work": "$4(n+1)$ is a multiple of 4 for every integer $n$",
                "explanation": "Since $n+1$ is an integer whenever $n$ is, $4(n+1)$ is always exactly $4\\times$ an integer.",
            },
        ],
        "result": "$$(2n+1)+(2n+3)=4(n+1) \\implies \\text{always a multiple of 4}$$",
    },
    why_the_method_works=(
        "Because $n$ stands for ANY integer simultaneously rather than one specific number, any "
        "algebraic manipulation that holds for the symbol $n$ holds at once for every integer it "
        "could represent. That is exactly the logical gap that testing finitely many numeric "
        "examples can never close — there are infinitely many integers, and no amount of checking "
        "reaches all of them."
    ),
    common_mistakes=[
        "\"Proving\" a statement using only 2-3 numeric examples instead of a general algebraic "
        "argument.",
        "Using the SAME letter for what should be two different unknowns (e.g. writing both "
        "consecutive integers as $n$).",
        "Stopping after simplifying, without explicitly connecting the result back to the "
        "definition being proved (e.g. not stating \"which is even\" after reaching $2(\\ldots)$).",
        r"Using $2n$ for 'an odd number' (that's always even), or $n+1$ for 'the next EVEN "
        r"number' (only true if $n$ happens to be odd).",
    ],
    exam_tips=[
        "End every algebraic proof with a sentence in words restating exactly what's been shown "
        "and why it satisfies the definition (even/odd/multiple of.../etc.) — the algebra alone "
        "isn't the full answer.",
        "If a question gives you a specific structure (\"two consecutive integers\", \"an odd and "
        "an even number\"), define your letters for exactly that structure before writing anything "
        "else.",
        r"Factorising fully at the end is usually the whole point — a 'multiple of $k$' proof "
        r"isn't finished until the expression is visibly $k\times(\text{something})$.",
    ],
    calculator_guidance=(
        "A calculator can't prove anything here — but substituting a few integer values of $n$ "
        "into your final expression is a good sanity check that you haven't made an arithmetic "
        "slip before writing up a formal proof."
    ),
    memory_trick=(
        "\"Say it, show it, state it\" — set up general expressions for exactly what the question "
        "describes, simplify until the form visibly matches the definition, then state in words "
        "that this proves what was asked."
    ),
    quick_practice={
        "prompt": "Prove algebraically that the sum of three consecutive integers is always a multiple of 3.",
        "answer": "$$n+(n+1)+(n+2)=3(n+1) \\implies \\text{always a multiple of 3}$$",
    },
    challenge_question={
        "prompt": "Prove algebraically that $(n+1)^2-(n-1)^2$ is always a multiple of 4, for any integer $n$.",
        "answer": "$$(n+1)^2-(n-1)^2=4n \\implies \\text{always a multiple of 4}$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy (verify_algebraic_equivalence): (2n+1)+(2n+3) "
        "simplifies to exactly 4(n+1); n+(n+1)+(n+2) simplifies to exactly 3(n+1); "
        "(n+1)**2-(n-1)**2 simplifies to exactly 4n (see tests/test_notes_content.py).",
    ],
)
