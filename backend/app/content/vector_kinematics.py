"""Vector kinematics: motion with constant velocity, meeting and closest
approach, and variable velocity in 2D (IB AHL 3.12), added 2026-11-10 for
IB Maths AI HL. Authored directly. Every position, time and distance is
re-checked with SymPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AI_HL.value,
]

VECTOR_KINEMATICS = NoteContent(
    topic_title="Vector Kinematics: Ships, Collisions & Closest Approach",
    topic="Vectors",
    curriculum="IB Mathematics AI HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="challenging",
    why_it_matters=(
        "AI HL papers love moving objects: two ships, a plane and a drone, a ball in flight. Writing the "
        "position as a vector in terms of time lets you find where something is, how fast it is going, "
        "whether two objects collide and how close they get. It is one of the most common long "
        "questions in Paper 2."
    ),
    key_ideas=[
        r"With constant velocity, the position at time $t$ is $\mathbf{r}=\mathbf{r}_0+t\mathbf{v}$: the "
        r"starting position plus time multiplied by the velocity vector. This is a vector line with time as the "
        r"parameter.",
        r"Speed is the magnitude of the velocity: $|\mathbf{v}|$. Velocity is a vector; speed is a number.",
        "Two objects collide only if they are at the same place at the same time: set the position vectors "
        r"equal with the same $t$, and every component must give the same $t$.",
        "If their paths cross but the times differ, the paths intersect but the objects do not collide.",
        r"The distance between the objects at time $t$ is $d(t)=|\mathbf{r}_B-\mathbf{r}_A|$. The closest "
        r"approach is the minimum of $d$: minimise $d^2$ (a quadratic in $t$), use the GDC, or use the fact "
        r"that at the closest point the relative position is perpendicular to the relative velocity.",
        r"With variable velocity, $\mathbf{v}=\dfrac{d\mathbf{r}}{dt}$ and $\mathbf{a}=\dfrac{d\mathbf{v}}{dt}$: "
        r"differentiate each component separately.",
    ],
    formulas=[
        r"$$\mathbf{r}=\mathbf{r}_0+t\mathbf{v}$$",
        r"$$\text{speed}=|\mathbf{v}|$$",
        r"$$d(t)=|\mathbf{r}_B(t)-\mathbf{r}_A(t)|$$",
        r"$$\mathbf{v}=\dfrac{d\mathbf{r}}{dt},\qquad \mathbf{a}=\dfrac{d\mathbf{v}}{dt}$$",
    ],
    visual_explanation=(
        "Each ship moves along a straight line, one equal step of its velocity vector every hour. The "
        "gap between them shrinks, reaches a minimum, then grows again."
    ),
    graph=None,
    worked_example={
        "prompt": (
            r"At 12:00 ship $A$ is at $(1,2)$ and moves with velocity $\begin{pmatrix}3\\4\end{pmatrix}$ km/h. "
            r"Ship $B$ is at $(10,-3)$ and moves with velocity $\begin{pmatrix}1\\6\end{pmatrix}$ km/h. Find "
            r"the speed of $A$, and the time and distance of closest approach."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": r"$|\mathbf{v}_A|=\sqrt{3^2+4^2}=5\text{ km/h}$",
                "explanation": "Speed is the magnitude of the velocity vector.",
            },
            {
                "step_number": 2,
                "work": (
                    r"$\mathbf{r}_A=\begin{pmatrix}1+3t\\2+4t\end{pmatrix},\quad "
                    r"\mathbf{r}_B=\begin{pmatrix}10+t\\-3+6t\end{pmatrix}$"
                ),
                "explanation": r"Write both positions in terms of $t$, the hours after 12:00.",
            },
            {
                "step_number": 3,
                "work": r"$\mathbf{r}_B-\mathbf{r}_A=\begin{pmatrix}9-2t\\-5+2t\end{pmatrix}$",
                "explanation": r"This vector goes from $A$ to $B$ at time $t$.",
            },
            {
                "step_number": 4,
                "work": r"$d^2=(9-2t)^2+(-5+2t)^2=8t^2-56t+106$",
                "explanation": r"Square the distance to avoid the square root. It has its minimum at the same $t$.",
            },
            {
                "step_number": 5,
                "work": r"$t=\dfrac{56}{2(8)}=3.5$",
                "explanation": r"The vertex of a quadratic is at $t=-\dfrac{b}{2a}$ (or differentiate and set it to $0$).",
            },
            {
                "step_number": 6,
                "work": r"$d^2=8(3.5)^2-56(3.5)+106=8,\quad d=\sqrt8=2\sqrt2\approx2.83\text{ km}$",
                "explanation": r"Substitute back. At $t=3.5$ the gap vector is $\begin{pmatrix}2\\2\end{pmatrix}$.",
            },
        ],
        "result": (
            r"$$|\mathbf{v}_A|=5\text{ km/h}$$" "\n"
            r"$$\text{Closest at }t=3.5\text{ h (15:30), distance }2\sqrt2\approx2.83\text{ km}$$"
        ),
    },
    extra_worked_examples=[
        {
            "prompt": (
                r"Boat $P$ has position $\mathbf{r}_P=\begin{pmatrix}2\\5\end{pmatrix}+t\begin{pmatrix}3\\-1\end{pmatrix}$ and "
                r"boat $Q$ has $\mathbf{r}_Q=\begin{pmatrix}-4\\11\end{pmatrix}+t\begin{pmatrix}5\\-3\end{pmatrix}$. "
                r"Show that they collide, and find where."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$x:\ 2+3t=-4+5t\ \Rightarrow\ t=3$",
                    "explanation": r"The same $t$ is used for both boats, because a collision needs the same time.",
                },
                {
                    "step_number": 2,
                    "work": r"$y:\ 5-t=11-3t\ \Rightarrow\ t=3\ \checkmark$",
                    "explanation": "The other component gives the same time, so they really are in the same place at once.",
                },
                {
                    "step_number": 3,
                    "work": r"$\mathbf{r}_P(3)=\begin{pmatrix}11\\2\end{pmatrix}$",
                    "explanation": r"Substitute $t=3$ to find the position.",
                },
            ],
            "result": r"$$\text{They collide at }t=3\text{ at }(11,\,2)$$",
        },
        {
            "prompt": (
                r"Boat $P$: $\mathbf{r}_P=t\begin{pmatrix}2\\1\end{pmatrix}$. Boat $Q$: "
                r"$\mathbf{r}_Q=\begin{pmatrix}10\\-5\end{pmatrix}+t\begin{pmatrix}-2\\4\end{pmatrix}$. Do their paths "
                r"cross? Do they collide?"
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$2s=10-2u,\qquad s=-5+4u$",
                    "explanation": r"For the paths, the times can differ, so use $s$ for $P$ and $u$ for $Q$.",
                },
                {
                    "step_number": 2,
                    "work": r"$2(-5+4u)=10-2u\ \Rightarrow\ u=2,\ s=3$",
                    "explanation": "Substitute and solve.",
                },
                {
                    "step_number": 3,
                    "work": r"$\mathbf{r}_P(3)=\mathbf{r}_Q(2)=\begin{pmatrix}6\\3\end{pmatrix}$",
                    "explanation": "The paths cross at $(6,3)$.",
                },
                {
                    "step_number": 4,
                    "work": r"$s=3\neq u=2$",
                    "explanation": r"$Q$ passes through $(6,3)$ at $t=2$, but $P$ only gets there at $t=3$.",
                },
            ],
            "result": r"$$\text{The paths cross at }(6,3)\text{, but the boats do not collide.}$$",
        },
        {
            "prompt": (
                r"A ball has position $\mathbf{r}=\begin{pmatrix}2t\\12t-5t^2\end{pmatrix}$ m at time $t$ seconds. "
                r"Find its velocity and acceleration, its speed at $t=1$, and its highest point."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$\mathbf{v}=\dfrac{d\mathbf{r}}{dt}=\begin{pmatrix}2\\12-10t\end{pmatrix},\quad \mathbf{a}=\begin{pmatrix}0\\-10\end{pmatrix}$",
                    "explanation": "Differentiate each component.",
                },
                {
                    "step_number": 2,
                    "work": r"$\mathbf{v}(1)=\begin{pmatrix}2\\2\end{pmatrix},\quad |\mathbf{v}(1)|=\sqrt8=2\sqrt2\approx2.83\text{ m/s}$",
                    "explanation": "Speed is the magnitude of the velocity at that moment.",
                },
                {
                    "step_number": 3,
                    "work": r"$12-10t=0\ \Rightarrow\ t=1.2$",
                    "explanation": "At the highest point the vertical velocity is zero.",
                },
                {
                    "step_number": 4,
                    "work": r"$\mathbf{r}(1.2)=\begin{pmatrix}2.4\\14.4-7.2\end{pmatrix}=\begin{pmatrix}2.4\\7.2\end{pmatrix}$",
                    "explanation": "Substitute that time into the position.",
                },
            ],
            "result": (
                r"$$\mathbf{v}=\begin{pmatrix}2\\12-10t\end{pmatrix},\quad \mathbf{a}=\begin{pmatrix}0\\-10\end{pmatrix}$$" "\n"
                r"$$\text{Speed at }t=1\approx2.83\text{ m/s; highest point }(2.4,\,7.2)$$"
            ),
        },
    ],
    why_the_method_works=(
        r"Constant velocity means the object moves by the same vector $\mathbf{v}$ every unit of time, so after "
        r"$t$ units it has moved $t\mathbf{v}$ from where it started. The gap $\mathbf{r}_B-\mathbf{r}_A$ is "
        r"itself a straight-line motion (starting gap plus $t$ times the relative velocity), so its squared length "
        r"is a quadratic in $t$ with a single minimum. At that minimum the gap is no longer shrinking, which "
        r"happens exactly when it is perpendicular to the relative velocity: in the worked example, "
        r"$\begin{pmatrix}2\\2\end{pmatrix}\cdot\begin{pmatrix}-2\\2\end{pmatrix}=0$."
    ),
    common_mistakes=[
        "Using different times for a collision. Two objects collide only at the same place at the same time.",
        "Giving the velocity vector when the question asks for speed (or the other way round).",
        r"Using $t$ as the clock time: if $t=0$ is 12:00, then $t=3.5$ is 15:30, not 3:50.",
        r"Minimising $d$ by setting $d=0$. The objects may never meet; the closest distance is the minimum, "
        r"not zero.",
        "Forgetting units: km and km/h, m and m/s.",
    ],
    exam_tips=[
        r"Read the question for the meaning of $t=0$ and the units of time before writing $\mathbf{r}=\mathbf{r}_0+t\mathbf{v}$.",
        "On the GDC, graph d(t) and use the minimum function to check the closest-approach time and distance.",
        r"If a velocity is given as a speed and a direction, the velocity vector is speed $\times$ the unit "
        r"vector in that direction.",
        "'Show that the ships do not collide' needs the two time values found from different components and a "
        "statement that they differ.",
    ],
    calculator_guidance=(
        "Enter d(t) = √((9−2t)² + (−5+2t)²) as Y1, graph it for t ≥ 0, and use 'minimum' to get t = 3.5 and "
        "d ≈ 2.83.\n"
        "For a collision, use the equation solver on each component separately and compare the times."
    ),
    memory_trick=(
        "'Same place, same time.' A collision needs both; paths crossing only needs the same place."
    ),
    quick_practice={
        "prompt": (
            r"A boat starts at $(3,-1)$ km and moves with velocity $\begin{pmatrix}2\\5\end{pmatrix}$ km/h. "
            r"Find its position after 2 hours and its speed."
        ),
        "answer": r"$$(7,\,9)$$" "\n" r"$$\sqrt{29}\approx5.39\text{ km/h}$$",
    },
    challenge_question={
        "prompt": (
            r"Drone $A$ has position $\mathbf{r}_A=t\begin{pmatrix}3\\1\\1\end{pmatrix}$ and drone $B$ has "
            r"$\mathbf{r}_B=\begin{pmatrix}20\\-5\\4\end{pmatrix}+t\begin{pmatrix}-1\\3\\1\end{pmatrix}$, in metres, "
            r"$t$ in seconds. Find the minimum distance between the drones and when it occurs."
        ),
        "answer": r"$$t=4.5\text{ s}$$" "\n" r"$$d_{\min}=6\text{ m}$$",
    },
    verified=True,
    verification_notes=[
        "Re-checked with SymPy in tests/test_notes_content.py: d^2 = 8t^2 - 56t + 106, minimum 8 at t = 3.5; "
        "P and Q collide at t = 3 at (11,2); the crossing paths meet at (6,3) at s = 3, u = 2; the ball has "
        "v = (2, 12-10t), speed 2*sqrt(2) at t = 1, top at (2.4, 7.2); the quick practice gives (7,9) and "
        "sqrt(29); the drones are closest at t = 4.5 s, 6 m apart.",
    ],
)
