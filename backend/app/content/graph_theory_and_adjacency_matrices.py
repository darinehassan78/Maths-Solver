"""Graph theory: vocabulary, adjacency matrices, counting walks and random-walk
transition matrices (IB AHL 3.14-3.15), added 2026-11-10 for IB Maths AI HL.
Authored directly. Every matrix power, walk count and steady state is
recomputed with NumPy in tests/test_notes_content.py.
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AI_HL.value,
]

_ADJ = r"\begin{pmatrix}0&1&1&0\\1&0&1&1\\1&1&0&1\\0&1&1&0\end{pmatrix}"

GRAPH_THEORY_AND_ADJACENCY_MATRICES = NoteContent(
    topic_title="Graph Theory & Adjacency Matrices",
    topic="Further Mathematics",
    curriculum="IB Mathematics AI HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="standard",
    why_it_matters=(
        "Graph theory models anything made of connections: roads between towns, links between web pages, "
        "friendships in a network. In AI HL you need the vocabulary, the adjacency matrix and its powers "
        "(to count routes), and transition matrices (to model random movement around a network, the idea "
        "behind Google's PageRank)."
    ),
    key_ideas=[
        "A graph is a set of vertices (nodes) joined by edges. The degree of a vertex is the number of edges "
        "meeting it. A loop adds 2 to the degree.",
        "A simple graph has no loops and no multiple edges. A complete graph $K_n$ joins every pair of its $n$ "
        r"vertices, so it has $\tfrac{n(n-1)}{2}$ edges.",
        "A connected graph has a route between every pair of vertices. A directed graph has one-way edges "
        "(arcs); it is strongly connected if you can get from every vertex to every other following the arrows. "
        "A weighted graph has a number (distance, cost, time) on each edge.",
        "Routes: a walk is any sequence of edges; a trail repeats no edge; a path repeats no vertex; a circuit "
        "is a closed trail; a cycle is a closed path. A tree is a connected graph with no cycles, and a tree "
        "with $n$ vertices has $n-1$ edges.",
        "Handshaking lemma: the sum of the degrees is twice the number of edges, so the number of odd-degree "
        "vertices is always even.",
        r"The adjacency matrix $A$ has entry $a_{ij}$ = the number of edges from vertex $i$ to vertex $j$. The "
        r"entry in row $i$, column $j$ of $A^k$ is the number of walks of length $k$ from $i$ to $j$.",
        "In a random walk, a transition matrix $T$ gives the probability of moving from each vertex (column) "
        r"to each vertex (row), so every column adds up to 1. After $n$ steps the distribution is $T^n\mathbf{s}_0$, "
        r"and the steady state $\mathbf{s}$ satisfies $T\mathbf{s}=\mathbf{s}$.",
    ],
    formulas=[
        r"$$\sum\deg(v)=2\times\text{number of edges}$$",
        r"$$\text{Edges of }K_n=\dfrac{n(n-1)}{2}$$",
        r"$$(A^k)_{ij}=\text{number of walks of length }k\text{ from }i\text{ to }j$$",
        r"$$\mathbf{s}_n=T^n\mathbf{s}_0,\qquad T\mathbf{s}=\mathbf{s}$$",
    ],
    visual_explanation=(
        "Draw the vertices as dots and the edges as lines. The degree of a vertex is the number of lines "
        "that meet it."
    ),
    graph=None,
    worked_example={
        "prompt": (
            r"A graph has vertices $A,B,C,D$ and edges $AB$, $AC$, $BC$, $BD$, $CD$. Write down its adjacency "
            r"matrix, check the handshaking lemma, and find the number of walks of length 3 from $A$ to $B$."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": r"$A=" + _ADJ + r"$",
                "explanation": "Rows and columns in the order A, B, C, D. Put a 1 where two vertices share an edge. "
                "The matrix is symmetric because the edges are undirected.",
            },
            {
                "step_number": 2,
                "work": r"$\deg A=2,\ \deg B=3,\ \deg C=3,\ \deg D=2;\quad 2+3+3+2=10=2\times5$",
                "explanation": "Each row sum is a degree. The total is twice the 5 edges.",
            },
            {
                "step_number": 3,
                "work": r"$A^3=\begin{pmatrix}2&5&5&2\\5&4&5&5\\5&5&4&5\\2&5&5&2\end{pmatrix}$",
                "explanation": "Use the GDC to cube the matrix.",
            },
            {
                "step_number": 4,
                "work": r"$(A^3)_{AB}=5$",
                "explanation": "Read row A, column B.",
            },
            {
                "step_number": 5,
                "work": r"$ABAB,\ ACAB,\ ABCB,\ ABDB,\ ACDB$",
                "explanation": "Listing them confirms the count. A walk may reuse vertices and edges.",
            },
        ],
        "result": r"$$A=" + _ADJ + r"$$" "\n" r"$$5\text{ walks of length 3 from }A\text{ to }B$$",
    },
    extra_worked_examples=[
        {
            "prompt": (
                "A simple graph has 5 vertices with degrees 1, 2, 2, 3 and 4. How many edges does it have? "
                "Could a graph have 5 vertices that all have degree 3?"
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$1+2+2+3+4=12,\quad 12\div2=6$",
                    "explanation": "Handshaking lemma: the degree sum is twice the number of edges.",
                },
                {
                    "step_number": 2,
                    "work": r"$5\times3=15$",
                    "explanation": "Five vertices of degree 3 would give a degree sum of 15.",
                },
                {
                    "step_number": 3,
                    "work": r"$15\text{ is odd}$",
                    "explanation": "A degree sum must be even, so this graph is impossible.",
                },
            ],
            "result": r"$$6\text{ edges; no, a degree sum of 15 is impossible}$$",
        },
        {
            "prompt": (
                r"For the graph in the worked example, find the number of walks of length at most 3 from $A$ to $D$."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$A^2=\begin{pmatrix}2&1&1&2\\1&3&2&1\\1&2&3&1\\2&1&1&2\end{pmatrix}$",
                    "explanation": r"Walks of length 2 come from $A^2$.",
                },
                {
                    "step_number": 2,
                    "work": r"$(A)_{AD}+(A^2)_{AD}+(A^3)_{AD}=0+2+2$",
                    "explanation": "Add the walks of length 1, 2 and 3.",
                },
            ],
            "result": r"$$4\text{ walks}$$",
        },
        {
            "prompt": (
                r"A visitor moves around the same graph at random: from each vertex they choose one of its "
                r"neighbours with equal probability. Write down the transition matrix, find the probability that "
                r"a visitor starting at $A$ is at $D$ after 2 moves, and find the steady state."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$T=\begin{pmatrix}0&\frac13&\frac13&0\\\frac12&0&\frac13&\frac12\\\frac12&\frac13&0&\frac12\\0&\frac13&\frac13&0\end{pmatrix}$",
                    "explanation": r"Column $A$: $A$ has 2 neighbours ($B$, $C$), each with probability $\frac12$. "
                    r"Each column adds up to 1.",
                },
                {
                    "step_number": 2,
                    "work": r"$T^2\begin{pmatrix}1\\0\\0\\0\end{pmatrix}=\begin{pmatrix}1/3\\1/6\\1/6\\1/3\end{pmatrix}$",
                    "explanation": r"Start with all the probability at $A$ and apply $T$ twice.",
                },
                {
                    "step_number": 3,
                    "work": r"$P(D)=\tfrac12\cdot\tfrac13+\tfrac12\cdot\tfrac13=\tfrac13$",
                    "explanation": r"Check by hand: $A\to B\to D$ or $A\to C\to D$.",
                },
                {
                    "step_number": 4,
                    "work": r"$T^{50}\mathbf{s}_0\approx\begin{pmatrix}0.2\\0.3\\0.3\\0.2\end{pmatrix}$",
                    "explanation": "Raise T to a high power on the GDC (or solve Ts = s with the entries adding to 1).",
                },
            ],
            "result": r"$$P(\text{at }D\text{ after 2 moves})=\tfrac13$$" "\n"
                      r"$$\mathbf{s}=\begin{pmatrix}0.2\\0.3\\0.3\\0.2\end{pmatrix}$$",
        },
    ],
    why_the_method_works=(
        r"A walk of length 2 from $i$ to $j$ goes $i\to k\to j$ for some middle vertex $k$. The number of ways is "
        r"$a_{ik}a_{kj}$, and adding over every $k$ gives $\sum_k a_{ik}a_{kj}$, which is exactly the $(i,j)$ entry "
        r"of $A^2$. Each further multiplication by $A$ adds one more step, so $A^k$ counts walks of length $k$. "
        r"The handshaking lemma holds because every edge has two ends, and each end adds 1 to some vertex's degree. "
        r"For a random walk on an undirected graph, the steady state is proportional to the degrees: here "
        r"$\tfrac{(2,3,3,2)}{10}$, because busier vertices are visited more often."
    ),
    common_mistakes=[
        "Counting a loop as adding 1 to the degree. It adds 2, and it goes on the diagonal of the adjacency matrix.",
        r"Reading $A^3$ when the question asks for walks of length at most 3. That needs $A+A^2+A^3$.",
        "Mixing up path and walk. A walk can revisit vertices; a path cannot.",
        "Writing a transition matrix with rows adding to 1 and then multiplying by a column vector. In the "
        "column convention, each column (the 'from' vertex) must add to 1.",
        "For a directed graph, making the adjacency matrix symmetric. An arc from A to B is only counted in "
        "row A, column B.",
    ],
    exam_tips=[
        "Label the rows and columns of every matrix you write, in the order the question uses.",
        "Use the GDC for matrix powers. Show the matrix you entered, then quote the entry you need.",
        "For a steady state, show either a high power of T or the equations Ts = s with the probabilities adding to 1.",
        "Learn the five route words (walk, trail, path, circuit, cycle). Questions often hinge on which one is asked for.",
    ],
    calculator_guidance=(
        "Enter the adjacency matrix in the matrix editor (TI: [A], Casio: Mat A). [A]^3 gives the walks of "
        "length 3; [A]+[A]^2+[A]^3 gives walks of length at most 3.\n"
        "For the steady state, compute [T]^50 × the starting column vector, and check that a higher power gives "
        "the same answer."
    ),
    memory_trick=(
        "'Power = steps.' The power of the adjacency matrix is the number of steps in the walk."
    ),
    quick_practice={
        "prompt": r"How many edges does the complete graph $K_6$ have, and what is the degree of each vertex?",
        "answer": r"$$15\text{ edges}$$" "\n" r"$$\text{each vertex has degree }5$$",
    },
    challenge_question={
        "prompt": (
            r"Using the adjacency matrix of the complete graph $K_3$, find the number of closed walks of length 4 "
            r"that start and end at the same vertex."
        ),
        "answer": r"$$(A^4)_{11}=6$$",
    },
    verified=True,
    verification_notes=[
        "Recomputed with NumPy in tests/test_notes_content.py: A^2 and A^3 for the 4-vertex graph, "
        "(A^3)_AB = 5 (and the 5 listed walks), (A+A^2+A^3)_AD = 4, degree sum 10; degrees 1,2,2,3,4 give 6 "
        "edges; T^2 from A gives (1/3,1/6,1/6,1/3); the steady state is (0.2,0.3,0.3,0.2); K6 has 15 edges; "
        "(A^4)_11 = 6 for K3.",
    ],
)
