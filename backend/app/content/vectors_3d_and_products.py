"""3D vectors, the scalar product and the vector product (IB AHL 3.10 and
3.13), added 2026-11-10 for IB Maths AI HL (and AA HL, which has the same
content). Authored directly. Every component, magnitude, angle, cross
product and area is recomputed with NumPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AI_HL.value,
    Curriculum.IB_AA_HL.value,
]

VECTORS_3D_AND_PRODUCTS = NoteContent(
    topic_title="3D Vectors: Scalar Product & Vector Product",
    topic="Vectors",
    curriculum="IB Mathematics AI HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "In HL, vectors move into three dimensions. Two products do most of the work: the scalar "
        "(dot) product finds the angle between two vectors and tests for perpendicular lines, and the "
        "vector (cross) product gives a vector perpendicular to two others and the area of a triangle "
        "or parallelogram. These appear in Paper 1 and Paper 2, and they are needed for vector lines "
        "and kinematics."
    ),
    key_ideas=[
        r"A 3D vector can be written as a column $\begin{pmatrix}x\\y\\z\end{pmatrix}$ or as "
        r"$x\mathbf{i}+y\mathbf{j}+z\mathbf{k}$, where $\mathbf{i},\mathbf{j},\mathbf{k}$ are unit vectors "
        r"along the $x$, $y$ and $z$ axes.",
        r"Magnitude: $|\mathbf{v}|=\sqrt{x^2+y^2+z^2}$. A unit vector in the direction of $\mathbf{v}$ is "
        r"$\dfrac{\mathbf{v}}{|\mathbf{v}|}$, and $\vec{AB}=\mathbf{b}-\mathbf{a}$ exactly as in 2D.",
        r"Scalar product: $\mathbf{a}\cdot\mathbf{b}=a_1b_1+a_2b_2+a_3b_3=|\mathbf{a}||\mathbf{b}|\cos\theta$. "
        r"The answer is a number. If $\mathbf{a}\cdot\mathbf{b}=0$ (and neither vector is zero), the vectors "
        r"are perpendicular.",
        r"Vector product: $\mathbf{a}\times\mathbf{b}$ is a vector perpendicular to both $\mathbf{a}$ and "
        r"$\mathbf{b}$, with $|\mathbf{a}\times\mathbf{b}|=|\mathbf{a}||\mathbf{b}|\sin\theta$. Order matters: "
        r"$\mathbf{b}\times\mathbf{a}=-(\mathbf{a}\times\mathbf{b})$.",
        r"Areas: the parallelogram with sides $\mathbf{a}$ and $\mathbf{b}$ has area $|\mathbf{a}\times\mathbf{b}|$, "
        r"and the triangle has half of that.",
        r"The component of $\mathbf{a}$ in the direction of $\mathbf{b}$ is "
        r"$\dfrac{\mathbf{a}\cdot\mathbf{b}}{|\mathbf{b}|}$: how far $\mathbf{a}$ reaches along $\mathbf{b}$.",
    ],
    formulas=[
        r"$$|\mathbf{v}|=\sqrt{x^2+y^2+z^2}$$",
        r"$$\mathbf{a}\cdot\mathbf{b}=a_1b_1+a_2b_2+a_3b_3$$",
        r"$$\cos\theta=\dfrac{\mathbf{a}\cdot\mathbf{b}}{|\mathbf{a}||\mathbf{b}|}$$",
        r"$$\mathbf{a}\times\mathbf{b}=\begin{pmatrix}a_2b_3-a_3b_2\\a_3b_1-a_1b_3\\a_1b_2-a_2b_1\end{pmatrix}$$",
        r"$$|\mathbf{a}\times\mathbf{b}|=|\mathbf{a}||\mathbf{b}|\sin\theta$$",
        r"$$\text{Area of triangle}=\tfrac12|\mathbf{a}\times\mathbf{b}|$$",
    ],
    visual_explanation=(
        r"Picture two arrows $\mathbf{a}$ and $\mathbf{b}$ starting at the same point, with angle $\theta$ "
        r"between them. Together they make a parallelogram, and $\mathbf{a}\times\mathbf{b}$ sticks straight "
        r"out of it."
    ),
    graph=None,
    worked_example={
        "prompt": (
            r"The points $A(1,2,-1)$, $B(4,0,1)$ and $C(2,5,3)$ form a triangle. Find $\angle BAC$ and the "
            r"area of triangle $ABC$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": r"$\vec{AB}=\begin{pmatrix}3\\-2\\2\end{pmatrix},\quad \vec{AC}=\begin{pmatrix}1\\3\\4\end{pmatrix}$",
                "explanation": r"Both vectors must start at $A$, the vertex of the angle. Subtract $A$ from $B$ and from $C$.",
            },
            {
                "step_number": 2,
                "work": r"$|\vec{AB}|=\sqrt{9+4+4}=\sqrt{17},\quad |\vec{AC}|=\sqrt{1+9+16}=\sqrt{26}$",
                "explanation": "Find both magnitudes. Keep them exact until the end.",
            },
            {
                "step_number": 3,
                "work": r"$\vec{AB}\cdot\vec{AC}=3(1)+(-2)(3)+2(4)=5$",
                "explanation": "Multiply matching components and add.",
            },
            {
                "step_number": 4,
                "work": r"$\cos\theta=\dfrac{5}{\sqrt{17}\sqrt{26}}\ \Rightarrow\ \theta\approx76.2^\circ$",
                "explanation": r"Use $\cos\theta=\dfrac{\mathbf{a}\cdot\mathbf{b}}{|\mathbf{a}||\mathbf{b}|}$.",
            },
            {
                "step_number": 5,
                "work": (
                    r"$\vec{AB}\times\vec{AC}=\begin{pmatrix}3\\-2\\2\end{pmatrix}\times\begin{pmatrix}1\\3\\4\end{pmatrix}$"
                ),
                "explanation": (
                    r"For the area we need the vector product. Label the components: "
                    r"$a_1=3,\ a_2=-2,\ a_3=2$ and $b_1=1,\ b_2=3,\ b_3=4$."
                ),
            },
            {
                "step_number": 6,
                "work": (
                    r"$$\begin{aligned}"
                    r"x&:\ a_2b_3-a_3b_2=(-2)(4)-(2)(3)=-8-6=-14\\"
                    r"y&:\ a_3b_1-a_1b_3=(2)(1)-(3)(4)=2-12=-10\\"
                    r"z&:\ a_1b_2-a_2b_1=(3)(3)-(-2)(1)=9+2=11"
                    r"\end{aligned}$$"
                ),
                "explanation": (
                    r"Work out one component at a time, using the formula from the booklet. Each component "
                    r"leaves out its own row: the $x$ component uses only the $y$ and $z$ entries, and so on. "
                    r"Watch the signs: $-(-2)(1)=+2$."
                ),
            },
            {
                "step_number": 7,
                "work": (
                    r"$\vec{AB}\times\vec{AC}=\begin{pmatrix}-14\\-10\\11\end{pmatrix}$"
                ),
                "explanation": (
                    r"Check: the answer must be perpendicular to both vectors. "
                    r"$(-14)(3)+(-10)(-2)+(11)(2)=-42+20+22=0$ and "
                    r"$(-14)(1)+(-10)(3)+(11)(4)=-14-30+44=0$."
                ),
            },
            {
                "step_number": 8,
                "work": r"$\text{Area}=\tfrac12\sqrt{(-14)^2+(-10)^2+11^2}=\tfrac12\sqrt{196+100+121}=\tfrac12\sqrt{417}\approx10.2$",
                "explanation": (
                    r"$|\vec{AB}\times\vec{AC}|$ is the area of the parallelogram with sides $AB$ and $AC$. "
                    r"The triangle is half of it."
                ),
            },
        ],
        "result": r"$$\angle BAC\approx76.2^\circ$$" "\n" r"$$\text{Area}=\tfrac12\sqrt{417}\approx10.2\text{ units}^2$$",
    },
    extra_worked_examples=[
        {
            "prompt": (
                r"Find the value of $p$ for which $\begin{pmatrix}2\\p\\-3\end{pmatrix}$ is perpendicular to "
                r"$\begin{pmatrix}4\\1\\2\end{pmatrix}$, and find a unit vector in the direction of "
                r"$\begin{pmatrix}2\\-1\\2\end{pmatrix}$."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$2(4)+p(1)+(-3)(2)=0\ \Rightarrow\ 2+p=0$",
                    "explanation": "Perpendicular means the scalar product is zero.",
                },
                {
                    "step_number": 2,
                    "work": r"$p=-2$",
                    "explanation": "Solve the linear equation.",
                },
                {
                    "step_number": 3,
                    "work": r"$\left|\begin{pmatrix}2\\-1\\2\end{pmatrix}\right|=\sqrt{4+1+4}=3$",
                    "explanation": "Find the magnitude first.",
                },
                {
                    "step_number": 4,
                    "work": r"$\dfrac13\begin{pmatrix}2\\-1\\2\end{pmatrix}=\begin{pmatrix}2/3\\-1/3\\2/3\end{pmatrix}$",
                    "explanation": "Divide every component by the magnitude.",
                },
            ],
            "result": r"$$p=-2$$" "\n" r"$$\hat{\mathbf{v}}=\begin{pmatrix}2/3\\-1/3\\2/3\end{pmatrix}$$",
        },
        {
            "prompt": (
                r"Find the component of $\mathbf{a}=\begin{pmatrix}5\\1\\2\end{pmatrix}$ in the direction of "
                r"$\mathbf{b}=\begin{pmatrix}2\\-1\\2\end{pmatrix}$, and the size of the component of "
                r"$\mathbf{a}$ perpendicular to $\mathbf{b}$."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$\mathbf{a}\cdot\mathbf{b}=10-1+4=13,\quad |\mathbf{b}|=3$",
                    "explanation": "Find the scalar product and the length of the direction vector.",
                },
                {
                    "step_number": 2,
                    "work": r"$\dfrac{\mathbf{a}\cdot\mathbf{b}}{|\mathbf{b}|}=\dfrac{13}{3}\approx4.33$",
                    "explanation": r"This is how far $\mathbf{a}$ reaches along $\mathbf{b}$.",
                },
                {
                    "step_number": 3,
                    "work": r"$|\mathbf{a}|^2=25+1+4=30,\quad \sqrt{30-\left(\tfrac{13}{3}\right)^2}=\dfrac{\sqrt{101}}{3}\approx3.35$",
                    "explanation": "The two components are at right angles, so Pythagoras gives the perpendicular part.",
                },
            ],
            "result": r"$$\text{Parallel component}=\tfrac{13}{3}\approx4.33$$" "\n"
                      r"$$\text{Perpendicular component}=\tfrac{\sqrt{101}}{3}\approx3.35$$",
        },
        {
            "prompt": (
                r"Find the area of the parallelogram with sides $\mathbf{a}=2\mathbf{i}+\mathbf{j}$ and "
                r"$\mathbf{b}=\mathbf{i}+3\mathbf{j}+2\mathbf{k}$."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$\mathbf{a}=\begin{pmatrix}2\\1\\0\end{pmatrix},\quad \mathbf{b}=\begin{pmatrix}1\\3\\2\end{pmatrix}$",
                    "explanation": r"Write both as columns. $\mathbf{a}$ has no $\mathbf{k}$, so its $z$ component is $0$.",
                },
                {
                    "step_number": 2,
                    "work": r"$\mathbf{a}\times\mathbf{b}=\begin{pmatrix}1(2)-0(3)\\0(1)-2(2)\\2(3)-1(1)\end{pmatrix}=\begin{pmatrix}2\\-4\\5\end{pmatrix}$",
                    "explanation": "Work out the cross product component by component.",
                },
                {
                    "step_number": 3,
                    "work": r"$|\mathbf{a}\times\mathbf{b}|=\sqrt{4+16+25}=\sqrt{45}=3\sqrt5$",
                    "explanation": "The parallelogram's area is the full magnitude (no half).",
                },
            ],
            "result": r"$$\text{Area}=3\sqrt5\approx6.71\text{ units}^2$$",
        },
    ],
    why_the_method_works=(
        r"The cosine rule on the triangle made by $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{a}-\mathbf{b}$ gives "
        r"$|\mathbf{a}-\mathbf{b}|^2=|\mathbf{a}|^2+|\mathbf{b}|^2-2|\mathbf{a}||\mathbf{b}|\cos\theta$. Expanding "
        r"the left side in components leaves $-2(a_1b_1+a_2b_2+a_3b_3)$, so "
        r"$a_1b_1+a_2b_2+a_3b_3=|\mathbf{a}||\mathbf{b}|\cos\theta$. For the cross product, a parallelogram's "
        r"area is base $\times$ height $=|\mathbf{a}|\times|\mathbf{b}|\sin\theta$, which is exactly "
        r"$|\mathbf{a}\times\mathbf{b}|$. Checking $(\mathbf{a}\times\mathbf{b})\cdot\mathbf{a}=0$ in components "
        r"shows the cross product is perpendicular to $\mathbf{a}$ (and likewise to $\mathbf{b}$)."
    ),
    common_mistakes=[
        r"Using $\vec{BA}$ instead of $\vec{AB}$ for the angle at $A$. Both vectors must point away from the "
        r"vertex, or you get $180^\circ-\theta$.",
        "Writing the scalar product as a vector. It is a single number.",
        r"Getting the middle component of $\mathbf{a}\times\mathbf{b}$ the wrong way round: it is "
        r"$a_3b_1-a_1b_3$.",
        r"Forgetting the $\tfrac12$ for a triangle's area, or adding it for a parallelogram.",
        r"Treating a missing $\mathbf{k}$ as nothing: $2\mathbf{i}+\mathbf{j}$ in 3D is "
        r"$\begin{pmatrix}2\\1\\0\end{pmatrix}$.",
    ],
    exam_tips=[
        "The scalar and vector product formulas, and the angle formula, are in the formula booklet. Know "
        "which one each part of the question needs.",
        "'Show that the vectors are perpendicular' means work out the scalar product and state that it is 0.",
        r"Check a cross product by dotting it with both original vectors: both answers should be $0$. For "
        r"the worked example, $(-14)(3)+(-10)(-2)+11(2)=0$.",
        "Give angles to 3 significant figures (or 1 decimal place in degrees) unless told otherwise.",
    ],
    calculator_guidance=(
        "On the TI-84 or TI-Nspire, enter vectors as 3×1 matrices or in the vector menu. dotP( and crossP( "
        "(TI-Nspire) or the dot/cross functions on the Casio give both products directly.\n"
        "norm( gives the magnitude, so cos⁻¹(dotP(a,b)/(norm(a)·norm(b))) gives the angle in one line."
    ),
    memory_trick=(
        "Dot gives a number and measures how much the vectors agree (cos). Cross gives a vector that "
        "points across, out of the plane, and its size is the area (sin)."
    ),
    quick_practice={
        "prompt": r"Find $|\mathbf{v}|$ and a unit vector in the direction of $\mathbf{v}=\begin{pmatrix}2\\-3\\6\end{pmatrix}$.",
        "answer": r"$$|\mathbf{v}|=7$$" "\n" r"$$\hat{\mathbf{v}}=\begin{pmatrix}2/7\\-3/7\\6/7\end{pmatrix}$$",
    },
    challenge_question={
        "prompt": (
            r"Let $\mathbf{a}=\mathbf{i}+\mathbf{j}$ and $\mathbf{b}=\mathbf{i}+\mathbf{k}$. Find the angle "
            r"between $\mathbf{a}$ and $\mathbf{b}$, and find a vector perpendicular to both."
        ),
        "answer": r"$$\theta=60^\circ$$" "\n" r"$$\mathbf{a}\times\mathbf{b}=\begin{pmatrix}1\\-1\\-1\end{pmatrix}$$",
    },
    verified=True,
    verification_notes=[
        "Recomputed with NumPy in tests/test_notes_content.py: AB.AC = 5, angle 76.24°, AB×AC = (-14,-10,11), "
        "area sqrt(417)/2 = 10.21; p = -2; unit vector (2,-1,2)/3; component 13/3 and sqrt(101)/3; "
        "(2,1,0)×(1,3,2) = (2,-4,5) with |.| = sqrt(45); |(2,-3,6)| = 7; angle((1,1,0),(1,0,1)) = 60° and "
        "the cross product (1,-1,-1).",
    ],
)
