"""Thirty-third notes topic overall, and the first in the Differential
Equations bucket (previously empty). Deliberately paired with
integration_power_rule.py — separation of variables is integration applied
twice, once per side. Authored directly (see
quadratic_formula_and_discriminant.py's docstring for the free-tier-quota
reasoning). Every claimed solution below is independently re-checked with
SymPy in tests/test_notes_content.py by differentiating it back (implicitly
where needed) and confirming the original differential equation holds.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AA_HL.value,
    Curriculum.A_LEVEL.value,
    Curriculum.EDEXCEL_IAL.value,
    Curriculum.AP_CALCULUS.value,
]

SEPARABLE_DIFFERENTIAL_EQUATIONS = NoteContent(
    topic_title="First-Order Differential Equations: Separation of Variables",
    topic="Differential Equations",
    curriculum="IB Mathematics AA HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "A differential equation describes how a quantity CHANGES, not what it equals directly — "
        "population growth, radioactive decay, and cooling all start life as a rate-of-change "
        "statement. Separation of variables is the most direct way to turn that rate into an "
        "actual formula for the quantity itself."
    ),
    key_ideas=[
        "A differential equation involves a derivative; 'solving' it means finding the original "
        "function it came from, not just a single number.",
        r"An equation is separable when it can be rearranged into $\dfrac{dy}{dx}=f(x)g(y)$ — all "
        r"the $y$'s (with $dy$) on one side, all the $x$'s (with $dx$) on the other, then both "
        "sides integrated separately.",
        "Always include a constant of integration — combine the two constants from each side "
        "into a single one once both integrals are done.",
        "A 'general solution' contains an arbitrary constant; a 'particular solution' uses given "
        "information (like a point the curve passes through) to pin that constant down exactly.",
    ],
    formulas=[
        r"$$\dfrac{dy}{dx}=f(x)g(y) \implies \int\dfrac{1}{g(y)}\,dy=\int f(x)\,dx$$",
    ],
    visual_explanation=(
        r"Picture $\dfrac{dy}{dx}=f(x)g(y)$ as a recipe telling you the slope at every point "
        "$(x,y)$ in the plane. Separating variables regroups that rule so every $y$-dependent "
        "piece sits with $dy$ and every $x$-dependent piece sits with $dx$ — at that point, each "
        "side is an ordinary single-variable integral, and integrating both sides reconstructs "
        "the family of curves that all share that same slope rule."
    ),
    graph=None,
    worked_example={
        "prompt": "Solve $\\dfrac{dy}{dx}=2xy$, given $y=3$ when $x=0$.",
        "steps": [
            {
                "step_number": 1,
                "work": "$\\dfrac{1}{y}\\,dy=2x\\,dx$",
                "explanation": "Separate the variables: divide both sides by $y$, multiply both sides by $dx$.",
            },
            {
                "step_number": 2,
                "work": "$\\ln|y|=x^2+C$",
                "explanation": "Integrate both sides separately.",
            },
            {
                "step_number": 3,
                "work": "$y=Ae^{x^2}$",
                "explanation": "Exponentiate both sides; relabel the constant $e^C$ as a new constant $A$.",
            },
            {
                "step_number": 4,
                "work": "$3=Ae^{0} \\implies A=3$",
                "explanation": "Substitute the given condition $y=3$ at $x=0$ to find $A$.",
            },
        ],
        "result": "$$y=3e^{x^2}$$",
    },
    why_the_method_works=(
        r"Treating $\dfrac{dy}{dx}$ as a genuine fraction that can be split apart is a shortcut "
        "for a fully rigorous substitution argument, but it always gives the correct answer for a "
        "truly separable equation — differentiating the final solution with the chain rule "
        "exactly reverses every step taken. Checking a proposed solution by differentiating it "
        "back is therefore always a valid, fully rigorous way to confirm the shortcut worked."
    ),
    common_mistakes=[
        r"Forgetting the constant of integration, or adding it to only ONE side instead of "
        "combining both sides' constants into one.",
        r"Trying to separate an equation that genuinely isn't separable — e.g. $\dfrac{dy}{dx}=x+y$ "
        "can't be split into an $x$-only side and a $y$-only side.",
        "Losing the modulus sign inside a logarithm (writing $\\ln y$ instead of $\\ln|y|$), which "
        "matters when $y$ could be negative.",
        "Substituting the given condition into the ORIGINAL differential equation instead of into "
        "the solved general solution.",
    ],
    exam_tips=[
        "Rearrange fully into separated form BEFORE integrating anything — trying to integrate a "
        "mixed expression is a common source of errors.",
        "Use the given condition immediately after finding the general solution, not before — it "
        "only makes sense to substitute into a solution containing the constant.",
        "Always verify your final answer by differentiating it back and checking it satisfies the "
        "original differential equation — this catches nearly every algebra slip.",
    ],
    calculator_guidance=(
        "On a Casio fx-CG50: there's no direct differential-equation solver, but once you have a "
        "candidate solution, the calculator's numerical derivative tool can spot-check that it "
        "matches the original rate of change at a few sample points."
    ),
    memory_trick=(
        "\"y's with dy, x's with dx\" — say it while rearranging, and the separation step becomes "
        "almost automatic."
    ),
    quick_practice={
        "prompt": "Solve $\\dfrac{dy}{dx}=\\dfrac{y}{x}$ (for $x>0$), given $y=2$ when $x=1$.",
        "answer": "$$y=2x$$",
    },
    challenge_question={
        "prompt": (
            "Solve $\\dfrac{dy}{dx}=\\dfrac{3x^2}{y}$ (for $y>0$), given $y=2$ when $x=1$."
        ),
        "answer": r"$$y=\sqrt{2x^3+2}$$",
    },
    verified=True,
    verification_notes=[
        "Independently re-checked with SymPy by differentiating each claimed solution back: "
        "d/dx(3e^(x^2))-2x*(3e^(x^2))=0 exactly, confirming it satisfies dy/dx=2xy, with y(0)=3. "
        "Quick practice: d/dx(2x)-(2x)/x=0 exactly, y(1)=2. Challenge: for y=sqrt(2x^3+2), "
        "d/dx(y)-3x^2/y=0 exactly (implicit check), and y(1)=2 "
        "(see tests/test_notes_content.py).",
    ],
)
