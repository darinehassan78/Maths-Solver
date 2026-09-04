"""Tenth approved notes topic — first entry in the Sequences and Series
bucket. Generated via app/services/notes_service.py, then hand-reviewed:
the challenge question's answer (S_40=4120) was mathematically wrong —
independently solving the system a+2d=13, a+7d=33 gives a=5, d=4, and
S_40=20*(10+156)=3320, not 4120 (see tests/test_notes_content.py). This
topic also drove new deterministic infrastructure: verify_arithmetic_sequence
(app/tools/notes_verification.py) independently recomputes u_n and S_n for
any arithmetic-sequence worked example, closing a real gap — the AI
verifier missed this error entirely on the first pass.

The generated "result" field also crammed three separate facts onto one
line with \\quad ("u_n=6n-1, \\quad u_50=299, \\quad S_50=7600"), which the
prompt explicitly warns against (clips on narrow screens) — split onto
separate lines here.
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

ARITHMETIC_SEQUENCES = NoteContent(
    topic_title="Arithmetic Sequences and Series",
    topic="Sequences and Series",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Arithmetic sequences model anything changing at a constant rate — simple interest, "
        "phone-plan costs, stacking chairs in rows — and the sum formula turns adding up "
        "hundreds of terms by hand into one substitution."
    ),
    key_ideas=[
        "An arithmetic sequence has a constant common difference $d$ between consecutive terms.",
        "The $n$-th term formula $u_n=a+(n-1)d$ jumps straight to any term without listing every "
        "term before it.",
        "An arithmetic series is the sum of the terms of an arithmetic sequence.",
        "The sum formula lets you total the first $n$ terms directly, even for very large $n$.",
    ],
    formulas=[
        r"$$u_n = a+(n-1)d$$",
        r"$$S_n = \dfrac{n}{2}\big[2a+(n-1)d\big]$$",
        r"$$S_n = \dfrac{n}{2}(a+l)$$",
    ],
    visual_explanation=(
        "Plot term number $n$ on the horizontal axis and term value $u_n$ on the vertical axis "
        "— the points fall on a perfectly straight line with gradient equal to the common "
        "difference $d$, since $u_n=dn+(a-d)$ is linear in $n$. A larger $|d|$ means a steeper "
        "line; a negative $d$ means the line slopes downward."
    ),
    graph=None,
    worked_example={
        "prompt": "For the sequence $5,11,17,23,\\ldots$, find $u_n$, the 50th term, and the sum "
        "of the first 50 terms.",
        "steps": [
            {
                "step_number": 1,
                "work": "$a=5,\\ d=11-5=6$",
                "explanation": "Read off the first term, and find $d$ by subtracting consecutive terms.",
            },
            {
                "step_number": 2,
                "work": "$u_n = 5+(n-1)(6) = 6n-1$",
                "explanation": "Substitute into $u_n=a+(n-1)d$ and simplify.",
            },
            {
                "step_number": 3,
                "work": "$u_{50} = 6(50)-1 = 299$",
                "explanation": "Substitute $n=50$ into the simplified formula.",
            },
            {
                "step_number": 4,
                "work": "$S_{50} = \\dfrac{50}{2}\\big[2(5)+(50-1)(6)\\big] = 25(304)$",
                "explanation": "Substitute $a=5$, $d=6$, $n=50$ into the sum formula.",
            },
            {
                "step_number": 5,
                "work": "$S_{50} = 7600$",
                "explanation": "Evaluate.",
            },
        ],
        "result": "$$u_n=6n-1$$\n$$u_{50}=299$$\n$$S_{50}=7600$$",
    },
    why_the_method_works=(
        "Adding a constant difference at each step builds a linear function of $n$, which is "
        "exactly why $u_n$ always has the form $dn+c$. The sum formula works by pairing terms "
        "from opposite ends — first with last, second with second-to-last — and every pair adds "
        "to the same total, the same trick Gauss famously used as a child."
    ),
    common_mistakes=[
        "Using $n$ instead of $(n-1)$ in the $n$-th term formula, which shifts every term one "
        "position out.",
        "Confusing the common difference $d$ with the second term $u_2$ — $d$ is $u_2-u_1$, not "
        "$u_2$ itself.",
        "Forgetting the $2$ in front of $a$ inside the sum formula's bracket: it's $2a$, not $a$.",
    ],
    exam_tips=[
        "Given two non-consecutive terms (e.g. $u_4=15$, $u_9=40$), set up two simultaneous "
        "equations in $a$ and $d$ and solve them together.",
        "Check your $n$-th term formula by substituting $n=1$ and $n=2$ and confirming it "
        "matches the sequence you were given.",
        "If you already know the last term $l$, use $S_n=\\tfrac{n}{2}(a+l)$ — it's often "
        "quicker than recomputing with $d$.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: the Sequence app (Menu → Sequence) generates a table of $u_n$ "
        "values directly, useful for checking your formula against several terms at once."
    ),
    memory_trick=(
        "“Start at $a$, step back one, then walk in steps of $d$” — $a+(n-1)d$: you take "
        "$(n-1)$ steps of size $d$ from the first term, not $n$ steps."
    ),
    quick_practice={
        "prompt": "Find the 20th term of $4,9,14,19,\\ldots$.",
        "answer": "$$u_{20}=99$$",
    },
    challenge_question={
        "prompt": "An arithmetic sequence has 3rd term $13$ and 8th term $33$. Find the sum of "
        "the first 40 terms.",
        "answer": "$$S_{40}=3320$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked: u_50=6*50-1=299 and S_50=25*(10+294)=7600 (main worked "
        "example, matches). u_20=4+19*5=99 (quick practice, matches). Challenge question: "
        "solving a+2d=13 and a+7d=33 gives a=5, d=4, so S_40=20*(10+156)=3320 — the generated "
        "answer (4120) was wrong and corrected here (see tests/test_notes_content.py).",
    ],
)
