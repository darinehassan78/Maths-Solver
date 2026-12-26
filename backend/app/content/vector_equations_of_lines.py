"""Vector equations of lines in 2D and 3D (IB AHL 3.11, plus the
intersecting / skew test that AA HL also asks for), added 2026-11-10 for IB
Maths AI HL and AA HL. Authored directly. Every parameter, intersection
point and angle is re-solved with SymPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AI_HL.value,
    Curriculum.IB_AA_HL.value,
]

VECTOR_EQUATIONS_OF_LINES = NoteContent(
    topic_title="Vector Equations of Lines",
    topic="Vectors",
    curriculum="IB Mathematics AI HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "In 3D a line has no gradient and no $y=mx+c$, so lines are written with vectors: a starting "
        "point plus any multiple of a direction. The same equation describes the path of a ship, a "
        "plane or a drone, so it is used directly in kinematics questions too."
    ),
    key_ideas=[
        r"A line's vector equation is $\mathbf{r}=\mathbf{a}+\lambda\mathbf{b}$: $\mathbf{a}$ is the position "
        r"vector of any point on the line, $\mathbf{b}$ is a direction vector and $\lambda$ is a scalar "
        r"parameter. Each value of $\lambda$ gives one point on the line.",
        r"For the line through $A$ and $B$, use $\mathbf{a}=\vec{OA}$ and $\mathbf{b}=\vec{AB}$.",
        r"Parametric form writes each coordinate separately: $x=a_1+\lambda b_1$, $y=a_2+\lambda b_2$, "
        r"$z=a_3+\lambda b_3$.",
        r"A point lies on the line if one value of $\lambda$ works in every coordinate.",
        "The angle between two lines comes from their direction vectors only. Take the modulus of the "
        "scalar product so the answer is the acute angle.",
        "Two lines in 3D are parallel (direction vectors are multiples), intersecting (one pair of "
        r"parameters satisfies all three equations) or skew (neither: they never meet and are not parallel).",
    ],
    formulas=[
        r"$$\mathbf{r}=\mathbf{a}+\lambda\mathbf{b}$$",
        r"$$x=a_1+\lambda b_1,\quad y=a_2+\lambda b_2,\quad z=a_3+\lambda b_3$$",
        r"$$\cos\theta=\dfrac{|\mathbf{b}_1\cdot\mathbf{b}_2|}{|\mathbf{b}_1||\mathbf{b}_2|}$$",
    ],
    visual_explanation=(
        r"Start at the point $A$, then step along the direction vector $\mathbf{b}$. One step is "
        r"$\lambda=1$, two steps is $\lambda=2$, and negative $\lambda$ walks backwards."
    ),
    graph=None,
    worked_example={
        "prompt": (
            r"Find a vector equation of the line $L$ through $A(2,-1,3)$ and $B(5,1,2)$. Determine whether "
            r"the point $P(11,5,0)$ lies on $L$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": r"$\vec{AB}=\begin{pmatrix}5-2\\1-(-1)\\2-3\end{pmatrix}=\begin{pmatrix}3\\2\\-1\end{pmatrix}$",
                "explanation": "The direction vector goes from one known point to the other.",
            },
            {
                "step_number": 2,
                "work": r"$\mathbf{r}=\begin{pmatrix}2\\-1\\3\end{pmatrix}+\lambda\begin{pmatrix}3\\2\\-1\end{pmatrix}$",
                "explanation": r"Start at $A$ and add any multiple of the direction.",
            },
            {
                "step_number": 3,
                "work": r"$2+3\lambda=11\ \Rightarrow\ \lambda=3$",
                "explanation": r"Use the $x$ coordinate of $P$ to find the only possible $\lambda$.",
            },
            {
                "step_number": 4,
                "work": r"$y=-1+2(3)=5\ \checkmark,\quad z=3-3=0\ \checkmark$",
                "explanation": r"Test that same $\lambda$ in the other coordinates. Both match $P$.",
            },
        ],
        "result": (
            r"$$\mathbf{r}=\begin{pmatrix}2\\-1\\3\end{pmatrix}+\lambda\begin{pmatrix}3\\2\\-1\end{pmatrix}$$" "\n"
            r"$$P\text{ lies on }L\ (\lambda=3)$$"
        ),
    },
    extra_worked_examples=[
        {
            "prompt": (
                r"Find the acute angle between the lines with direction vectors "
                r"$\begin{pmatrix}3\\2\\-1\end{pmatrix}$ and $\begin{pmatrix}1\\-1\\4\end{pmatrix}$."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$\mathbf{b}_1\cdot\mathbf{b}_2=3-2-4=-3$",
                    "explanation": "Only the direction vectors matter for the angle.",
                },
                {
                    "step_number": 2,
                    "work": r"$|\mathbf{b}_1|=\sqrt{14},\quad |\mathbf{b}_2|=\sqrt{18}$",
                    "explanation": "Find both magnitudes.",
                },
                {
                    "step_number": 3,
                    "work": r"$\cos\theta=\dfrac{|-3|}{\sqrt{14}\sqrt{18}}\ \Rightarrow\ \theta\approx79.1^\circ$",
                    "explanation": "The modulus makes the cosine positive, so the angle is acute.",
                },
            ],
            "result": r"$$\theta\approx79.1^\circ$$",
        },
        {
            "prompt": (
                r"Show that the lines $L_1:\ \mathbf{r}=\begin{pmatrix}1\\2\\0\end{pmatrix}+\lambda\begin{pmatrix}1\\-1\\2\end{pmatrix}$ "
                r"and $L_2:\ \mathbf{r}=\begin{pmatrix}5\\1\\2\end{pmatrix}+\mu\begin{pmatrix}2\\1\\-2\end{pmatrix}$ "
                r"intersect, and find the point of intersection."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$1+\lambda=5+2\mu,\qquad 2-\lambda=1+\mu$",
                    "explanation": r"Set the $x$ and $y$ coordinates equal. Use a different letter for each line's parameter.",
                },
                {
                    "step_number": 2,
                    "work": r"$3=6+3\mu\ \Rightarrow\ \mu=-1,\ \lambda=2$",
                    "explanation": r"Add the two equations to remove $\lambda$.",
                },
                {
                    "step_number": 3,
                    "work": r"$z:\ 0+2(2)=4,\qquad 2-2(-1)=4\ \checkmark$",
                    "explanation": "The third coordinate must also agree. It does, so the lines meet.",
                },
                {
                    "step_number": 4,
                    "work": r"$\begin{pmatrix}1\\2\\0\end{pmatrix}+2\begin{pmatrix}1\\-1\\2\end{pmatrix}=\begin{pmatrix}3\\0\\4\end{pmatrix}$",
                    "explanation": r"Substitute $\lambda=2$ into $L_1$ to get the point.",
                },
            ],
            "result": r"$$\text{The lines intersect at }(3,\,0,\,4)$$",
        },
        {
            "prompt": (
                r"Show that $L_1:\ \mathbf{r}=\begin{pmatrix}1\\2\\0\end{pmatrix}+\lambda\begin{pmatrix}1\\-1\\2\end{pmatrix}$ "
                r"and $L_3:\ \mathbf{r}=\begin{pmatrix}0\\1\\1\end{pmatrix}+\mu\begin{pmatrix}1\\1\\1\end{pmatrix}$ are skew."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$\begin{pmatrix}1\\-1\\2\end{pmatrix}\neq k\begin{pmatrix}1\\1\\1\end{pmatrix}$",
                    "explanation": "The direction vectors are not multiples of each other, so the lines are not parallel.",
                },
                {
                    "step_number": 2,
                    "work": r"$1+\lambda=\mu,\qquad 2-\lambda=1+\mu\ \Rightarrow\ \lambda=0,\ \mu=1$",
                    "explanation": r"Solve the $x$ and $y$ equations together.",
                },
                {
                    "step_number": 3,
                    "work": r"$z:\ 0+2(0)=0,\qquad 1+1=2,\qquad 0\neq2$",
                    "explanation": "The third coordinate fails, so there is no common point.",
                },
            ],
            "result": r"$$\text{Not parallel and they do not meet, so the lines are skew.}$$",
        },
    ],
    why_the_method_works=(
        r"Every point on a straight line can be reached by starting at one fixed point on it and moving "
        r"some distance along the line's direction. $\lambda\mathbf{b}$ is exactly that move: its length is "
        r"$|\lambda||\mathbf{b}|$ and it always points along the line, so as $\lambda$ runs through all real "
        r"numbers, $\mathbf{a}+\lambda\mathbf{b}$ traces out the whole line and nothing else. Two lines meet "
        r"only where the same point is reached on both, so the coordinates must agree for one pair "
        r"$(\lambda,\mu)$; in 3D there are three equations but only two unknowns, which is why the third "
        r"equation is the real test."
    ),
    common_mistakes=[
        r"Using the same parameter letter for both lines. The lines reach the point at different parameter "
        r"values, so use $\lambda$ for one and $\mu$ for the other.",
        "Solving two of the three equations and forgetting to check the third. Without that check you "
        "can't tell intersecting lines from skew ones.",
        r"Using position vectors instead of direction vectors to find the angle between lines.",
        r"Writing $\mathbf{r}=\mathbf{b}+\lambda\mathbf{a}$, with the point and the direction swapped.",
        "Giving the obtuse angle. The angle between lines is the acute one, so use the modulus.",
    ],
    exam_tips=[
        r"A line has many correct equations: any point on it and any multiple of the direction both work. "
        r"Don't worry if your answer looks different from the mark scheme; check that it describes the same line.",
        "When the question says 'show that the lines intersect', write the three equations, solve two, and "
        "show the third is satisfied. Then give the point.",
        r"For a 2D line, eliminating $\lambda$ from the parametric equations gives the Cartesian equation.",
        "In AI HL, lines often appear as the path of a moving object. The parameter is then time, which "
        "links this page to vector kinematics.",
    ],
    calculator_guidance=(
        "Use the simultaneous-equation solver for the x and y equations to find λ and μ, then check the z "
        "equation by hand.\n"
        "The angle between direction vectors can be found with dotP( and norm( as for any two vectors."
    ),
    memory_trick=(
        "'Start, then step.' The line is where you start ($\\mathbf{a}$) plus how many steps "
        "($\\lambda$) of the direction ($\\mathbf{b}$)."
    ),
    quick_practice={
        "prompt": r"Find the Cartesian equation of the 2D line $\mathbf{r}=\begin{pmatrix}1\\4\end{pmatrix}+t\begin{pmatrix}2\\-1\end{pmatrix}$.",
        "answer": r"$$x+2y=9$$",
    },
    challenge_question={
        "prompt": (
            r"Show that $L_1:\ \mathbf{r}=\begin{pmatrix}1\\0\\2\end{pmatrix}+\lambda\begin{pmatrix}2\\1\\-1\end{pmatrix}$ and "
            r"$L_2:\ \mathbf{r}=\begin{pmatrix}4\\3\\0\end{pmatrix}+\mu\begin{pmatrix}1\\2\\-1\end{pmatrix}$ intersect. "
            r"Find the point of intersection and the acute angle between the lines."
        ),
        "answer": (
            r"$$\lambda=1,\ \mu=-1:\ \text{they meet at }(3,\,1,\,1)$$" "\n"
            r"$$\cos\theta=\tfrac56,\quad \theta\approx33.6^\circ$$"
        ),
    },
    verified=True,
    verification_notes=[
        "Re-solved with SymPy in tests/test_notes_content.py: AB = (3,2,-1) and P(11,5,0) at lambda = 3; "
        "angle between (3,2,-1) and (1,-1,4) is 79.1°; L1 and L2 meet at (3,0,4) with lambda = 2, mu = -1; "
        "L1 and L3 have no solution (skew); x + 2y = 9; the challenge lines meet at (3,1,1) at 33.6°.",
    ],
)
