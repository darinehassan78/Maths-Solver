"""Graph algorithms: Eulerian and Hamiltonian routes, minimum spanning trees
(Kruskal, Prim), the Chinese postman problem and travelling-salesman bounds
(IB AHL 3.16), added 2026-11-10 for IB Maths AI HL. Authored directly. Every
spanning tree, route length and bound is recomputed in
tests/test_notes_content.py (Kruskal, nearest neighbour, deleted vertex and a
brute-force optimum).
"""
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent

_CURRICULA_COVERING_THIS_TOPIC = [
    Curriculum.IB_AI_HL.value,
]

# The weighted graph used by the worked example, Prim and the Chinese postman.
_G_TABLE = (
    r"$$\begin{array}{c|ccccc} & A & B & C & D & E\\ \hline "
    r"A & - & 7 & 4 & - & -\\ B & 7 & - & 3 & 6 & 9\\ C & 4 & 3 & - & 8 & 5\\ "
    r"D & - & 6 & 8 & - & 2\\ E & - & 9 & 5 & 2 & -\end{array}$$"
)

# The complete distance table used for the travelling salesman bounds.
_TSP_TABLE = (
    r"$$\begin{array}{c|ccccc} & A & B & C & D & E\\ \hline "
    r"A & - & 8 & 5 & 9 & 10\\ B & 8 & - & 6 & 4 & 9\\ C & 5 & 6 & - & 8 & 7\\ "
    r"D & 9 & 4 & 8 & - & 5\\ E & 10 & 9 & 7 & 5 & -\end{array}$$"
)

GRAPH_ALGORITHMS = NoteContent(
    topic_title="Graph Algorithms: Spanning Trees, Chinese Postman & Travelling Salesman",
    topic="Further Mathematics",
    curriculum="IB Mathematics AI HL",
    level="HL",
    applicable_curricula=_CURRICULA_COVERING_THIS_TOPIC,
    difficulty="challenging",
    why_it_matters=(
        "These are the algorithms behind real network problems: the cheapest way to connect towns with "
        "cable (minimum spanning tree), the shortest route for a postman or a snow plough that must cover "
        "every street (Chinese postman), and the shortest tour of a delivery driver visiting every town "
        "(travelling salesman). Each one is a step-by-step procedure, so you can earn full marks by setting "
        "the steps out clearly."
    ),
    key_ideas=[
        "Eulerian circuit (uses every edge once and returns to the start): exists when the graph is "
        "connected and every vertex has even degree. Eulerian trail (every edge once, different start and "
        "end): exists when exactly two vertices have odd degree, and it starts at one and ends at the other.",
        "A Hamiltonian path visits every vertex exactly once; a Hamiltonian cycle also returns to the start. "
        "There is no simple degree test for these.",
        r"A minimum spanning tree (MST) connects all $n$ vertices using $n-1$ edges with the least total weight. "
        "Kruskal: take edges in order of weight, smallest first, skipping any that would make a cycle. "
        "Prim: start from one vertex and keep adding the cheapest edge that joins a new vertex to the tree.",
        "Chinese postman (cover every edge and return): if every vertex is even, the answer is the total "
        "weight. Otherwise pair up the odd vertices, add the shortest path between each pair, and choose the "
        "pairing with the smallest extra. With four odd vertices there are 3 pairings to compare.",
        "Travelling salesman (visit every vertex and return, as short as possible): the nearest neighbour "
        "algorithm gives an upper bound; the deleted vertex algorithm gives a lower bound. The best upper "
        "bound is the smallest one found, the best lower bound is the largest, and "
        r"$\text{lower}\le\text{optimal}\le\text{upper}$.",
        "Deleted vertex: remove one vertex, find the MST of what is left, then add the two shortest edges "
        "from the removed vertex.",
    ],
    formulas=[
        r"$$\text{An MST on }n\text{ vertices has }n-1\text{ edges}$$",
        r"$$\text{Postman route}=\text{total weight}+\text{repeated paths}$$",
        r"$$\text{Lower bound}\le\text{optimal tour}\le\text{upper bound}$$",
    ],
    visual_explanation=(
        "Draw the network with its weights. Highlight the edges of the minimum spanning tree as you add them, "
        "so you can see at a glance which new edge would close a cycle."
    ),
    graph=None,
    worked_example={
        "prompt": (
            r"A network has edges $AB=7$, $AC=4$, $BC=3$, $BD=6$, $CD=8$, $CE=5$, $DE=2$ and $BE=9$. Use "
            r"Kruskal's algorithm to find a minimum spanning tree and its total weight."
        ),
        "steps": [
            {
                "step_number": 1,
                "work": r"$DE\,2,\ BC\,3,\ AC\,4,\ CE\,5,\ BD\,6,\ AB\,7,\ CD\,8,\ BE\,9$",
                "explanation": "List every edge in order of weight, smallest first.",
            },
            {
                "step_number": 2,
                "work": r"$\text{Add }DE\ (2),\ BC\ (3),\ AC\ (4)$",
                "explanation": "None of these makes a cycle, so accept all three.",
            },
            {
                "step_number": 3,
                "work": r"$\text{Add }CE\ (5)$",
                "explanation": r"$CE$ joins the group $\{A,B,C\}$ to the group $\{D,E\}$, so it does not make a cycle.",
            },
            {
                "step_number": 4,
                "work": r"$4\text{ edges for }5\text{ vertices: stop}$",
                "explanation": r"A spanning tree on 5 vertices has $5-1=4$ edges. ($BD$ would have made the cycle $B\,C\,E\,D\,B$.)",
            },
            {
                "step_number": 5,
                "work": r"$2+3+4+5=14$",
                "explanation": "Add the weights of the chosen edges.",
            },
        ],
        "result": r"$$\text{MST: }DE,\ BC,\ AC,\ CE$$" "\n" r"$$\text{Total weight}=14$$",
    },
    extra_worked_examples=[
        {
            "prompt": r"The same network is given as a table. Use Prim's algorithm, starting at $A$." "\n" + _G_TABLE,
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$\text{From }\{A\}:\ AC\ (4)$",
                    "explanation": r"Look along row $A$: the cheapest edge is $AC=4$.",
                },
                {
                    "step_number": 2,
                    "work": r"$\text{From }\{A,C\}:\ CB\ (3)$",
                    "explanation": r"Look at rows $A$ and $C$ for the cheapest edge to a new vertex: $CB=3$.",
                },
                {
                    "step_number": 3,
                    "work": r"$\text{From }\{A,B,C\}:\ CE\ (5)$",
                    "explanation": r"The options are $CE=5$, $BD=6$, $CD=8$ and $BE=9$.",
                },
                {
                    "step_number": 4,
                    "work": r"$\text{From }\{A,B,C,E\}:\ ED\ (2)$",
                    "explanation": r"The only new vertex left is $D$, and $ED=2$ is the cheapest way in.",
                },
            ],
            "result": r"$$AC,\ CB,\ CE,\ ED:\ \text{total }14$$" "\n" r"$$\text{Same tree as Kruskal, found in a different order}$$",
        },
        {
            "prompt": (
                "For the same network, find the length of the shortest route that travels along every edge at least "
                r"once, starting and finishing at $A$ (the Chinese postman problem)."
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$\deg A=2,\ \deg B=4,\ \deg C=4,\ \deg D=3,\ \deg E=3$",
                    "explanation": r"Find every degree. The odd vertices are $D$ and $E$.",
                },
                {
                    "step_number": 2,
                    "work": r"$7+4+3+6+8+5+2+9=44$",
                    "explanation": "Add up the weight of every edge.",
                },
                {
                    "step_number": 3,
                    "work": r"$\text{Shortest }D\text{ to }E=DE=2$",
                    "explanation": "Repeat the shortest path between the two odd vertices, so every degree becomes even.",
                },
                {
                    "step_number": 4,
                    "work": r"$A\,B\,D\,E\,D\,C\,E\,B\,C\,A$",
                    "explanation": "One possible route: every edge once, and DE twice.",
                },
            ],
            "result": r"$$44+2=46$$",
        },
        {
            "prompt": (
                r"The table gives the distances (km) between five towns. Use the nearest neighbour algorithm from $A$ "
                r"to find an upper bound, and delete $A$ to find a lower bound, for the shortest tour." "\n" + _TSP_TABLE
            ),
            "steps": [
                {
                    "step_number": 1,
                    "work": r"$A\xrightarrow{5}C\xrightarrow{6}B\xrightarrow{4}D\xrightarrow{5}E\xrightarrow{10}A$",
                    "explanation": "Nearest neighbour: from each town go to the closest unvisited town, then return to A.",
                },
                {
                    "step_number": 2,
                    "work": r"$5+6+4+5+10=30$",
                    "explanation": "The tour length is an upper bound.",
                },
                {
                    "step_number": 3,
                    "work": r"$\text{MST of }B,C,D,E:\ BD\,4,\ DE\,5,\ BC\,6=15$",
                    "explanation": r"Delete $A$ and find a minimum spanning tree of the rest.",
                },
                {
                    "step_number": 4,
                    "work": r"$15+AC\,5+AB\,8=28$",
                    "explanation": r"Add the two shortest edges from $A$.",
                },
            ],
            "result": r"$$28\le\text{shortest tour}\le30$$" "\n" r"$$\text{(The true shortest tour is }29\text{.)}$$",
        },
    ],
    why_the_method_works=(
        "Kruskal and Prim are greedy, but greed is safe here: the cheapest edge across any split of the "
        "vertices into two groups always belongs to some minimum spanning tree, so choosing it never needs "
        "undoing. A Chinese postman route is an Eulerian circuit, which needs every degree even; each repeated "
        "path between two odd vertices adds 1 to both their degrees, fixing them as cheaply as possible. For "
        "the travelling salesman, any actual tour is at least as long as the best tour, so a nearest neighbour "
        "tour is an upper bound. Removing one vertex from the best tour leaves a path through the others, which "
        "is at least as long as their MST, plus two edges at the removed vertex, which are at least the two "
        "shortest. That makes the deleted vertex total a lower bound."
    ),
    common_mistakes=[
        "Adding an edge in Kruskal that closes a cycle. Check whether both ends are already joined in the tree.",
        r"Stopping too early or too late: an MST has exactly $n-1$ edges.",
        "In the Chinese postman problem, adding the direct edge between odd vertices when a shorter route "
        "through another vertex exists. Always use the shortest path.",
        "With four odd vertices, checking only one pairing. Compare all three.",
        "Calling a nearest neighbour tour the optimal tour. It only gives an upper bound.",
        "In the deleted vertex method, including the deleted vertex in the MST, or adding only its single "
        "shortest edge instead of the two shortest.",
    ],
    exam_tips=[
        "Write the edges in the order you add them, with their weights. The method marks are for the order, "
        "not just the final tree.",
        "For Prim on a table, state which row you looked at each step, or cross out columns as vertices join.",
        "In a Chinese postman answer, state the odd vertices, the pairing(s), the repeated edges and the "
        "total. If asked for a route, write one out.",
        "For travelling salesman bounds, give the final answer as an interval, e.g. 28 ≤ L ≤ 30.",
        "If a question says 'classical' travelling salesman, each vertex is visited exactly once. In the "
        "'practical' problem, vertices may be revisited; first convert to a table of least distances.",
    ],
    calculator_guidance=(
        "These algorithms are done by hand: the GDC has no built-in MST or route tools. Use it only to add up "
        "weights and to check your degree sums."
    ),
    memory_trick=(
        "'Kruskal picks the cheapest edge anywhere; Prim grows from where it is.' For the salesman: "
        "'neighbour goes up (upper bound), delete goes down (lower bound).'"
    ),
    quick_practice={
        "prompt": (
            "A connected graph has vertices with degrees 2, 4, 3, 3 and 2. Does it have an Eulerian circuit, an "
            "Eulerian trail, or neither?"
        ),
        "answer": r"$$\text{An Eulerian trail (exactly two odd vertices), starting at one odd vertex and ending at the other}$$",
    },
    challenge_question={
        "prompt": (
            r"The complete graph on $A,B,C,D$ has weights $AB=5$, $AC=7$, $AD=3$, $BC=4$, $BD=6$, $CD=6$. Find the "
            "length of the shortest Chinese postman route."
        ),
        "answer": (
            r"$$\text{All four vertices are odd. Pairings: }AB+CD=11,\ AC+BD=13,\ AD+BC=7$$" "\n"
            r"$$31+7=38$$"
        ),
    },
    verified=True,
    verification_notes=[
        "Recomputed in tests/test_notes_content.py: Kruskal on the 8-edge network gives DE, BC, AC, CE "
        "(weight 14) and Prim from A gives the same tree; odd vertices D, E; total weight 44, postman 46, and "
        "the listed route uses every edge with DE twice; nearest neighbour from A gives 30, deleted vertex A "
        "gives 28, and brute force gives the optimum 29; degrees 2,4,3,3,2 have two odd vertices; the K4 "
        "postman pairings are 11, 13, 7, so 31 + 7 = 38.",
    ],
)
