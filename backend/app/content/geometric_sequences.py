"""Eleventh approved notes topic, part of the Sequences and Series batch.
Generated via app/services/notes_service.py — the maths itself was fully
correct on the first pass (independently re-checked with the new
verify_geometric_sequence tool built for arithmetic_sequences.py's fix),
only the worked example's "result" field crammed two facts onto one line
with \\quad, split onto separate lines here to match house style. American
curriculum (Algebra 2 covers geometric sequences explicitly) was added by
hand to applicable_curricula, matching arithmetic_sequences.py's list.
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

GEOMETRIC_SEQUENCES = NoteContent(
    topic_title="Geometric Sequences and Series",
    topic="Sequences and Series",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="challenging",
    why_it_matters=(
        "Geometric sequences model exponential growth and decay — compound interest, "
        "depreciation, radioactive decay, viral spread — anywhere a quantity is repeatedly "
        "multiplied by the same factor rather than having something constant added to it."
    ),
    key_ideas=[
        "A geometric sequence has a constant common ratio $r$ between consecutive terms.",
        "The sum formula's exact form doesn't depend on whether $r>1$ or $r<1$ — the same "
        "$S_n=\\dfrac{u_1(1-r^n)}{1-r}$ works either way (just watch the sign of the fraction).",
        "An infinite geometric series only has a finite sum when $|r|<1$ — otherwise the terms "
        "don't shrink and the sum grows without bound.",
    ],
    formulas=[
        r"$$u_n = u_1 r^{n-1}$$",
        r"$$S_n = \dfrac{u_1(1-r^n)}{1-r}$$",
        r"$$S_\infty = \dfrac{u_1}{1-r} \quad (|r|<1 \text{ only})$$",
    ],
    visual_explanation=(
        "Plot term index $n$ against term value $u_n$. For $r>1$, the points curve sharply "
        "upward — exponential growth. For $0<r<1$, the points decay smoothly toward the "
        "horizontal axis without ever quite reaching it. For negative $r$, the points alternate "
        "above and below zero, spiralling in or out depending on $|r|$."
    ),
    graph=None,
    worked_example={
        "prompt": "For the sequence $3,6,12,\\ldots$, find $u_8$ and $S_8$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$u_1=3,\\ r=\\dfrac{6}{3}=2$",
                "explanation": "Read off the first term, and find $r$ by dividing consecutive terms.",
            },
            {
                "step_number": 2,
                "work": "$u_8 = 3\\times 2^{7} = 3\\times128 = 384$",
                "explanation": "Substitute into $u_n=u_1r^{n-1}$ with $n=8$.",
            },
            {
                "step_number": 3,
                "work": "$S_8 = \\dfrac{3(1-2^8)}{1-2} = \\dfrac{3(1-256)}{-1}$",
                "explanation": "Substitute $u_1=3$, $r=2$, $n=8$ into the sum formula.",
            },
            {
                "step_number": 4,
                "work": "$S_8 = 765$",
                "explanation": "Evaluate.",
            },
        ],
        "result": "$$u_8=384$$\n$$S_8=765$$",
    },
    why_the_method_works=(
        "Multiplying by the same ratio at every step builds up powers of $r$ — after $(n-1)$ "
        "multiplications from the first term, you've accumulated $r^{n-1}$, which is exactly why "
        "the $n$-th term formula uses that exponent. The sum formula comes from a telescoping "
        "trick: $S_n-rS_n$ cancels every term except the first and the one just past the last."
    ),
    common_mistakes=[
        "Using $r^n$ instead of $r^{n-1}$ in the $n$-th term formula — the first term itself "
        "isn't multiplied by $r$ at all.",
        "Applying the sum-to-infinity formula when $|r|\\ge1$ — the series diverges, so the "
        "formula's result is meaningless there, not just \"large\".",
        "Sign errors in the sum formula's denominator when $r<1$ — both the numerator and "
        "denominator are negative, and they cancel; dropping one negative sign flips the answer.",
    ],
    exam_tips=[
        "Given two non-consecutive terms (e.g. $u_3$ and $u_6$), divide one equation by the "
        "other to eliminate $u_1$ and solve for $r$ directly.",
        "Always check $|r|<1$ before attempting a sum to infinity — stating this check explicitly "
        "is often its own mark.",
        "For a decreasing geometric sequence ($0<r<1$), $S_n$ approaches $S_\\infty$ as $n$ "
        "grows — a good sanity check on your arithmetic.",
    ],
    calculator_guidance=(
        "On a GDC: use the sequence/summation tools (e.g. sum(seq(...))) to verify a large sum "
        "quickly, especially useful for checking $S_n$ against your formula-based answer."
    ),
    memory_trick=(
        "“Multiply, don't add” — geometric sequences repeat multiplication by $r$, so the power "
        "in $u_n=u_1r^{n-1}$ is always one less than the term number, the same way arithmetic's "
        "$(n-1)d$ counts steps taken, not terms passed."
    ),
    quick_practice={
        "prompt": "Find the 6th term of a geometric sequence with first term $5$ and common "
        "ratio $3$.",
        "answer": "$$u_6=1215$$",
    },
    challenge_question={
        "prompt": "The 2nd term of a geometric sequence is $12$ and the 5th term is $96$. Find "
        "$u_1$ and $r$, and explain why the sum to infinity can't be calculated.",
        "answer": "$$u_1=6,\\ r=2$$\n$$S_\\infty \\text{ doesn't exist since } |r|=2\\ge 1$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked: u_8=3*2^7=384 and S_8=3*(1-256)/(-1)=765 (worked example, "
        "matches). u_6=5*3^5=1215 (quick practice, matches). Challenge: dividing u_5/u_2=96/12=8 "
        "gives r^3=8 so r=2, then u_1=12/2=6 (matches); |r|=2>=1 so no sum to infinity exists, "
        "as claimed (see tests/test_notes_content.py).",
    ],
)
