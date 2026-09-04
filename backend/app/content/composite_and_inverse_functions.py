"""Twentieth notes topic overall, and the first in the Functions bucket
(previously empty — see the Notes Coverage Tree artifact this session used
to pick it). Authored directly (see quadratic_formula_and_discriminant.py's
docstring for the free-tier-quota reasoning), every claimed result
independently re-checked with SymPy in tests/test_notes_content.py: fg(x)
and gf(x) by symbolic equivalence, f^-1 by composing it back with f to
confirm it returns x, and the domain-restricted challenge by direct
numeric substitution.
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

COMPOSITE_AND_INVERSE_FUNCTIONS = NoteContent(
    topic_title="Composite & Inverse Functions",
    topic="Functions",
    curriculum="GCSE / IGCSE",
    level="Higher",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Composite functions describe chaining processes together — apply one rule, then feed "
        "the result straight into another — and inverse functions describe undoing a process "
        "exactly. Both ideas reappear constantly once calculus starts (the chain rule is built "
        "entirely on composite functions), so getting the notation and order right now pays off "
        "for years."
    ),
    key_ideas=[
        "A function machine takes an input, applies a rule, and produces one output; a composite "
        "function bolts two machines together, feeding the first machine's output straight into "
        "the second.",
        r"$fg(x)$ means 'do $g$ first, then $f$' — apply the function closest to $x$ first, even "
        "though $f$ is written first in the notation.",
        r"The inverse function $f^{-1}(x)$ undoes exactly what $f(x)$ does, step by step in reverse "
        "order — it only exists as a genuine function when $f$ is one-to-one.",
        r"$f\big(f^{-1}(x)\big)=f^{-1}\big(f(x)\big)=x$ for every valid $x$ — applying a function "
        "and then its inverse, in either order, always returns you to where you started.",
        r"The domain of $f^{-1}$ is the range of $f$, and vice versa; graphically, $y=f^{-1}(x)$ is "
        "the reflection of $y=f(x)$ in the line $y=x$.",
    ],
    formulas=[
        r"$$fg(x) = f\big(g(x)\big)$$",
        r"$$f^{-1}\big(f(x)\big) = x$$",
    ],
    visual_explanation=(
        "Picture two function machines bolted together in a line: for $fg(x)$, a number enters the "
        "$g$-machine first, and whatever comes out the other end feeds straight into the "
        "$f$-machine — the final output is $fg(x)$. An inverse function is the same machine run "
        "backwards, each step undone in reverse order, sending the output back to the original "
        "input. Graphically, $y=f^{-1}(x)$ is just $y=f(x)$ flipped across the diagonal line "
        "$y=x$: every point $(a,b)$ on the original curve becomes $(b,a)$ on the inverse."
    ),
    graph=None,
    worked_example={
        "prompt": "Given $f(x)=2x+3$ and $g(x)=x^2-1$, find $fg(x)$ and $gf(x)$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$fg(x)=f\\big(g(x)\\big)=f(x^2-1)$",
                "explanation": "Substitute $g(x)$ into $f$ — $g$ acts first, so its whole output becomes the new input to $f$.",
            },
            {
                "step_number": 2,
                "work": "$f(x^2-1)=2(x^2-1)+3$",
                "explanation": "Apply $f$'s rule (\"double it, then add 3\") to the input $x^2-1$.",
            },
            {
                "step_number": 3,
                "work": "$fg(x)=2x^2-2+3=2x^2+1$",
                "explanation": "Expand and simplify.",
            },
            {
                "step_number": 4,
                "work": "$gf(x)=g\\big(f(x)\\big)=g(2x+3)=(2x+3)^2-1$",
                "explanation": "Now the other order: $f$ acts first, and its output feeds into $g$.",
            },
            {
                "step_number": 5,
                "work": "$gf(x)=4x^2+12x+9-1=4x^2+12x+8$",
                "explanation": "Expand and simplify — a completely different result from $fg(x)$, confirming the order matters.",
            },
        ],
        "result": "$$fg(x)=2x^2+1, \\quad gf(x)=4x^2+12x+8$$",
    },
    why_the_method_works=(
        "Substituting $g(x)$ into $f(x)$ works because function notation literally means \"apply "
        "this rule to whatever sits inside the brackets\" — $g(x)$ IS the input, whatever "
        "expression it happens to be, exactly like substituting a number would be. Finding an "
        "inverse by swapping $x$ and $y$ works for the same underlying reason: a function's graph "
        "is a set of (input, output) pairs, and reversing the function means reversing the roles "
        "of input and output for every single pair — which is precisely what swapping the two "
        "variables achieves algebraically."
    ),
    common_mistakes=[
        r"Working $fg(x)$ in the wrong order — computing $g(f(x))$ instead of $f(g(x))$, because "
        "'$fg$' looks like it should mean '$f$ first'.",
        r"Assuming $fg(x)=gf(x)$ — composition is not commutative in general, as the worked example "
        "above shows directly.",
        r"Confusing $f^{-1}(x)$ with $\dfrac{1}{f(x)}$ — the '$-1$' is an inverse-function label, "
        "not a power.",
        "Forgetting to check a found inverse actually works, or ignoring a domain restriction that "
        "rules out one branch of a composite equation's solutions.",
    ],
    exam_tips=[
        r"To find $fg(x)$, substitute the WHOLE expression for $g(x)$ into every $x$ in $f(x)$ — "
        "wrap it in brackets first to avoid sign and order errors.",
        r"To find an inverse: write $y=f(x)$, swap $x$ and $y$, then rearrange for the new $y$ — "
        "three clean steps, every time.",
        r"Check an inverse by composing it back with the original: $f\big(f^{-1}(x)\big)$ should "
        "simplify to exactly $x$.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: define $f(x)$ and $g(x)$ in the Table or Graph app's Y= editor, then "
        "enter $Y_3=Y_1(Y_2(X))$ to evaluate a composite function numerically at any point — a fast "
        "way to check a symbolic $fg(x)$ answer at a couple of test values."
    ),
    memory_trick=(
        "\"fg means g go first\" — read composite function notation from the INSIDE out. For "
        "inverses: \"swap $x$ and $y$, then solve for $y$\" is the whole method in six words."
    ),
    quick_practice={
        "prompt": "Given $f(x)=\\dfrac{3x-1}{2}$, find $f^{-1}(x)$.",
        "answer": "$$f^{-1}(x)=\\dfrac{2x+1}{3}$$",
    },
    challenge_question={
        "prompt": (
            "Given $f(x)=x^2+4$ for $x\\ge0$, and $g(x)=2x-1$, solve $fg(x)=29$."
        ),
        "answer": (
            r"$$x=3 \quad (x=-2 \text{ is rejected: } g(-2)=-5 \text{ lies outside } f\text{'s "
            r"domain } x\ge0)$$"
        ),
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy: 2*(x**2-1)+3 simplifies to exactly 2*x**2+1, and "
        "(2*x+3)**2-1 simplifies to exactly 4*x**2+12*x+8 (verify_algebraic_equivalence). Quick "
        "practice: (3*((2*x+1)/3)-1)/2 simplifies to exactly x, confirming f(f^-1(x))=x. "
        "Challenge: g(3)=5 and f(5)=29 (accepted), while g(-2)=-5, which is outside f's domain "
        "x>=0, correctly ruling out x=-2 (see tests/test_notes_content.py).",
    ],
)
