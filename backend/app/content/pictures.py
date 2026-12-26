""""Picture it" diagrams for the finished notes library (app/content/*.py).

Each entry gives a page's diagrams (inputs only: note_diagrams.py computes
every drawn number, and refuses a picture that isn't to scale) and the
explanation text printed under them, rewritten to describe exactly what is
drawn. `with_pictures` applies them when the library is loaded, so the topic
files themselves keep their original, hand-verified content.

Pages not listed here already have their own picture (the area-model grid on
Expanding & Factorising, the three-panel Pascal diagram on the Binomial
Theorem). tests/test_pictures.py checks every page has a picture and that
each diagram builds.
"""
from __future__ import annotations

import math

from app.schemas.notes import NoteContent
from app.services.note_diagrams import build_note_diagrams


def _rect(name: str, x0: float, y0: float, x1: float, y1: float, colour: str = "ink") -> tuple[list[dict], list[dict]]:
    """Points and segments outlining an axis-aligned rectangle."""
    corners = [(f"{name}1", x0, y0), (f"{name}2", x1, y0), (f"{name}3", x1, y1), (f"{name}4", x0, y1)]
    points = [{"name": n, "x": x, "y": y, "label": "", "dot": False} for n, x, y in corners]
    segments = [
        {"start": corners[i][0], "end": corners[(i + 1) % 4][0], "colour": colour} for i in range(4)
    ]
    return points, segments


def _iterates(g, x0: float, n: int) -> list[float]:
    xs = [x0]
    for _ in range(n):
        xs.append(g(xs[-1]))
    return xs


# ----- numbers computed once, used in both the diagrams and the text -----

_CUBE = _iterates(lambda x: (x + 1) ** (1 / 3), 1.5, 3)  # iterative methods
_PMT = 15000 * 0.005 / (1 - 1.005 ** -60)  # financial maths monthly payment
_A_CIRCLE = {d: (5 * math.cos(math.radians(d)), 5 * math.sin(math.radians(d))) for d in (205, 335, 90)}
_D = 6 * 0.5 * math.cos(math.radians(45))  # cabinet-projection depth offset for a 6 cm edge


def _staircase() -> list[dict]:
    """Cobweb staircase for x_{n+1} = cube root(x_n + 1) from x0 = 1.5."""
    lines = []
    for a, b in zip(_CUBE, _CUBE[1:]):
        lines.append({"x1": a, "y1": a, "x2": a, "y2": b, "colour": "magenta", "arrow": True})
        lines.append({"x1": a, "y1": b, "x2": b, "y2": b, "colour": "magenta", "arrow": True})
    return lines


def _number_sets() -> dict:
    pts, segs = [], []
    for name, box, colour in (
        ("R", (0, 0, 13, 7.6), "ink"),
        ("Q", (0.4, 0.4, 8.8, 6.6), "purple"),
        ("Z", (0.8, 0.8, 6.2, 5.6), "blue"),
        ("N", (1.2, 1.2, 3.6, 4.6), "green"),
    ):
        p, s = _rect(name, *box, colour=colour)
        pts += p
        segs += s
    texts = [
        {"x": 0.9, "y": 7.1, "text": "ℝ real", "colour": "ink"},
        {"x": 1.45, "y": 6.15, "text": "ℚ rational", "colour": "purple"},
        {"x": 1.75, "y": 5.15, "text": "ℤ integers", "colour": "blue"},
        {"x": 2.4, "y": 4.1, "text": "ℕ natural", "colour": "green"},
        {"x": 2.4, "y": 2.6, "text": "1, 2, 3", "colour": "ink"},
        {"x": 4.9, "y": 2.6, "text": "−4, 0", "colour": "ink"},
        {"x": 7.5, "y": 2.6, "text": "½, −0.75", "colour": "ink"},
        {"x": 10.9, "y": 4.4, "text": "irrational", "colour": "orange"},
        {"x": 10.9, "y": 2.6, "text": "√2, π", "colour": "ink"},
    ]
    return {"kind": "geometry", "title": "Number sets nest inside each other", "points": pts, "segments": segs, "texts": texts}


def _odd_sum_dots() -> dict:
    """2n + 1 (blue) and 2n + 3 (pink) for n = 3 fill a 4 by 4 square: 4(n + 1)."""
    blue = [(x, 3) for x in range(4)] + [(x, 2) for x in range(3)]
    pink = [(3, 2)] + [(x, 1) for x in range(4)] + [(x, 0) for x in range(4)]
    dots = [{"name": f"b{i}", "x": x, "y": y, "label": "", "colour": "blue", "size": 2.6} for i, (x, y) in enumerate(blue)]
    dots += [{"name": f"p{i}", "x": x, "y": y, "label": "", "colour": "pink", "size": 2.6} for i, (x, y) in enumerate(pink)]
    texts = [
        {"x": 6.4, "y": 2.8, "text": "2n + 1 = 7", "colour": "blue"},
        {"x": 6.4, "y": 1.6, "text": "2n + 3 = 9", "colour": "pink"},
        {"x": 6.4, "y": 0.4, "text": "4 rows of n + 1", "colour": "ink"},
    ]
    frame = [
        {"name": "F1", "x": -0.6, "y": -0.6, "label": "", "dot": False},
        {"name": "F2", "x": 8.4, "y": 3.6, "label": "", "dot": False},
    ]
    return {"kind": "geometry", "title": "Two consecutive odd numbers (n = 3) make a 4 by 4 square",
            "points": frame + dots, "texts": texts}


def _induction_staircase() -> dict:
    n = 4
    pts = [{"name": f"P{x}_{y}", "x": x, "y": y, "label": "", "dot": False} for x in range(n + 1) for y in range(n + 2)]
    segs = [{"start": f"P{x}_0", "end": f"P{x}_{n + 1}", "colour": "slate"} for x in range(n + 1)]
    segs += [{"start": f"P0_{y}", "end": f"P{n}_{y}", "colour": "slate"} for y in range(n + 2)]
    stair = ["P0_0", "P4_0", "P4_4", "P3_4", "P3_3", "P2_3", "P2_2", "P1_2", "P1_1", "P0_1"]
    rest = ["P0_1", "P1_1", "P1_2", "P2_2", "P2_3", "P3_3", "P3_4", "P4_4", "P4_5", "P0_5"]
    texts = [
        {"x": 7.2, "y": 3.6, "text": "1 + 2 + 3 + 4 = 10", "colour": "blue"},
        {"x": 7.2, "y": 2.5, "text": "the other half = 10", "colour": "pink"},
        {"x": 7.2, "y": 1.4, "text": "4 × 5 ÷ 2 = 10", "colour": "ink"},
    ]
    return {
        "kind": "geometry",
        "title": "Why 1 + 2 + … + n = n(n + 1)/2 (here n = 4)",
        "points": pts + [{"name": "R", "x": 9.6, "y": 0, "label": "", "dot": False}],
        "segments": segs,
        "polygons": [{"points": stair, "colour": "blue"}, {"points": rest, "colour": "pink"}],
        "texts": texts,
    }


def _cuboid() -> dict:
    d = _D
    P = {
        "A": (0, 0), "B": (8, 0), "C": (8, 5), "D": (0, 5),
        "E": (d, d), "F": (8 + d, d), "G": (8 + d, 5 + d), "H": (d, 5 + d),
    }
    pts = [{"name": k, "x": x, "y": y, "label": k if k in "ABFG" else "", "dot": k in "AG"} for k, (x, y) in P.items()]
    seg = lambda a, b, **kw: {"start": a, "end": b, **kw}  # noqa: E731
    segments = [
        seg("A", "B", label="length 8 cm"), seg("B", "C"), seg("C", "D"), seg("D", "A"),
        seg("B", "F", label="width 6 cm"), seg("C", "G"), seg("D", "H"), seg("F", "G", label="height 5 cm"),
        seg("G", "H"),
        seg("A", "E", style="dashed", colour="slate"), seg("E", "F", style="dashed", colour="slate"),
        seg("E", "H", style="dashed", colour="slate"),
        seg("A", "F", style="thick", colour="pink", label="base diagonal 10 cm"),
        seg("A", "G", style="thick", colour="purple", label="space diagonal ≈ 11.2 cm"),
    ]
    return {"kind": "geometry", "title": "Cuboid 8 cm × 6 cm × 5 cm (depth drawn at half scale)", "points": pts, "segments": segments}


PICTURES: dict[str, dict] = {
    # ------------------------------------------------------------- quadratics
    "completing-the-square": {
        "visual_explanation": (
            "The graph is $y=x^2+6x+5$, which completes the square to $y=(x+3)^2-4$. Its lowest point "
            "is the vertex $(-3,-4)$, exactly the $(h,k)$ you read straight from the completed square. "
            "The dashed orange line $x=-3$ is the axis of symmetry: the roots $x=-5$ and $x=-1$ sit 2 "
            "units either side of it, and the curve crosses the $y$-axis at $(0,5)$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$y=x^2+6x+5=(x+3)^2-4$",
            "functions": [{"expression": "x**2 + 6*x + 5", "label": "y = x² + 6x + 5"}],
            "x_min": -7, "x_max": 1.5, "y_min": -5, "y_max": 9,
            "overlay_lines": [{"x1": -3, "y1": -5, "x2": -3, "y2": 9, "dashed": True, "colour": "orange", "label": "x = −3"}],
        }],
    },
    "quadratic-formula-and-discriminant": {
        "visual_explanation": (
            "The three small graphs show the same parabola $y=x^2-2x+c$ lifted up step by step. With "
            "$c=-3$, $\\Delta=16>0$ and the curve crosses the $x$-axis twice, at $(-1,0)$ and $(3,0)$. With "
            "$c=1$, $\\Delta=0$ and the vertex just touches the axis at $(1,0)$, a repeated root. With $c=3$, "
            "$\\Delta=-8<0$ and the whole curve floats above the axis, so there are no real roots."
        ),
        "diagrams": [{
            "kind": "function_grid", "title": "Same shape, three discriminants",
            "panels": [
                {"kind": "function_graph", "title": "$\\Delta>0$: two roots", "functions": [{"expression": "x**2 - 2*x - 3"}],
                 "x_min": -2.5, "x_max": 4.5, "y_min": -5, "y_max": 8},
                {"kind": "function_graph", "title": "$\\Delta=0$: one repeated root", "functions": [{"expression": "x**2 - 2*x + 1"}],
                 "x_min": -2.5, "x_max": 4.5, "y_min": -5, "y_max": 8},
                {"kind": "function_graph", "title": "$\\Delta<0$: no real roots", "functions": [{"expression": "x**2 - 2*x + 3"}],
                 "x_min": -2.5, "x_max": 4.5, "y_min": -5, "y_max": 8},
            ],
        }],
    },
    "sketching-quadratic-graphs": {
        "visual_explanation": (
            "This is the sketch for the worked example, $y=x^2-2x-3$. It shows the $y$-intercept $(0,-3)$, "
            "the roots $(-1,0)$ and $(3,0)$, and the vertex $(1,-4)$, halfway between the roots. The dashed "
            "orange line $x=1$ is the mirror line: each half of the curve is a reflection of the other."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$y=x^2-2x-3$",
            "functions": [{"expression": "x**2 - 2*x - 3", "label": "y = x² − 2x − 3"}],
            "x_min": -3, "x_max": 5, "y_min": -5, "y_max": 7,
            "overlay_lines": [{"x1": 1, "y1": -5, "x2": 1, "y2": 7, "dashed": True, "colour": "orange", "label": "x = 1"}],
        }],
    },
    # -------------------------------------------------------------- algebra
    "composite-and-inverse-functions": {
        "visual_explanation": (
            "The flowchart runs the worked example: $x$ goes into $g$ first, and $g$'s output goes into $f$, "
            "giving $fg(x)=2x^2+1$. The graph shows $f(x)=2x+3$ and its inverse $f^{-1}(x)=\\frac{x-3}{2}$ "
            "with the dashed line $y=x$ between them. The inverse is the reflection of $f$ in $y=x$: the "
            "point $(1,5)$ on $f$ becomes $(5,1)$ on $f^{-1}$, and the two lines meet on $y=x$ at $(-3,-3)$."
        ),
        "diagrams": [
            {"kind": "flowchart", "title": "Building $fg(x)$: do $g$ first, then $f$",
             "steps": ["Input $x$", "$g$: square it, then subtract 1 $\\Rightarrow x^2-1$",
                       "$f$: double it, then add 3 $\\Rightarrow 2(x^2-1)+3$", "Output $fg(x)=2x^2+1$"]},
            {"kind": "function_graph", "title": "$f$ and $f^{-1}$ are reflections in $y=x$",
             "functions": [{"expression": "2*x + 3", "label": "f(x) = 2x + 3"},
                           {"expression": "(x - 3)/2", "label": "f⁻¹(x) = (x − 3)/2"},
                           {"expression": "x", "label": "y = x", "dashed": True}],
             "x_min": -6, "x_max": 7, "y_min": -6, "y_max": 7, "features": [],
             "marked_points": [{"x": 1, "y": 5, "label": "(1, 5)"}, {"x": 5, "y": 1, "label": "(5, 1)"},
                               {"x": -3, "y": -3, "label": "(−3, −3)"}]},
        ],
    },
    "indices-and-surds": {
        "visual_explanation": (
            "The right-angled triangle has two sides of length 1, so by Pythagoras its longest side is "
            "exactly $\\sqrt2$: a length you can draw perfectly but can never write as a fraction. On the "
            "number line, $\\sqrt2$, $\\sqrt3$ and $\\sqrt5$ land between the whole numbers, at about 1.41, "
            "1.73 and 2.24, while $\\sqrt4=2$ lands exactly on a whole number."
        ),
        "diagrams": [
            {"kind": "triangle", "title": "A length of exactly $\\sqrt2$", "vertices": ["A", "B", "C"],
             "side_lengths": {"AB": 1, "BC": 1}, "angle_sizes": {"B": 90},
             "side_labels": {"AB": "1", "BC": "1", "CA": "√2"}, "side_colours": {"CA": "magenta"}},
            {"kind": "number_line", "title": "Surds sit between the whole numbers",
             "line_points": [{"value": "sqrt(2)", "label": "√2"}, {"value": "sqrt(3)", "label": "√3"},
                             {"value": "sqrt(4)", "label": "√4 = 2"}, {"value": "sqrt(5)", "label": "√5"}]},
        ],
    },
    "simultaneous-equations": {
        "visual_explanation": (
            "Each equation is a straight line: $3x+2y=15$ slopes down and $x-2y=5$ slopes up. They cross at "
            "exactly one point, $(5,0)$, so $x=5$, $y=0$ is the only pair that makes both equations true. "
            "Parallel lines would never cross (no solution)."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Where the two lines cross is the solution",
            "functions": [{"expression": "(15 - 3*x)/2", "label": "3x + 2y = 15"},
                          {"expression": "(x - 5)/2", "label": "x − 2y = 5"}],
            "x_min": -1, "x_max": 8, "y_min": -4, "y_max": 8, "show_intersections": True,
        }],
    },
    "inequalities": {
        "visual_explanation": (
            "The parabola $y=x^2-2x-8$ crosses the $x$-axis at $x=-2$ and $x=4$. The shaded part between "
            "those roots is where the curve is on or below the axis, so $x^2-2x-8\\le0$ there. The number "
            "line shows the same answer, $-2\\le x\\le4$, with filled dots because both end values are "
            "included."
        ),
        "diagrams": [
            {"kind": "function_graph", "title": "$x^2-2x-8\\le0$ where the curve is on or below the axis",
             "functions": [{"expression": "x**2 - 2*x - 8", "label": "y = x² − 2x − 8"}],
             "x_min": -4, "x_max": 6, "y_min": -10, "y_max": 9,
             "shade": [{"curve": 0, "side": "to_axis", "x_from": -2, "x_to": 4}]},
            {"kind": "number_line", "title": "$-2\\le x\\le4$",
             "intervals": [{"start": "-2", "end": "4", "include_start": True, "include_end": True, "label": "−2 ≤ x ≤ 4"}]},
        ],
    },
    "algebraic-fractions": {
        "visual_explanation": (
            "The graph shows the original fraction $\\frac{5x-3}{(x-3)(x+1)}$ together with its two partial "
            "fractions $\\frac{3}{x-3}$ and $\\frac{2}{x+1}$. The original has two vertical asymptotes, "
            "$x=3$ and $x=-1$; each partial fraction carries just one of them. At every $x$, the heights of "
            "the two partial fractions add up to the height of the original curve."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "One fraction = the sum of two simpler ones",
            "functions": [{"expression": "(5*x - 3)/((x - 3)*(x + 1))", "label": "original"},
                          {"expression": "3/(x - 3)", "label": "3/(x − 3)", "dashed": True},
                          {"expression": "2/(x + 1)", "label": "2/(x + 1)", "dashed": True}],
            "x_min": -5, "x_max": 7, "y_min": -8, "y_max": 8, "features": ["asymptotes"],
        }],
    },
    "polynomial-division": {
        "visual_explanation": (
            "The curve is $y=P(x)=2x^3-5x^2-4x+6$. The marked point $(3,3)$ shows the Remainder Theorem: "
            "the height of the curve at $x=3$ is $P(3)=3$, which is exactly the remainder when $P(x)$ is "
            "divided by $(x-3)$. Wherever the curve crosses the $x$-axis, $P(a)=0$, and that is when "
            "$(x-a)$ is a factor (the Factor Theorem)."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$P(3)$ is the remainder on division by $(x-3)$",
            "functions": [{"expression": "2*x**3 - 5*x**2 - 4*x + 6", "label": "y = P(x)"}],
            "x_min": -2, "x_max": 4, "y_min": -12, "y_max": 12,
            "marked_points": [{"x": 3, "y": 3, "label": "P(3) = 3"}],
        }],
    },
    "modulus-function": {
        "visual_explanation": (
            "The dashed line is $y=2x-1$. Taking the modulus reflects the part below the $x$-axis (where "
            "$x<0.5$) up above it, giving the solid V-shape $y=|2x-1|$. Its corner sits on the $x$-axis at "
            "$(0.5,0)$, where the original line crossed zero, and the graph meets the $y$-axis at $(0,1)$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$y=|2x-1|$ reflects the negative part upwards",
            # sqrt((2x-1)^2) is |2x - 1|; the graph builder can't differentiate Abs
            "functions": [{"expression": "sqrt((2*x - 1)**2)", "label": "y = |2x − 1|"},
                          {"expression": "2*x - 1", "label": "y = 2x − 1", "dashed": True}],
            "x_min": -2, "x_max": 3, "y_min": -4, "y_max": 5,
        }],
    },
    "binomial-expansion": {
        "visual_explanation": (
            "The graph shows the true curve $y=(1+x)^{-1/2}$ with two truncated expansions: the straight "
            "line $1-\\frac12x$ and the parabola $1-\\frac12x+\\frac38x^2$. Near $x=0$ both hug the true "
            "curve closely, and the parabola stays close for longer. Beyond the dashed line $x=1$, the edge "
            "of the validity range $|x|<1$, they drift away from the curve."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Truncated series approximate the curve only for $|x|<1$",
            "functions": [{"expression": "(1 + x)**(-1/2)", "label": "(1 + x)^(−1/2)"},
                          {"expression": "1 - x/2", "label": "two terms", "dashed": True},
                          {"expression": "1 - x/2 + 3*x**2/8", "label": "three terms", "dashed": True}],
            "x_min": -0.9, "x_max": 2.5, "y_min": -0.5, "y_max": 3.5, "features": [],
            "marked_points": [{"x": 0, "y": 1, "label": "(0, 1)"}],
            "overlay_lines": [{"x1": 1, "y1": -0.5, "x2": 1, "y2": 3.5, "dashed": True, "colour": "orange", "label": "x = 1"}],
        }],
    },
    "arithmetic-sequences": {
        "visual_explanation": (
            "Plotting term number $n$ against the term $u_n$ for $5,11,17,23,\\ldots$ puts every point on "
            "one straight line, $u_n=6n-1$. Its gradient, 6, is the common difference: each step of 1 to the "
            "right climbs exactly 6."
        ),
        "diagrams": [{
            "kind": "scatter", "title": "$u_n=6n-1$ lies on a straight line",
            "xy": [[n, 6 * n - 1] for n in range(1, 9)], "regression": True,
            "x_label": "term number n", "y_label": "term uₙ",
        }],
    },
    "geometric-sequences": {
        "visual_explanation": (
            "Plotting the terms of $3,6,12,\\ldots$ against $n$ shows exponential growth: each point is twice "
            "as high as the one before, so the points curve upwards ever more steeply, from $u_1=3$ to "
            "$u_8=384$. The gaps between neighbouring points keep doubling too."
        ),
        "diagrams": [{
            "kind": "scatter", "title": "$u_n=3\\times2^{n-1}$ grows faster and faster",
            "xy": [[n, 3 * 2 ** (n - 1)] for n in range(1, 9)], "connect": True,
            "x_label": "term number n", "y_label": "term uₙ",
        }],
    },
    "standard-form": {
        "visual_explanation": (
            "In $a\\times10^n$, $a$ must sit in the bar: 1 is allowed, 10 is not. 1.28 and 3.2 are fine; "
            "12.8 is too big."
        ),
        "diagrams": [{
            "kind": "number_line", "title": "The allowed values of $a$: $1\\le a<10$",
            "intervals": [{"start": "1", "end": "10", "include_start": True, "include_end": False, "label": "1 ≤ a < 10"}],
            "line_points": [{"value": "1.28", "label": "1.28"}, {"value": "3.2", "label": "3.2"},
                            {"value": "12.8", "label": "12.8 (too big)", "open": True}],
        }],
    },
    "rearranging-formulae": {
        "visual_explanation": (
            "The first flowchart builds $y$ from $x$: multiply by 3, add 2, divide by 5. The second runs it "
            "backwards from $y$, undoing each step with the opposite operation in the opposite order: "
            "multiply by 5, subtract 2, divide by 3, giving $x=\\frac{5y-2}{3}$."
        ),
        "diagrams": [
            {"kind": "flowchart", "title": "Forwards: $y=\\frac{3x+2}{5}$",
             "steps": ["Start with $x$", "$\\times 3$", "$+2$", "$\\div 5$ gives $y$"]},
            {"kind": "flowchart", "title": "Backwards: undo in reverse order",
             "steps": ["Start with $y$", "$\\times 5$ (undoes $\\div5$)", "$-2$ (undoes $+2$)",
                       "$\\div 3$ (undoes $\\times3$) gives $x=\\frac{5y-2}{3}$"]},
        ],
    },
    "direct-and-inverse-proportion": {
        "visual_explanation": (
            "Left: the worked example's $y=5x^2$ ($y\\propto x^2$). It passes through $(3,45)$ and "
            "$(5,125)$, and starts at the origin. Right: inverse proportion $y=\\frac{12}{x}$. As $x$ "
            "doubles from 2 to 4, $y$ halves from 6 to 3, and the curve never touches either axis."
        ),
        "diagrams": [{
            "kind": "function_grid", "title": "Direct and inverse proportion",
            "panels": [
                {"kind": "function_graph", "title": "$y=5x^2$", "functions": [{"expression": "5*x**2"}],
                 "x_min": 0, "x_max": 6, "y_min": 0, "y_max": 150,
                 "marked_points": [{"x": 3, "y": 45, "label": "(3, 45)"}, {"x": 5, "y": 125, "label": "(5, 125)"}]},
                {"kind": "function_graph", "title": "$y=\\frac{12}{x}$", "functions": [{"expression": "12/x"}],
                 "x_min": 0, "x_max": 8, "y_min": 0, "y_max": 10,
                 "marked_points": [{"x": 2, "y": 6, "label": "(2, 6)"}, {"x": 4, "y": 3, "label": "(4, 3)"}]},
            ],
        }],
    },
    "algebraic-proof": {
        "visual_explanation": (
            "With $n=3$, the blue dots are $2n+1=7$ and the pink dots are the next odd number, $2n+3=9$. "
            "Together they fill a 4 by 4 square: 4 rows of $n+1$ dots, so the total is $4(n+1)=16$. The "
            "algebra $(2n+1)+(2n+3)=4(n+1)$ says this happens for EVERY $n$, which is what makes it a proof."
        ),
        "diagrams": [_odd_sum_dots()],
    },
    "prime-factorisation-hcf-lcm": {
        "visual_explanation": (
            "The factor trees split 36 and 60 until every end is a circled prime: $36=2\\times2\\times3\\times3$ "
            "and $60=2\\times2\\times3\\times5$. In the Venn diagram the shared primes 2, 2, 3 sit in the "
            "overlap, the extra 3 belongs only to 36 and the 5 only to 60. HCF = overlap = "
            "$2\\times2\\times3=12$; LCM = everything = $3\\times2\\times2\\times3\\times5=180$."
        ),
        "diagrams": [
            {"kind": "tree", "tree_mode": "factor", "title": "Factor tree for 36",
             "tree": [{"label": "36", "children": [{"label": "4", "children": [{"label": "2"}, {"label": "2"}]},
                                                    {"label": "9", "children": [{"label": "3"}, {"label": "3"}]}]}]},
            {"kind": "tree", "tree_mode": "factor", "title": "Factor tree for 60",
             "tree": [{"label": "60", "children": [{"label": "6", "children": [{"label": "2"}, {"label": "3"}]},
                                                    {"label": "10", "children": [{"label": "2"}, {"label": "5"}]}]}]},
            {"kind": "venn", "title": "Shared primes go in the middle", "sets": ["36", "60"],
             "regions": {"A": "3", "AB": "2, 2, 3", "B": "5"}},
        ],
    },
    "iterative-methods": {
        "visual_explanation": (
            "First graph: $y=x^3-x-1$ is below the axis at $x=1$ ($f(1)=-1$) and above it at $x=2$ "
            f"($f(2)=5$), so it must cross zero in between, at about $x=1.325$. Second graph: the staircase "
            f"starts at $x_0=1.5$, goes down to the curve $y=\\sqrt[3]{{x+1}}$, across to $y=x$, and repeats. "
            f"Each step lands closer to where the two graphs meet: $x_1\\approx{_CUBE[1]:.3f}$, "
            f"$x_2\\approx{_CUBE[2]:.3f}$, $x_3\\approx{_CUBE[3]:.3f}$."
        ),
        "diagrams": [
            {"kind": "function_graph", "title": "A sign change means a root between 1 and 2",
             "functions": [{"expression": "x**3 - x - 1", "label": "y = x³ − x − 1"}],
             "x_min": 0.5, "x_max": 2.2, "y_min": -2, "y_max": 6,
             "marked_points": [{"x": 1, "y": -1, "label": "f(1) = −1"}, {"x": 2, "y": 5, "label": "f(2) = 5"}]},
            {"kind": "function_graph", "title": "Iterating $x_{n+1}=\\sqrt[3]{x_n+1}$ from $x_0=1.5$",
             "functions": [{"expression": "(x + 1)**(1/3)", "label": "y = ∛(x + 1)"}, {"expression": "x", "label": "y = x"}],
             "x_min": 1.25, "x_max": 1.55, "y_min": 1.25, "y_max": 1.55,
             "overlay_lines": _staircase(), "features": [],
             "marked_points": [{"x": 1.5, "y": 1.5, "label": "x₀ = 1.5"},
                               {"x": _CUBE[1], "y": _CUBE[1], "label": f"x₁ ≈ {_CUBE[1]:.3f}"},
                               {"x": _CUBE[2], "y": _CUBE[2], "label": f"x₂ ≈ {_CUBE[2]:.3f}"}]},
        ],
    },
    "laws-of-logarithms": {
        "visual_explanation": (
            "The curve $y=5^x$ and the horizontal line $y=30$ meet at one point, where $x\\approx2.113$. That "
            "$x$ is $\\log_5 30$: the power 5 must be raised to, to reach 30. Taking logs turns this "
            "graph-reading into algebra: $x=\\frac{\\log30}{\\log5}\\approx2.11$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Solving $5^x=30$",
            "functions": [{"expression": "5**x", "label": "y = 5ˣ"}, {"expression": "30 + 0*x", "label": "y = 30"}],
            "x_min": -1, "x_max": 3, "y_min": -5, "y_max": 45, "show_intersections": True,
        }],
    },
    "standard-deviation-and-variance": {
        "visual_explanation": (
            "Both dot plots have the same mean, 8 (marked). Data set A ($4,6,8,10,12$) is spread out, so "
            "its typical distance from the mean is large: $\\sigma\\approx2.83$. Data set B ($7,8,8,8,9$) is "
            "bunched around 8, so $\\sigma\\approx0.63$. Same centre, different spread."
        ),
        "diagrams": [{
            "kind": "dot_plot", "title": "Same mean, different spread",
            "series": [{"label": "A", "data": [4, 6, 8, 10, 12]}, {"label": "B", "data": [7, 8, 8, 8, 9]}],
            "show_stats": ["mean"],
        }],
    },
    # ------------------------------------------------------------ geometry
    "right-angled-trigonometry": {
        "visual_explanation": (
            "In the triangle, $\\theta=35°$ is at $A$ and the right angle is at $B$. The purple side $AC$, "
            "opposite the right angle, is the hypotenuse, 12 cm, the longest side. The pink side $BC$ is "
            "across from $\\theta$, the opposite (about 6.9 cm). The blue side $AB$ touches $\\theta$: the "
            "adjacent. We know the hypotenuse and want the opposite, so we use $\\sin$."
        ),
        "diagrams": [{
            "kind": "triangle", "title": "Labelling the sides from $\\theta$",
            "vertices": ["A", "B", "C"], "side_lengths": {"AC": 12}, "angle_sizes": {"A": 35, "B": 90},
            "side_labels": {"AC": "hypotenuse 12 cm", "BC": "opposite ≈ 6.9 cm", "AB": "adjacent"},
            "angle_labels": {"A": "θ = 35°"},
            "side_colours": {"AC": "purple", "BC": "pink", "AB": "blue"},
        }],
    },
    "sine-cosine-rule": {
        "visual_explanation": (
            "Each side is named after the angle opposite it: $a=7$ cm is opposite $A$, $b=9$ cm is opposite "
            "$B$, and the unknown $c$ is opposite $C$. The $40°$ angle $C$ sits between the two known sides "
            "$a$ and $b$, so it is the included angle and the cosine rule applies: "
            "$c^2=7^2+9^2-2(7)(9)\\cos40°$, so $c\\approx5.8$ cm."
        ),
        "diagrams": [{
            "kind": "triangle", "title": "Two sides and the included angle: cosine rule",
            "vertices": ["C", "A", "B"], "side_lengths": {"BC": 7, "CA": 9}, "angle_sizes": {"C": 40},
            "side_labels": {"BC": "a = 7 cm", "CA": "b = 9 cm", "AB": "c ≈ 5.8 cm"},
            "angle_labels": {"C": "40°"}, "side_colours": {"AB": "pink"},
        }],
    },
    "circle-theorems": {
        "visual_explanation": (
            "$A$ and $B$ are on the circle, and the orange lines from the centre $O$ make the angle "
            "$\\angle AOB=130°$. The blue lines from $C$, on the major arc, make $\\angle ACB=65°$. Both "
            "angles stand on the same arc $AB$ (the bottom of the circle), and the angle at the centre is "
            "exactly double: $130°=2\\times65°$."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "Angle at the centre = 2 × angle at the circumference",
            "points": [{"name": "O", "x": 0, "y": 0},
                       {"name": "A", "x": _A_CIRCLE[205][0], "y": _A_CIRCLE[205][1]},
                       {"name": "B", "x": _A_CIRCLE[335][0], "y": _A_CIRCLE[335][1]},
                       {"name": "C", "x": _A_CIRCLE[90][0], "y": _A_CIRCLE[90][1]}],
            "circles": [{"center": "O", "through": "C"}],
            "segments": [{"start": "O", "end": "A", "colour": "orange"}, {"start": "O", "end": "B", "colour": "orange"},
                         {"start": "C", "end": "A", "colour": "blue"}, {"start": "C", "end": "B", "colour": "blue"}],
            "angles": [{"at": "O", "start": "A", "end": "B", "label": "130°", "colour": "orange"},
                       {"at": "C", "start": "A", "end": "B", "label": "65°", "colour": "blue"}],
        }],
    },
    "surface-area-and-volume": {
        "visual_explanation": (
            "This is the cone cut straight down through its tip. The vertical height $h=10$ cm (dashed) meets "
            "the radius $r=6$ cm at a right angle, and the slanted side is the slant height $l$, so "
            "$l=\\sqrt{6^2+10^2}\\approx11.7$ cm. The volume $\\frac13\\pi r^2h$ uses the vertical height $h$; "
            "only the curved surface area $\\pi rl$ uses $l$."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "Cross-section of the cone (r = 6 cm, h = 10 cm)",
            "points": [{"name": "T", "x": 0, "y": 10, "label": ""}, {"name": "L", "x": -6, "y": 0, "label": ""},
                       {"name": "R", "x": 6, "y": 0, "label": ""}, {"name": "M", "x": 0, "y": 0, "label": ""}],
            "segments": [{"start": "L", "end": "R"}, {"start": "L", "end": "T"},
                         {"start": "T", "end": "R", "colour": "pink", "style": "thick", "label": "l ≈ 11.7 cm"},
                         {"start": "T", "end": "M", "style": "dashed", "colour": "blue", "label": "h = 10 cm"},
                         {"start": "M", "end": "R", "colour": "orange", "style": "thick", "label": "r = 6 cm"}],
            "polygons": [{"points": ["L", "R", "T"], "colour": "blue"}],
            "angles": [{"at": "M", "start": "R", "end": "T", "right": True, "colour": "ink"}],
        }],
    },
    "three-dimensional-trigonometry": {
        "visual_explanation": (
            "The pink base diagonal runs across the bottom face from $A$ to $F$: by 2D Pythagoras it is "
            "$\\sqrt{8^2+6^2}=10$ cm. It and the 5 cm vertical edge $FG$ form a second right-angled triangle "
            "standing upright inside the cuboid. Its hypotenuse is the purple space diagonal $AG$: "
            "$\\sqrt{10^2+5^2}\\approx11.2$ cm. Hidden edges are dashed, and the depth is drawn at half scale "
            "so the box looks 3D."
        ),
        "diagrams": [_cuboid()],
    },
    "vector-basics": {
        "visual_explanation": (
            "The blue arrows from the origin are the position vectors of $A(2,3)$ and $B(7,-5)$. The pink "
            "arrow is $\\vec{AB}$. The dashed path shows its components: 5 to the right, then 8 down, so "
            "$\\vec{AB}=\\binom{5}{-8}$. Those two components are the shorter sides of a right-angled "
            "triangle, so the arrow's length is $\\sqrt{5^2+8^2}\\approx9.434$."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "$\\vec{AB}=\\binom{5}{-8}$", "axes": True,
            "points": [{"name": "O", "x": 0, "y": 0, "label": ""}, {"name": "A", "x": 2, "y": 3, "label": "A(2, 3)"},
                       {"name": "B", "x": 7, "y": -5, "label": "B(7, −5)"}, {"name": "P", "x": 7, "y": 3, "label": "", "dot": False}],
            "segments": [{"start": "O", "end": "A", "style": "arrow", "colour": "blue"},
                         {"start": "O", "end": "B", "style": "arrow", "colour": "blue"},
                         {"start": "A", "end": "B", "style": "arrow", "colour": "pink", "label": "|AB| ≈ 9.434"},
                         {"start": "A", "end": "P", "style": "dashed", "colour": "orange", "label": "5 right"},
                         {"start": "P", "end": "B", "style": "dashed", "colour": "orange", "label": "8 down"}],
        }],
    },
    "column-vectors-and-translations": {
        "visual_explanation": (
            "The blue triangle $ABC$ slides along the vector $\\binom{3}{-2}$, 3 right and 2 down, to the "
            "pink image $A'B'C'$. All three dashed arrows are identical (same length, same direction), so "
            "the shape keeps its size and orientation: $A(1,2)\\to A'(4,0)$, $B(4,2)\\to B'(7,0)$, "
            "$C(1,6)\\to C'(4,4)$."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "Translation by $\\binom{3}{-2}$", "axes": True,
            "points": [{"name": "A", "x": 1, "y": 2}, {"name": "B", "x": 4, "y": 2}, {"name": "C", "x": 1, "y": 6},
                       {"name": "A'", "x": 4, "y": 0, "label": "A′"}, {"name": "B'", "x": 7, "y": 0, "label": "B′"},
                       {"name": "C'", "x": 4, "y": 4, "label": "C′"}],
            "segments": [{"start": "A", "end": "B", "colour": "blue"}, {"start": "B", "end": "C", "colour": "blue"},
                         {"start": "C", "end": "A", "colour": "blue"},
                         {"start": "A'", "end": "B'", "colour": "pink"}, {"start": "B'", "end": "C'", "colour": "pink"},
                         {"start": "C'", "end": "A'", "colour": "pink"},
                         {"start": "A", "end": "A'", "style": "arrow", "colour": "slate"},
                         {"start": "B", "end": "B'", "style": "arrow", "colour": "slate"},
                         {"start": "C", "end": "C'", "style": "arrow", "colour": "slate"}],
            "polygons": [{"points": ["A", "B", "C"], "colour": "blue"}, {"points": ["A'", "B'", "C'"], "colour": "pink"}],
        }],
    },
    "equation-of-a-straight-line": {
        "visual_explanation": (
            "The line through $(1,2)$ and $(5,10)$. Going from the first point to the second you move 4 "
            "across (the run) and 8 up (the rise), so the gradient is $\\frac84=2$. The line passes through "
            "the origin, so $c=0$ and the equation is $y=2x$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Gradient = rise ÷ run",
            "functions": [{"expression": "2*x", "label": "y = 2x"}],
            "x_min": -1, "x_max": 7, "y_min": -2, "y_max": 12,
            "marked_points": [{"x": 1, "y": 2, "label": "(1, 2)"}, {"x": 5, "y": 10, "label": "(5, 10)"}],
            "overlay_lines": [{"x1": 1, "y1": 2, "x2": 5, "y2": 2, "dashed": True, "colour": "orange", "label": "run = 4"},
                              {"x1": 5, "y1": 2, "x2": 5, "y2": 10, "dashed": True, "colour": "magenta", "label": "rise = 8"}],
        }],
    },
    "sinusoidal-functions": {
        "visual_explanation": (
            "The graph is the Ferris wheel model $h=15\\sin(30(t-5))+17$. The dashed midline $h=17$ is the "
            "height of the wheel's centre. The amplitude arrow climbs 15 m from the midline to a maximum of "
            "32 m (the wheel's radius), and the lowest points are at 2 m. One full turn, from the maximum at "
            "$t=8$ to the next at $t=20$, is the period: 12 minutes."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$h=15\\sin(30(t-5))+17$ ($t$ in minutes)",
            "functions": [{"expression": "15*sin(pi/6*(x - 5)) + 17", "label": "h(t)"}],
            "x_min": 0, "x_max": 24, "y_min": 0, "y_max": 38,
            "overlay_lines": [
                {"x1": 0, "y1": 17, "x2": 24, "y2": 17, "dashed": True, "colour": "orange", "label": "midline h = 17"},
                {"x1": 8, "y1": 17, "x2": 8, "y2": 32, "arrow": True, "colour": "magenta", "label": "amplitude 15"},
                {"x1": 8, "y1": 35, "x2": 20, "y2": 35, "arrow": True, "colour": "teal", "label": "period 12 min"},
            ],
        }],
    },
    "number-sets-and-set-notation": {
        "visual_explanation": (
            "The first diagram nests the number sets: $\\mathbb{N}$ (natural numbers, e.g. 1, 2, 3) inside "
            "$\\mathbb{Z}$ (integers, adding numbers such as $-4$ and 0), inside $\\mathbb{Q}$ (rationals, "
            "adding fractions such as $\\frac12$), inside $\\mathbb{R}$. The irrationals such as $\\sqrt2$ and "
            "$\\pi$ are in $\\mathbb{R}$ but outside $\\mathbb{Q}$. The Venn diagram is the worked example: "
            "only 2 is in both $A$ and $B$, and 9 is in neither."
        ),
        "diagrams": [
            _number_sets(),
            {"kind": "venn", "title": "$\\xi=\\{1,\\ldots,10\\}$, $A$ = even numbers, $B=\\{1,2,3,5,7\\}$",
             "sets": ["A", "B"], "regions": {"A": "4, 6, 8, 10", "AB": "2", "B": "1, 3, 5, 7", "none": "9"},
             "shade_regions": ["AB"]},
        ],
    },
    "upper-and-lower-bounds": {
        "visual_explanation": (
            "Every length in the bar rounds to 8.4 cm. 8.35 is included (filled dot); 8.45 is not "
            "(hollow dot), because it would round up to 8.5."
        ),
        "diagrams": [{
            "kind": "number_line", "title": "8.4 cm to the nearest 0.1 cm",
            "intervals": [{"start": "8.35", "end": "8.45", "include_start": True, "include_end": False, "label": "8.35 ≤ length < 8.45"}],
            "line_points": [{"value": "8.4", "label": "8.4"}],
        }],
    },
    "percentage-error": {
        "visual_explanation": (
            "The exact value 4.8 and the approximation 5 are 0.2 apart. As a percentage of the exact "
            "value: $0.2\\div4.8\\times100\\%\\approx4.17\\%$."
        ),
        "diagrams": [{
            "kind": "number_line", "title": "Exact value 4.8, approximation 5",
            "intervals": [{"start": "4.8", "end": "5", "include_start": True, "include_end": True, "label": "error = 0.2"}],
            "line_points": [{"value": "4.8", "label": "exact"}, {"value": "5", "label": "approx."}],
        }],
    },
    # ------------------------------------------------------- statistics
    "mean-median-mode-spread": {
        "visual_explanation": (
            "Each dot is one value of $4,7,7,9,12,15,22$. The mode is 7, the only stacked value. The median "
            "is 9, with three dots either side of it. The mean, about 10.86, lies to the right of the "
            "median because the far-off 22 pulls it that way. The range is $22-4=18$."
        ),
        "diagrams": [{
            "kind": "dot_plot", "title": "Mode, median and mean of 4, 7, 7, 9, 12, 15, 22",
            "series": [{"label": "data", "data": [4, 7, 7, 9, 12, 15, 22]}],
            "show_stats": ["mode", "median", "mean"],
        }],
    },
    "histograms": {
        "visual_explanation": (
            "The bar heights are frequency densities: $\\frac{8}{20}=0.4$, $\\frac{15}{10}=1.5$ and "
            "$\\frac{17}{30}\\approx0.567$. The middle class is the narrowest but has the tallest bar, because "
            "its 15 people are packed into only 10 minutes. Each bar's AREA (width × height) gives back its "
            "frequency, written inside the bar."
        ),
        "diagrams": [{
            "kind": "histogram", "title": "Race times of 40 people", "x_label": "time t (minutes)",
            "classes": [{"lower": 0, "upper": 20, "frequency": 8}, {"lower": 20, "upper": 30, "frequency": 15},
                        {"lower": 30, "upper": 60, "frequency": 17}],
        }],
    },
    "box-plots-cumulative-frequency": {
        "visual_explanation": (
            "The cumulative frequency graph plots each running total at the class's upper boundary, and it "
            "only ever climbs. The dashed reading lines go across from 20, 40 and 60 (a quarter, a half and "
            "three quarters of the 80 students) to the graph, then down: $Q_1\\approx18.6$, median "
            "$\\approx26$ and $Q_3\\approx34.4$ minutes, so the IQR is about 15.9 minutes."
        ),
        "diagrams": [{
            "kind": "scatter", "title": "Cumulative frequency for 80 students", "connect": True,
            "xy": [[0, 0], [10, 8], [20, 22], [30, 52], [40, 70], [50, 80]],
            "guides": [{"y": 20, "label": "Q₁"}, {"y": 40, "label": "median"}, {"y": 60, "label": "Q₃"}],
            "x_label": "time t (minutes)", "y_label": "cumulative frequency",
        }],
    },
    "stem-and-leaf-diagrams": {
        "visual_explanation": (
            "Each row is a tens digit (the stem) with the units digits (leaves) in order along it, so the "
            "11 ages read $12,15,15,18,21,23,23,25,29,31,34$. The 6th value, 23, is the median, and the "
            "range is $34-12=22$. The middle row is longest, just like the tallest bar of a histogram."
        ),
        "diagrams": [{
            "kind": "stem_and_leaf", "title": "Ages of 11 people", "key": "1 | 2 means 12",
            "data": [12, 15, 15, 18, 21, 23, 23, 25, 29, 31, 34], "stem_unit": 10,
        }],
    },
    "scatter-graphs-and-correlation": {
        "visual_explanation": (
            "The points fall from top-left to bottom-right: negative correlation, so hotter days sell fewer "
            "hot drinks. The line of best fit is $y=142-4.4x$; at 12°C it gives about 89 drinks, a fair "
            "estimate because 12°C is inside the 5–25°C range of the data."
        ),
        "diagrams": [{
            "kind": "scatter", "title": "Temperature and hot drinks sold", "regression": True,
            "xy": [[5, 120], [10, 95], [15, 80], [20, 55], [25, 30]],
            "x_label": "temperature (°C)", "y_label": "hot drinks sold",
        }],
    },
    "least-squares-regression": {
        "visual_explanation": (
            "The five points $(1,3),(2,5),(3,4),(4,6),(5,8)$ don't lie exactly on a line, so the least-squares "
            "line $y=1.9+1.1x$ is drawn as the line with the smallest total of squared vertical gaps to them. "
            "Some points are above it and some below, and it passes through the mean point $(3,5.2)$."
        ),
        "diagrams": [{
            "kind": "scatter", "title": "The least-squares line $y=1.9+1.1x$", "regression": True,
            "xy": [[1, 3], [2, 5], [3, 4], [4, 6], [5, 8]], "x_label": "x", "y_label": "y",
        }],
    },
    # ------------------------------------------------------ probability
    "basic-probability-rules": {
        "visual_explanation": (
            "Of 30 students, 12 play football ($A$), 10 play tennis ($B$) and 4 play both, so the regions "
            "hold 8, 4 and 6, with 12 outside. The shaded union $A\\cup B$ holds $8+4+6=18$. Adding "
            "$12+10=22$ counts the middle 4 twice, so $P(A\\cup B)=\\frac{12}{30}+\\frac{10}{30}-\\frac{4}{30}=\\frac{18}{30}$."
        ),
        "diagrams": [{
            "kind": "venn", "title": "30 students: football ($A$) and tennis ($B$)", "sets": ["A: football", "B: tennis"],
            "regions": {"A": "8", "AB": "4", "B": "6", "none": "12"}, "shade_regions": ["A", "AB", "B"],
        }],
    },
    "tree-and-venn-diagrams": {
        "visual_explanation": (
            "First draw: red with probability $\\frac58$, blue with $\\frac38$. The ball isn't replaced, so the "
            "second branches are out of 7: after a red, 4 reds are left ($\\frac47$). Multiplying along the top "
            "path gives $P(\\text{red, red})=\\frac58\\times\\frac47=\\frac{5}{14}$, shown at its end. The four "
            "path results add up to 1."
        ),
        "diagrams": [{
            "kind": "tree", "title": "Two balls without replacement (5 red, 3 blue)",
            "tree": [
                {"label": "Red", "prob": "5/8", "children": [{"label": "Red", "prob": "4/7"}, {"label": "Blue", "prob": "3/7"}]},
                {"label": "Blue", "prob": "3/8", "children": [{"label": "Red", "prob": "5/7"}, {"label": "Blue", "prob": "2/7"}]},
            ],
        }],
    },
    "conditional-probability": {
        "visual_explanation": (
            "Of 100 people, 30 own only a car, 30 own both, 15 own only a bike and 25 own neither. Told the "
            "person owns a car, only the shaded Car circle is left: $30+30=60$ people. 30 of those also own a "
            "bike, so $P(\\text{bike}\\mid\\text{car})=\\frac{30}{60}=0.5$."
        ),
        "diagrams": [{
            "kind": "venn", "title": "Given 'owns a car', only the Car circle counts", "sets": ["Car", "Bike"],
            "regions": {"A": "30", "AB": "30", "B": "15", "none": "25"}, "shade_regions": ["A", "AB"],
        }],
    },
    "binomial-distribution": {
        "visual_explanation": (
            "The bars show every probability for $X\\sim B(8,0.5)$, the number of heads in 8 tosses. The "
            "distribution is symmetric about 4 because the coin is fair. The highlighted bar is "
            "$P(X=5)=\\binom85(0.5)^8=0.21875$, and all nine bars add up to 1."
        ),
        "diagrams": [{
            "kind": "bar_chart", "title": "$X\\sim B(8,\\,0.5)$", "binomial_n": 8, "binomial_p": 0.5,
            "highlight": ["5"], "x_label": "number of heads x", "y_label": "P(X = x)",
        }],
    },
    "normal-distribution": {
        "visual_explanation": (
            "The bell curve for $X\\sim N(50,8^2)$ peaks at the mean $\\mu=50$. 58 is exactly one standard "
            "deviation above the mean ($z=1$). The shaded area to the left of $x=58$ is "
            "$P(X<58)\\approx0.8413$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$P(X<58)$ for $X\\sim N(50,\\,8^2)$",
            "functions": [{"expression": "exp(-(x - 50)**2/128)/(8*sqrt(2*pi))", "label": "N(50, 8²)"}],
            "x_min": 26, "x_max": 74, "y_min": 0, "y_max": 0.062, "features": ["turning_points"],
            "shade": [{"curve": 0, "side": "to_axis", "x_to": 58}],
            "overlay_lines": [{"x1": 58, "y1": 0, "x2": 58, "y2": 0.0302, "dashed": True, "colour": "magenta", "label": "x = 58"}],
        }],
    },
    "hypothesis-testing-mean": {
        "visual_explanation": (
            "If $H_0$ is true, the sample mean $\\bar x$ follows $N\\left(500,\\left(\\frac{12}{6}\\right)^2\\right)$, "
            "the curve centred on 500. The observed 495 ml is 2.5 standard errors below the centre. The "
            "shaded tail to its left is the p-value, about 0.0062. That is less than 0.05, so we reject "
            "$H_0$. The 5% critical value is about 496.7, and 495 lies beyond it."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Distribution of $\\bar x$ under $H_0$",
            "functions": [{"expression": "exp(-(x - 500)**2/8)/(2*sqrt(2*pi))", "label": "x̄ under H₀"}],
            "x_min": 492, "x_max": 507, "y_min": 0, "y_max": 0.25, "features": [],
            "shade": [{"curve": 0, "side": "to_axis", "x_to": 495}],
            "overlay_lines": [
                {"x1": 495, "y1": 0, "x2": 495, "y2": 0.12, "dashed": True, "colour": "magenta", "label": "x̄ = 495"},
                {"x1": 496.71, "y1": 0, "x2": 496.71, "y2": 0.2, "dashed": True, "colour": "orange", "label": "critical ≈ 496.7"},
            ],
        }],
    },
    # ------------------------------------------------------------ calculus
    "differentiation-power-rule": {
        "visual_explanation": (
            "The curve is $y=3x^4-5x^2+7x-2$. At the marked point $(1,3)$ the straight tangent line just "
            "touches it, going the same way as the curve there. The tangent's gradient, 9, is $\\frac{dy}{dx}$ "
            "at $x=1$: $12(1)^3-10(1)+7=9$, so the tangent is $y=9x-6$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "The tangent at $x=1$ has gradient 9",
            "functions": [{"expression": "3*x**4 - 5*x**2 + 7*x - 2", "label": "curve"},
                          {"expression": "9*x - 6", "label": "tangent y = 9x − 6", "dashed": True}],
            "x_min": -1.6, "x_max": 1.8, "y_min": -16, "y_max": 18, "features": [],
            "marked_points": [{"x": 1, "y": 3, "label": "(1, 3)"}],
        }],
    },
    "integration-power-rule": {
        "visual_explanation": (
            "All three curves are $y=2x^3-2x^2+5x+C$, with $C=4$, $0$ and $-4$: each is the same curve slid "
            "up or down. The short tangent lines at $x=1$ are parallel, all with gradient 7, because every "
            "curve has the same gradient function $6x^2-4x+5$. That is why integrating "
            "$6x^2-4x+5$ needs the $+C$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "One gradient function, a whole family of curves",
            "functions": [{"expression": "2*x**3 - 2*x**2 + 5*x + 4", "label": "C = 4"},
                          {"expression": "2*x**3 - 2*x**2 + 5*x", "label": "C = 0"},
                          {"expression": "2*x**3 - 2*x**2 + 5*x - 4", "label": "C = −4"}],
            "x_min": -1.5, "x_max": 2, "y_min": -16, "y_max": 18, "features": [],
            "overlay_lines": [
                {"x1": 0.6, "y1": 9 - 2.8, "x2": 1.4, "y2": 9 + 2.8, "colour": "magenta", "label": "gradient 7"},
                {"x1": 0.6, "y1": 5 - 2.8, "x2": 1.4, "y2": 5 + 2.8, "colour": "magenta"},
                {"x1": 0.6, "y1": 1 - 2.8, "x2": 1.4, "y2": 1 + 2.8, "colour": "magenta"},
            ],
        }],
    },
    "definite-integrals": {
        "visual_explanation": (
            "The shaded region lies under $y=3x^2-2x+1$, between the dashed lines $x=1$ and $x=3$. The curve "
            "stays above the $x$-axis there, so the region's area is the definite integral: "
            "$\\int_1^3(3x^2-2x+1)\\,dx=21-1=20$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$\\int_1^3(3x^2-2x+1)\\,dx=20$ is the shaded area",
            "functions": [{"expression": "3*x**2 - 2*x + 1", "label": "y = 3x² − 2x + 1"}],
            "x_min": -0.5, "x_max": 3.5, "y_min": -2, "y_max": 30, "features": [],
            "shade": [{"curve": 0, "side": "to_axis", "x_from": 1, "x_to": 3, "label": "area = 20"}],
            "overlay_lines": [
                {"x1": 1, "y1": 0, "x2": 1, "y2": 2, "dashed": True, "colour": "magenta", "label": "x = 1"},
                {"x1": 3, "y1": 0, "x2": 3, "y2": 22, "dashed": True, "colour": "magenta", "label": "x = 3"},
            ],
        }],
    },
    "area-between-curves": {
        "visual_explanation": (
            "The shaded region is trapped between the curve $y=6x-x^2$ (on top) and the line $y=x$ (below). "
            "They meet at $x=0$ and $x=5$, so its area is $\\int_0^5\\big((6x-x^2)-x\\big)\\,dx=\\tfrac{125}{6}"
            "\\approx20.8$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Area $=\\int_0^5(\\text{top}-\\text{bottom})\\,dx$",
            "functions": [{"expression": "6*x - x**2", "label": "y = 6x − x²"},
                          {"expression": "x", "label": "y = x"}],
            "x_min": -0.5, "x_max": 6.5, "y_min": -1, "y_max": 10, "features": [],
            "shade": [{"curve": 0, "side": "between", "other_curve": 1, "x_from": 0, "x_to": 5, "label": "area = 125/6"}],
            "marked_points": [{"x": 0, "y": 0, "label": "(0, 0)"}, {"x": 5, "y": 5, "label": "(5, 5)"}],
        }],
    },
    "trapezoidal-rule": {
        "visual_explanation": (
            "Four trapezia of width $0.5$ sit under $y=4x-x^2$ from $x=0$ to $x=2$. Their straight tops "
            "(magenta) lie just below the curve, because it bends down, so the estimate $5.25$ is a little "
            "less than the exact area $\\tfrac{16}{3}\\approx5.33$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "4 trapezia under $y=4x-x^2$",
            "functions": [{"expression": "4*x - x**2", "label": "y = 4x − x²"}],
            "x_min": -0.3, "x_max": 2.5, "y_min": -0.5, "y_max": 5, "features": [],
            "shade": [{"curve": 0, "side": "to_axis", "x_from": 0, "x_to": 2}],
            "overlay_lines": [
                {"x1": 0, "y1": 0, "x2": 0.5, "y2": 1.75, "colour": "magenta", "label": "trapezium tops"},
                {"x1": 0.5, "y1": 1.75, "x2": 1, "y2": 3, "colour": "magenta"},
                {"x1": 1, "y1": 3, "x2": 1.5, "y2": 3.75, "colour": "magenta"},
                {"x1": 1.5, "y1": 3.75, "x2": 2, "y2": 4, "colour": "magenta"},
                {"x1": 0.5, "y1": 0, "x2": 0.5, "y2": 1.75, "colour": "magenta"},
                {"x1": 1, "y1": 0, "x2": 1, "y2": 3, "colour": "magenta"},
                {"x1": 1.5, "y1": 0, "x2": 1.5, "y2": 3.75, "colour": "magenta"},
                {"x1": 2, "y1": 0, "x2": 2, "y2": 4, "colour": "magenta"},
            ],
        }],
    },
    "separable-differential-equations": {
        "visual_explanation": (
            "Solving $\\frac{dy}{dx}=2xy$ gives the family $y=Ae^{x^2}$; three members are drawn, with "
            "$A=3$, $A=1$ and $A=-1$. The condition $y=3$ when $x=0$ picks out exactly one curve, the one "
            "through the marked point $(0,3)$: $y=3e^{x^2}$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Solutions $y=Ae^{x^2}$",
            "functions": [{"expression": "3*exp(x**2)", "label": "y = 3e^(x²)"},
                          {"expression": "exp(x**2)", "label": "A = 1", "dashed": True},
                          {"expression": "-exp(x**2)", "label": "A = −1", "dashed": True}],
            "x_min": -1.5, "x_max": 1.5, "y_min": -8, "y_max": 16, "features": [],
            "marked_points": [{"x": 0, "y": 3, "label": "(0, 3)"}],
        }],
    },
    # -------------------------------------------------------- HL / further
    "introduction-to-complex-numbers": {
        "visual_explanation": (
            "On the Argand diagram the real part goes across and the imaginary part goes up. $3+2i$ is the "
            "point $(3,2)$ and $1-4i$ is $(1,-4)$. The dashed lines show $3+2i$'s parts, 3 across and 2 up, "
            "so its distance from the origin (the modulus) is $|3+2i|=\\sqrt{3^2+2^2}=\\sqrt{13}$."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "Argand diagram", "axes": True, "x_label": "Re", "y_label": "Im",
            "points": [{"name": "O", "x": 0, "y": 0, "label": ""}, {"name": "Z", "x": 3, "y": 2, "label": "3 + 2i"},
                       {"name": "W", "x": 1, "y": -4, "label": "1 − 4i"}, {"name": "P", "x": 3, "y": 0, "label": "", "dot": False}],
            "segments": [{"start": "O", "end": "Z", "style": "arrow", "colour": "blue", "label": "|z| = √13"},
                         {"start": "O", "end": "W", "style": "arrow", "colour": "pink"},
                         {"start": "O", "end": "P", "style": "dashed", "colour": "orange", "label": "3"},
                         {"start": "P", "end": "Z", "style": "dashed", "colour": "orange", "label": "2"}],
        }],
    },
    "matrix-basics": {
        "visual_explanation": (
            "The blue unit square (area 1) is mapped by $A=\\begin{pmatrix}2&1\\\\3&4\\end{pmatrix}$ to the "
            "pink parallelogram with corners $(0,0)$, $(2,3)$, $(3,7)$ and $(1,4)$. The columns of $A$, "
            "$\\binom23$ and $\\binom14$, are the two pink arrows: where the square's two edges land. The "
            "parallelogram's area is $\\det A=2\\times4-1\\times3=5$: the determinant is the area scale factor."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "$\\det A=5$: areas are multiplied by 5", "axes": True,
            "points": [{"name": "O", "x": 0, "y": 0, "label": ""}, {"name": "I", "x": 1, "y": 0, "label": ""},
                       {"name": "S", "x": 1, "y": 1, "label": ""}, {"name": "J", "x": 0, "y": 1, "label": ""},
                       {"name": "P", "x": 2, "y": 3, "label": "(2, 3)"}, {"name": "Q", "x": 3, "y": 7, "label": "(3, 7)"},
                       {"name": "R", "x": 1, "y": 4, "label": "(1, 4)"}],
            "segments": [{"start": "O", "end": "I", "colour": "blue"}, {"start": "I", "end": "S", "colour": "blue"},
                         {"start": "S", "end": "J", "colour": "blue"}, {"start": "J", "end": "O", "colour": "blue"},
                         {"start": "O", "end": "P", "colour": "pink", "style": "arrow"}, {"start": "P", "end": "Q", "colour": "pink"},
                         {"start": "Q", "end": "R", "colour": "pink"}, {"start": "O", "end": "R", "colour": "pink", "style": "arrow"}],
            "polygons": [{"points": ["O", "I", "S", "J"], "colour": "blue"}, {"points": ["O", "P", "Q", "R"], "colour": "pink"}],
            "texts": [{"x": 4.1, "y": 5.2, "text": "pink area = 5", "colour": "magenta"}],
        }],
    },
    "proof-by-induction": {
        "visual_explanation": (
            "The staircase shows the formula for $n=4$: the blue steps are $1+2+3+4$ squares, and an "
            "identical pink staircase fills the rest of a 4 by 5 rectangle, so the sum is "
            "$\\frac{4\\times5}{2}=10$. The flowchart is the induction itself: knock over the first domino "
            "(base case), show each domino knocks over the next (inductive step), and every domino falls."
        ),
        "diagrams": [
            _induction_staircase(),
            {"kind": "flowchart", "title": "The induction chain",
             "steps": ["Base case: $n=1$ gives $1=\\frac{1\\times2}{2}$, true",
                       "Assume true for $n=k$: $1+\\cdots+k=\\frac{k(k+1)}{2}$",
                       "Add $k+1$: $\\frac{k(k+1)}{2}+(k+1)=\\frac{(k+1)(k+2)}{2}$, true for $n=k+1$",
                       "True for 1, and each case gives the next: true for all $n\\ge1$"]},
        ],
    },
    "roots-of-polynomials": {
        "visual_explanation": (
            "The parabola $y=2x^2-7x+3$ crosses the $x$-axis at its roots, $\\alpha=0.5$ and $\\beta=3$. "
            "Check the formulas against the picture: $\\alpha+\\beta=3.5=\\frac72=-\\frac ba$ and "
            "$\\alpha\\beta=1.5=\\frac32=\\frac ca$, so $\\alpha^2+\\beta^2=0.25+9=\\frac{37}{4}$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Roots $\\alpha=0.5$ and $\\beta=3$",
            "functions": [{"expression": "2*x**2 - 7*x + 3", "label": "y = 2x² − 7x + 3"}],
            "x_min": -1, "x_max": 4.5, "y_min": -4, "y_max": 8,
        }],
    },
    # ----------------------------------------------------------- applied
    "suvat-kinematics": {
        "visual_explanation": (
            "The velocity–time graph of the car: time $t$ across, velocity $v$ up. Starting from rest with "
            "$a=2$ m/s², the line rises with gradient 2 to $v=12$ m/s at $t=6$. The shaded triangle under it "
            "has area $\\frac12\\times6\\times12=36$, which is the distance travelled, $s=36$ m."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Velocity–time graph: area = distance",
            "functions": [{"expression": "2*x", "label": "v = 2t"}],
            "x_min": 0, "x_max": 8, "y_min": 0, "y_max": 16,
            "shade": [{"curve": 0, "side": "to_axis", "x_from": 0, "x_to": 6}],
            "marked_points": [{"x": 6, "y": 12, "label": "(6, 12)"}],
            "overlay_lines": [{"x1": 6, "y1": 0, "x2": 6, "y2": 12, "dashed": True, "colour": "magenta", "label": "t = 6"}],
        }],
    },
    "compound-and-simple-interest": {
        "visual_explanation": (
            "£3000 at 5% a year over 20 years. Simple interest is the straight line, adding £150 every year "
            "to reach £6000. Compound interest is the curve $3000\\times1.05^t$, which bends upwards to about "
            "£7959.89. After 4 years they are still close (£3600 and £3646.52), but the gap keeps widening: "
            "that gap is interest earned on interest."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "£3000 at 5%: simple vs compound",
            "functions": [{"expression": "3000 + 150*x", "label": "simple"},
                          {"expression": "3000*1.05**x", "label": "compound"}],
            "x_min": 0, "x_max": 21, "y_min": 2500, "y_max": 8800, "features": ["y_intercept"],
            "marked_points": [{"x": 20, "y": 6000, "label": "£6000"},
                              {"x": 20, "y": round(3000 * 1.05 ** 20, 2), "label": f"£{3000 * 1.05 ** 20:.2f}"}],
        }],
    },
    "financial-maths": {
        "visual_explanation": (
            f"The curve is the outstanding balance of Sam's £15 000 loan, repaid at about £{_PMT:.2f} a month "
            "for 60 months. It falls slowly at first and faster at the end, staying above the dashed straight "
            "line, which is how the balance would fall if it went down evenly. Early payments are mostly "
            "interest, so they pay off little of the loan."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Outstanding loan balance (months)",
            "functions": [{"expression": f"15000*1.005**x - {_PMT}*(1.005**x - 1)/0.005", "label": "balance"}],
            "x_min": 0, "x_max": 62, "y_min": 0, "y_max": 17000, "features": ["y_intercept", "roots"],
            "overlay_lines": [{"x1": 0, "y1": 15000, "x2": 60, "y2": 0, "dashed": True, "colour": "slate", "label": "even fall"}],
        }],
    },
    "graph-transformations": {
        "visual_explanation": (
            "The dashed curve is $y=f(x)$ with its minimum at $(3,-2)$. The solid curve is "
            "$y=f(x-2)+5$: the same shape moved 2 right (the $-2$ inside the bracket) and 5 up (the $+5$ "
            "outside), so the minimum lands on $(5,3)$. The arrow shows that move."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$y=f(x-2)+5$: 2 right, 5 up",
            "functions": [{"expression": "(x - 3)**2 - 2", "label": "y = f(x)", "dashed": True},
                          {"expression": "(x - 5)**2 + 3", "label": "y = f(x − 2) + 5"}],
            "x_min": -1, "x_max": 9, "y_min": -4, "y_max": 12, "features": ["turning_points"],
            "overlay_lines": [{"x1": 3, "y1": -2, "x2": 5, "y2": 3, "arrow": True, "colour": "magenta", "label": "2 right, 5 up"}],
        }],
    },
    "sketching-standard-graphs": {
        "visual_explanation": (
            "Four standard shapes. The cubic $y=x^3-4x$ (first graph) starts bottom-left, ends top-right and "
            "crosses the $x$-axis at $-2$, 0 and 2. Below it, the reciprocal $y=\\frac2x$ has two branches in opposite quadrants, "
            "with asymptotes on the axes. The exponential $y=2^x$ passes through $(0,1)$ and grows. "
            "$y=0.5^x$ is its mirror image in the $y$-axis and decays. Neither exponential crosses the "
            "$x$-axis."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "Cubic: $y=x^3-4x$",
            "functions": [{"expression": "x**3 - 4*x", "label": "y = x³ − 4x"}],
            "x_min": -3, "x_max": 3, "y_min": -8, "y_max": 8, "features": ["roots"],
        }, {
            "kind": "function_grid", "title": "Reciprocal and exponential graphs",
            "panels": [
                {"kind": "function_graph", "title": "$y=\\frac2x$", "functions": [{"expression": "2/x"}],
                 "x_min": -5, "x_max": 5, "y_min": -5, "y_max": 5},
                {"kind": "function_graph", "title": "$y=2^x$", "functions": [{"expression": "2**x"}],
                 "x_min": -4, "x_max": 3, "y_min": -1, "y_max": 8},
                {"kind": "function_graph", "title": "$y=0.5^x$", "functions": [{"expression": "0.5**x"}],
                 "x_min": -3, "x_max": 4, "y_min": -1, "y_max": 8},
            ],
        }],
    },
    # ----- American Algebra 2 polynomial pages (added 2026-11-08) -----
    "synthetic-division": {
        "visual_explanation": (
            "The curve is $y=2x^3+3x^2-11x-6$ from the second worked example. It crosses the $x$-axis at "
            "$-3$, $-\\frac12$ and $2$: exactly the three zeros found with the Rational Root Theorem and "
            "synthetic division, and all three are on the candidate list $\\pm1,\\pm2,\\pm3,\\pm6,\\pm\\frac12,"
            "\\pm\\frac32$. The flowchart shows the moves that fill each column of the table."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "The zeros of $2x^3+3x^2-11x-6$",
            "functions": [{"expression": "2*x**3 + 3*x**2 - 11*x - 6", "label": "y = P(x)"}],
            "x_min": -4, "x_max": 3, "y_min": -15, "y_max": 15, "features": ["roots", "y_intercept"],
        }, {
            "kind": "flowchart", "title": "Synthetic division by $(x-c)$",
            "steps": [
                "Write c in the box and every coefficient along the top (0 for a missing power)",
                "Bring down the first coefficient",
                "Multiply it by c and write the answer under the next coefficient",
                "Add that column",
                "Repeat to the end of the row",
                "Last number = remainder; the others = quotient, one degree lower",
            ],
        }],
    },
    "polynomial-functions": {
        "visual_explanation": (
            "The four graphs show the only four possible end behaviors. Top row, even degree "
            "($y=x^4-3x^2$ and $y=-x^4+3x^2$): both ends point the same way, up when the leading "
            "coefficient is positive and down when it is negative. Bottom row, odd degree ($y=x^3-3x$ and "
            "$y=-x^3+3x$): the ends point opposite ways, and a positive leading coefficient makes the "
            "right-hand end go up."
        ),
        "diagrams": [{
            "kind": "function_grid", "title": "End behavior is set by the degree and the leading coefficient",
            "panels": [
                {"kind": "function_graph", "title": "Even degree, $a>0$", "functions": [{"expression": "x**4 - 3*x**2"}],
                 "x_min": -2.5, "x_max": 2.5, "y_min": -4, "y_max": 6, "features": []},
                {"kind": "function_graph", "title": "Even degree, $a<0$", "functions": [{"expression": "-x**4 + 3*x**2"}],
                 "x_min": -2.5, "x_max": 2.5, "y_min": -6, "y_max": 4, "features": []},
                {"kind": "function_graph", "title": "Odd degree, $a>0$", "functions": [{"expression": "x**3 - 3*x"}],
                 "x_min": -2.5, "x_max": 2.5, "y_min": -5, "y_max": 5, "features": []},
                {"kind": "function_graph", "title": "Odd degree, $a<0$", "functions": [{"expression": "-x**3 + 3*x"}],
                 "x_min": -2.5, "x_max": 2.5, "y_min": -5, "y_max": 5, "features": []},
            ],
        }],
    },
    "sketching-polynomials": {
        "visual_explanation": (
            "First graph: the quartic $y=(x+2)(x-1)^2(x-3)$ from the worked example. It crosses the "
            "$x$-axis at $-2$ and $3$ (single zeros), touches it at $1$ (the squared factor) and meets the "
            "$y$-axis at $-6$. Both ends go up because the degree is 4 and the leading coefficient is "
            "positive. Second graph: the cubic $y=-2(x+1)^2(x-3)$ from the second worked example, which "
            "touches the axis at $-1$, crosses at $3$ and passes through $(0,6)$."
        ),
        "diagrams": [{
            "kind": "function_graph", "title": "$y=(x+2)(x-1)^2(x-3)$",
            "functions": [{"expression": "(x + 2)*(x - 1)**2*(x - 3)", "label": "y = (x+2)(x−1)²(x−3)"}],
            "x_min": -3, "x_max": 4, "y_min": -18, "y_max": 14, "features": ["roots", "y_intercept"],
        }, {
            "kind": "function_graph", "title": "$y=-2(x+1)^2(x-3)$",
            "functions": [{"expression": "-2*(x + 1)**2*(x - 3)", "label": "y = −2(x+1)²(x−3)"}],
            "x_min": -2.5, "x_max": 4, "y_min": -10, "y_max": 22, "features": ["roots", "y_intercept"],
        }],
    },
    "ratio-and-proportion": {
        "visual_explanation": (
            "The top bar is the \\$360 cut into $2+3+4=9$ equal slices, so one slice is worth "
            "$360\\div9=\\$40$. The bottom bar groups the slices for each share: 2 slices make \\$80, 3 make "
            "\\$120 and 4 make \\$160, which add back up to \\$360."
        ),
        "diagrams": [{
            "kind": "bar_model", "title": "Sharing \\$360 in the ratio 2 : 3 : 4",
            "model_rows": [
                {"label": "9 slices", "parts": [{"label": "$40", "value": 1, "colour": c} for c in ["blue"] * 2 + ["pink"] * 3 + ["green"] * 4]},
                {"label": "shares", "parts": [{"label": "2 → $80", "value": 2, "colour": "blue"},
                                              {"label": "3 → $120", "value": 3, "colour": "pink"},
                                              {"label": "4 → $160", "value": 4, "colour": "green"}]},
            ],
        }],
    },
    # ----- AI HL vectors and graph theory pages (added 2026-11-10) -----
    "vectors-3d-and-products": {
        "visual_explanation": (
            "The pink arrow is $\\mathbf{a}$ and the blue arrow is $\\mathbf{b}$, both starting at $O$ with "
            "angle $\\theta$ between them. They are two sides of the shaded parallelogram, whose area is "
            "$|\\mathbf{a}\\times\\mathbf{b}|=|\\mathbf{a}||\\mathbf{b}|\\sin\\theta$; the triangle $OAB$ is half "
            "of it. The purple arrow stands for $\\mathbf{a}\\times\\mathbf{b}$, which points straight out of the "
            "parallelogram's plane, at right angles to both $\\mathbf{a}$ and $\\mathbf{b}$ (a sketch, not to scale)."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "$|\\mathbf{a}\\times\\mathbf{b}|$ is the area of the parallelogram",
            "points": [{"name": "O", "x": 0, "y": 0}, {"name": "A", "x": 5, "y": 1, "label": ""},
                       {"name": "B", "x": 2, "y": 3, "label": ""}, {"name": "D", "x": 7, "y": 4, "label": "", "dot": False},
                       {"name": "N", "x": 0, "y": 5, "label": "", "dot": False}],
            "polygons": [{"points": ["O", "A", "D", "B"], "colour": "blue"}],
            "segments": [{"start": "O", "end": "A", "style": "arrow", "colour": "pink", "label": "a"},
                         {"start": "O", "end": "B", "style": "arrow", "colour": "blue", "label": "b"},
                         {"start": "A", "end": "D", "style": "dashed", "colour": "slate"},
                         {"start": "B", "end": "D", "style": "dashed", "colour": "slate"},
                         {"start": "O", "end": "N", "style": "arrow", "colour": "purple", "label": "a × b"}],
            "angles": [{"at": "O", "start": "A", "end": "B", "label": "θ", "colour": "orange"}],
            "texts": [{"x": 4.2, "y": 2.3, "text": "area = |a × b|", "colour": "blue"}],
        }],
    },
    "vector-equations-of-lines": {
        "visual_explanation": (
            "The line is $\\mathbf{r}=\\begin{pmatrix}1\\\\1\\end{pmatrix}+\\lambda\\begin{pmatrix}2\\\\1\\end{pmatrix}$. "
            "The blue arrow $\\mathbf{a}$ goes from $O$ to the starting point $(1,1)$, where $\\lambda=0$. The pink "
            "arrow is one step of the direction vector $\\mathbf{b}$. Every value of $\\lambda$ lands on the line: "
            "$\\lambda=1$ gives $(3,2)$, $\\lambda=2$ gives $(5,3)$, and $\\lambda=-1$ walks backwards to $(-1,0)$. "
            "In 3D the picture is the same, with a third component."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "$\\mathbf{r}=\\mathbf{a}+\\lambda\\mathbf{b}$", "axes": True,
            "points": [{"name": "O", "x": 0, "y": 0, "label": ""}, {"name": "A", "x": 1, "y": 1, "label": "λ = 0"},
                       {"name": "P1", "x": 3, "y": 2, "label": "λ = 1"}, {"name": "P2", "x": 5, "y": 3, "label": "λ = 2"},
                       {"name": "Pm", "x": -1, "y": 0, "label": "λ = −1"},
                       {"name": "L1", "x": -3, "y": -1, "label": "", "dot": False},
                       {"name": "L2", "x": 7, "y": 4, "label": "", "dot": False}],
            "segments": [{"start": "L1", "end": "L2", "colour": "slate"},
                         {"start": "O", "end": "A", "style": "arrow", "colour": "blue", "label": "a"},
                         {"start": "A", "end": "P1", "style": "arrow", "colour": "pink", "label": "b"}],
        }],
    },
    "vector-kinematics": {
        "visual_explanation": (
            "Ship $A$ (blue) starts at $(1,2)$ and ship $B$ (pink) at $(10,-3)$ at 12:00. The dots show where each "
            "ship is after 1, 2 and 3.5 hours: one step of its velocity vector per hour. At $t=3.5$ (15:30) "
            "$A$ is at $(11.5,16)$ and $B$ is at $(13.5,18)$; the dashed line between them is the closest they "
            "ever get, $2\\sqrt2\\approx2.83$ km. After that the gap grows again."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "Closest approach at $t=3.5$ h", "axes": True,
            "points": [{"name": "A0", "x": 1, "y": 2, "label": "A at 12:00", "colour": "blue"},
                       {"name": "A1", "x": 4, "y": 6, "label": "", "colour": "blue"},
                       {"name": "A2", "x": 7, "y": 10, "label": "", "colour": "blue"},
                       {"name": "A3", "x": 11.5, "y": 16, "label": "A at 15:30", "colour": "blue"},
                       {"name": "AE", "x": 14.5, "y": 20, "label": "", "dot": False},
                       {"name": "B0", "x": 10, "y": -3, "label": "B at 12:00", "colour": "pink"},
                       {"name": "B1", "x": 11, "y": 3, "label": "", "colour": "pink"},
                       {"name": "B2", "x": 12, "y": 9, "label": "", "colour": "pink"},
                       {"name": "B3", "x": 13.5, "y": 18, "label": "B at 15:30", "colour": "pink"},
                       {"name": "BE", "x": 14.5, "y": 24, "label": "", "dot": False}],
            "segments": [{"start": "A0", "end": "AE", "style": "arrow", "colour": "blue"},
                         {"start": "B0", "end": "BE", "style": "arrow", "colour": "pink"},
                         {"start": "A3", "end": "B3", "style": "dashed", "colour": "orange", "label": "2.83 km"}],
        }],
    },
    "graph-theory-and-adjacency-matrices": {
        "visual_explanation": (
            "This is the graph from the worked example: vertices $A,B,C,D$ and edges $AB$, $AC$, $BC$, $BD$, $CD$. "
            "$B$ and $C$ each meet three edges, so they have degree 3; $A$ and $D$ have degree 2. The degrees add "
            "to $10=2\\times5$ edges. Row $A$ of the adjacency matrix is $(0,1,1,0)$ because $A$ is joined to $B$ "
            "and $C$ only. A walk of length 3 from $A$ to $B$, such as $A\\to C\\to D\\to B$, uses three edges."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "Degrees: A 2, B 3, C 3, D 2",
            "points": [{"name": "A", "x": 0, "y": 2, "label": "A (deg 2)"}, {"name": "B", "x": 2, "y": 4, "label": "B (deg 3)"},
                       {"name": "C", "x": 2, "y": 0, "label": "C (deg 3)"}, {"name": "D", "x": 4, "y": 2, "label": "D (deg 2)"}],
            "segments": [{"start": "A", "end": "B"}, {"start": "A", "end": "C"}, {"start": "B", "end": "C"},
                         {"start": "B", "end": "D"}, {"start": "C", "end": "D"}],
        }],
    },
    "graph-algorithms": {
        "visual_explanation": (
            "The network from the worked example, with each weight on its edge (not drawn to scale). The thick pink "
            "edges $DE\\ (2)$, $BC\\ (3)$, $AC\\ (4)$ and $CE\\ (5)$ are the minimum spanning tree: they reach all "
            "five vertices with $5-1=4$ edges and total weight 14. Adding any grey edge would close a cycle. "
            "$D$ and $E$ are the only odd vertices, so the Chinese postman route repeats $DE$: $44+2=46$."
        ),
        "diagrams": [{
            "kind": "geometry", "title": "Minimum spanning tree (pink), total weight 14",
            "points": [{"name": "A", "x": 0, "y": 2}, {"name": "B", "x": 3, "y": 4}, {"name": "C", "x": 3, "y": 0},
                       {"name": "D", "x": 5.5, "y": 2}, {"name": "E", "x": 8, "y": 2}],
            "segments": [
                {"start": "D", "end": "E", "label": "2", "style": "thick", "colour": "pink", "to_scale": False},
                {"start": "B", "end": "C", "label": "3", "style": "thick", "colour": "pink", "to_scale": False},
                {"start": "A", "end": "C", "label": "4", "style": "thick", "colour": "pink", "to_scale": False},
                {"start": "C", "end": "E", "label": "5", "style": "thick", "colour": "pink", "to_scale": False},
                {"start": "B", "end": "D", "label": "6", "colour": "slate", "to_scale": False},
                {"start": "A", "end": "B", "label": "7", "colour": "slate", "to_scale": False},
                {"start": "C", "end": "D", "label": "8", "colour": "slate", "to_scale": False},
                {"start": "B", "end": "E", "label": "9", "colour": "slate", "to_scale": False},
            ],
        }, {
            "kind": "flowchart", "title": "The Chinese postman problem",
            "steps": [
                "Find the degree of every vertex",
                "List the odd vertices (there is always an even number of them)",
                "Pair them up; with 4 odd vertices, try all 3 pairings",
                "Add the shortest path for each pair and pick the smallest extra",
                "Route length = total weight of all edges + that extra",
            ],
        }],
    },
}


def with_picture(slug: str, content: NoteContent) -> NoteContent:
    """The page with its "Picture it" diagrams built and its explanation
    text replaced by the one describing them (unchanged if it has none)."""
    picture = PICTURES.get(slug)
    if picture is None:
        return content
    return content.model_copy(
        update={
            "diagrams": build_note_diagrams(picture["diagrams"]),
            "visual_explanation": picture["visual_explanation"],
        }
    )
