"""Thirty-fifth notes topic overall, and the first in the Proof bucket
(previously empty, and deliberately left empty until now — see
algebraic_proof.py's docstring, which bucketed GCSE-style algebraic proof
under topic="Algebra" specifically so this more advanced IB/Further-Maths
proof technique could get its own page here instead of the two being
conflated). Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every claimed algebraic step below is independently
re-verified with SymPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.FURTHER_MATHS.value,
]

PROOF_BY_INDUCTION = NoteContent(
    topic_title="Proof by Induction",
    topic="Proof",
    curriculum="IB Mathematics AA HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="challenging",
    why_it_matters=(
        "Some statements need to be proved true for EVERY positive integer at once — an infinite "
        "list that can never be checked one value at a time. Induction proves infinitely many "
        "cases with a finite amount of work, by showing truth passes automatically from each case "
        "to the next."
    ),
    key_ideas=[
        "Proof by induction has three parts: the BASE CASE (show the statement holds for the "
        "smallest value, usually $n=1$), the INDUCTIVE STEP (assume it holds for $n=k$, then "
        "show it must therefore hold for $n=k+1$), and the CONCLUSION.",
        r"The inductive step does NOT assume the statement is true in general — it assumes "
        r"truth for one specific (but unknown) value $k$, and proves the NEXT value $k+1$ "
        "follows from that assumption.",
        "Think of an infinite row of dominoes: the base case knocks over the first domino, and "
        "the inductive step guarantees every domino that falls knocks over the next one — "
        "together, that's enough to know all of them fall.",
        "Always end with a conclusion sentence explicitly invoking the principle of mathematical "
        "induction — the proof isn't complete without it.",
    ],
    formulas=[
        r"$$\text{Base case (}n=1\text{)} \;\to\; \text{Assume true for }n=k \;\to\; "
        r"\text{Show true for }n=k+1 \;\to\; \text{Conclude true for all }n$$",
    ],
    visual_explanation=(
        "Picture an infinite line of dominoes, each one taller than the last, standing for "
        "$n=1,2,3,\\ldots$. The base case is physically pushing over domino 1. The inductive step "
        "is the promise that EVERY domino, if it falls, is close enough to knock over the next "
        "one — you never have to check each domino individually, because that one promise, "
        "combined with the base case, guarantees the entire infinite line topples."
    ),
    graph=None,
    worked_example={
        "prompt": (
            "Prove by induction that $1+2+3+\\cdots+n=\\dfrac{n(n+1)}{2}$ for all positive "
            "integers $n$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": "$n=1: \\text{LHS}=1, \\quad \\text{RHS}=\\dfrac{1(2)}{2}=1$",
                "explanation": "Base case: check the statement holds for $n=1$. Both sides equal 1, so it's true.",
            },
            {
                "step_number": 2,
                "work": "$\\text{Assume } 1+2+\\cdots+k=\\dfrac{k(k+1)}{2}$",
                "explanation": "Inductive hypothesis: assume the formula holds for some particular value $n=k$.",
            },
            {
                "step_number": 3,
                "work": "$1+\\cdots+k+(k+1)=\\dfrac{k(k+1)}{2}+(k+1)=\\dfrac{(k+1)(k+2)}{2}$",
                "explanation": "Add $(k+1)$ to both sides of the assumption, then factorise the right-hand side.",
            },
            {
                "step_number": 4,
                "work": "$\\dfrac{(k+1)(k+2)}{2}=\\dfrac{(k+1)\\big((k+1)+1\\big)}{2}$",
                "explanation": "This is exactly the original formula with $n$ replaced by $k+1$ — so the statement holds for $n=k+1$ too.",
            },
        ],
        "result": (
            "$$\\text{True for } n=1\\text{, and true for } n=k \\implies \\text{true for } n=k+1 "
            "\\implies \\text{true for all } n\\ge1 \\text{ by induction.}$$"
        ),
    },
    why_the_method_works=(
        "Induction works because of how the positive integers are built: starting from 1, every "
        "other positive integer is reached by repeatedly adding 1. The base case establishes the "
        "very first rung of that ladder, and the inductive step establishes that reaching any "
        "rung guarantees reaching the next one — combined, those two facts guarantee every rung, "
        "however far up, is eventually reached, which is exactly the principle of mathematical "
        "induction."
    ),
    common_mistakes=[
        "Skipping the base case entirely, or checking it for the wrong starting value.",
        r"Trying to prove the inductive step by assuming the statement is true 'in general' "
        r"rather than for one specific value $n=k$ — this is circular and proves nothing.",
        "Forgetting to actually USE the inductive hypothesis somewhere in the $n=k+1$ working — "
        "if it's never substituted in, the proof hasn't shown truth actually passes from $k$ to "
        "$k+1$.",
        "Omitting the final conclusion sentence — the algebra alone isn't a complete proof "
        "without explicitly stating the induction principle has been satisfied.",
    ],
    exam_tips=[
        "Write 'Assume true for $n=k$' as its own explicit line — examiners look for this "
        "hypothesis being clearly stated, not just implied.",
        r"When proving the $n=k+1$ case, always start from what you're trying to reach or "
        "substitute the assumption in as early as possible — don't just manipulate the target "
        "expression in isolation.",
        "End every induction proof with a conclusion referencing all three parts: true for the "
        "base case, true for $k+1$ whenever true for $k$, hence true for all $n$ by induction.",
    ],
    calculator_guidance=(
        "No calculator method replaces the logical structure of an induction proof — but "
        "numerically checking the formula for a few small values of $n$ by hand or calculator "
        "before starting is a good sanity check that the statement is even true."
    ),
    memory_trick=(
        "\"Base, believe, build, because\" — Base case, BELIEVE it's true for $k$ (the "
        "hypothesis), BUILD the $k+1$ case from it, then state BECAUSE of induction it's true "
        "for all $n$."
    ),
    quick_practice={
        "prompt": "Prove by induction that $7^n-1$ is divisible by 6, for all positive integers $n$.",
        "answer": (
            "$$n=1: 7^1-1=6\\ \\checkmark \\quad\\quad \\text{Assume } 7^k-1=6m \\implies "
            "7^{k+1}-1=7(6m+1)-1=6(7m+1)\\ \\checkmark$$"
        ),
    },
    challenge_question={
        "prompt": (
            "Prove by induction that $\\displaystyle\\sum_{r=1}^{n}r^2=\\dfrac{n(n+1)(2n+1)}{6}$ "
            "for all positive integers $n$."
        ),
        "answer": (
            "$$n=1: 1=\\dfrac{1\\cdot2\\cdot3}{6}\\ \\checkmark \\quad\\quad "
            "\\dfrac{k(k+1)(2k+1)}{6}+(k+1)^2=\\dfrac{(k+1)(k+2)(2k+3)}{6}\\ \\checkmark$$"
        ),
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: k(k+1)/2+(k+1) simplifies to exactly "
        "(k+1)(k+2)/2 (worked example). Quick practice: 7*(6m+1)-1 factors to exactly 6*(7m+1), "
        "confirming divisibility by 6. Challenge: k(k+1)(2k+1)/6+(k+1)**2 simplifies to exactly "
        "(k+1)(k+2)(2k+3)/6 (see tests/test_notes_content.py).",
    ],
)
