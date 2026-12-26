"""Turns Newton's diagram REQUESTS (what to draw) into exact, to-scale
diagram data (what is drawn) for the notes' "Picture it" section.

Same principle as graph_service.py: the LLM never supplies a number that
ends up on the picture. Curves are sampled from the parsed expression,
intersections are found numerically, histogram heights are frequency
densities computed from the classes, box-plot quartiles use the Edexcel
discrete-data rule on the raw data, and stem rows are built from the data.
Anything that can't be built raises DiagramError with a message Newton can
act on in its revision pass.
"""
from __future__ import annotations

import math

import numpy as np
import sympy
from sympy import symbols

from app.schemas.notes import (
    ComputedBar,
    ComputedBox,
    ComputedInterval,
    ComputedNumberLinePoint,
    ComputedShade,
    ComputedStemRow,
    DiagramPoint,
    NoteDiagram,
)
from app.services import note_figures
from app.services.graph_service import build_function_graphs
from app.tools.sympy_tools import _safe_parse

_X = symbols("x")
_SHADE_SAMPLES = 240


class DiagramError(ValueError):
    pass


def build_note_diagrams(raw: list[dict] | None) -> list[NoteDiagram]:
    diagrams = []
    for i, item in enumerate(raw or []):
        try:
            diagram = NoteDiagram.model_validate(item)
            _check_plain_labels(diagram)
            diagrams.append(_BUILDERS[diagram.kind](diagram))
        except (DiagramError, note_figures.FigureError) as exc:
            raise DiagramError(f"diagrams[{i}] ({item.get('kind', '?')}): {exc}") from exc
        except Exception as exc:  # noqa: BLE001 - surface any bad spec as a fixable issue
            raise DiagramError(f"diagrams[{i}] ({(item or {}).get('kind', '?')}) is invalid: {exc}") from exc
    return diagrams


def _check_plain_labels(d: NoteDiagram) -> None:
    """Labels are drawn as SVG text, which can't typeset LaTeX — they must
    be plain text with Unicode maths symbols (titles/captions/steps are
    rendered as maths and may use LaTeX)."""
    labels = (
        [f.label for f in d.functions]
        + [p.label for p in d.marked_points]
        + [p.label for p in d.line_points]
        + [iv.label for iv in d.intervals]
        + [s.label for s in d.shade]
        + [s.label for s in d.series]
        + [d.x_label, d.key]
        + note_figures.labels_of(d)
    )
    for label in labels:
        # one "$" is a currency sign ("$40"); two or more, or a backslash, means LaTeX
        if label.count("$") >= 2 or "\\" in label:
            raise DiagramError(
                f"label {label!r} must be plain text with Unicode symbols (e.g. 'y = x² − 4', '√72', 'x ≤ 3'), not LaTeX"
            )


# ---------------------------------------------------------------- graphs


def _without_abs(expression: str) -> str:
    """The graph builder can't differentiate Abs (it looks for turning
    points), so |f(x)| is rewritten as the equal sqrt(f(x)**2)."""
    if "Abs" not in expression:
        return expression
    try:
        expr = _safe_parse(expression)
    except Exception:  # noqa: BLE001 - reported by the caller
        return expression
    return str(expr.replace(sympy.Abs, lambda a: sympy.sqrt(a**2)))


def _function_graph(d: NoteDiagram) -> NoteDiagram:
    if not d.functions:
        raise DiagramError("a function_graph needs at least one function")
    d = d.model_copy(
        update={"functions": [f.model_copy(update={"expression": _without_abs(f.expression)}) for f in d.functions]}
    )
    x_window = (d.x_min, d.x_max) if d.x_min is not None and d.x_max is not None else None
    y_window = (d.y_min, d.y_max) if d.y_min is not None and d.y_max is not None else None
    if x_window and x_window[0] >= x_window[1] or y_window and y_window[0] >= y_window[1]:
        raise DiagramError("window minimum must be less than maximum")

    funcs = []
    for f in d.functions:
        try:
            expr = _safe_parse(f.expression)
        except Exception as exc:  # noqa: BLE001
            raise DiagramError(f"cannot parse expression {f.expression!r} (use SymPy syntax like x**2 - 3*x)") from exc
        if expr.free_symbols - {_X}:
            raise DiagramError(f"{f.expression!r} must be a function of x only")
        funcs.append(sympy.lambdify(_X, expr, modules=["numpy"]))

    spec = build_function_graphs(
        [{"expression": f.expression, "label": f.label or f.expression} for f in d.functions],
        "x",
        x_window=x_window,
        y_window=y_window,
    )
    if spec is None or len(spec.curves) != len(d.functions):
        raise DiagramError("one or more functions could not be plotted")
    x_min, x_max, y_min, y_max = spec.x_min, spec.x_max, spec.y_min, spec.y_max

    intersections: list[DiagramPoint] = []
    if d.show_intersections and len(funcs) >= 2:
        for i in range(len(funcs)):
            for j in range(i + 1, len(funcs)):
                for x in _roots_of(lambda t, a=funcs[i], b=funcs[j]: a(t) - b(t), x_min, x_max):
                    y = _val(funcs[i], x)
                    if math.isfinite(y) and y_min <= y <= y_max:
                        intersections.append(DiagramPoint(x=x, y=y, label=f"({_fmt(x)}, {_fmt(y)})"))

    shades: list[ComputedShade] = []
    for s in d.shade:
        if not 0 <= s.curve < len(funcs):
            raise DiagramError(f"shade.curve {s.curve} is not a valid function index")
        lo = max(x_min, s.x_from) if s.x_from is not None else x_min
        hi = min(x_max, s.x_to) if s.x_to is not None else x_max
        if lo >= hi:
            raise DiagramError("shade x-range is empty inside the plotted window")
        xs = np.linspace(lo, hi, _SHADE_SAMPLES)
        top = [_clip(_val(funcs[s.curve], x), y_min, y_max) for x in xs]
        if s.side == "above":
            other = [y_max] * len(xs)
        elif s.side == "below":
            other = [y_min] * len(xs)
        elif s.side == "to_axis":
            other = [_clip(0.0, y_min, y_max)] * len(xs)
        else:
            if s.other_curve is None or not 0 <= s.other_curve < len(funcs):
                raise DiagramError("a 'between' shade needs a valid other_curve index")
            other = [_clip(_val(funcs[s.other_curve], x), y_min, y_max) for x in xs]
        pts = [(float(x), y) for x, y in zip(xs, top) if math.isfinite(y)]
        back = [(float(x), y) for x, y in zip(xs, other) if math.isfinite(y)]
        if len(pts) < 2 or len(back) < 2:
            raise DiagramError("shaded region is undefined over its x-range")
        shades.append(ComputedShade(points=[[x, y] for x, y in pts + back[::-1]], label=s.label))

    for line in d.overlay_lines:
        note_figures._check_colour(line.colour, "overlay line")
        for x, y in ((line.x1, line.y1), (line.x2, line.y2)):
            if not (x_min - 1e-9 <= x <= x_max + 1e-9 and y_min - 1e-9 <= y <= y_max + 1e-9):
                raise DiagramError(f"overlay line end ({_fmt(x)}, {_fmt(y)}) is outside the plotted window")

    graph = spec.model_dump()
    graph["x_degrees"] = d.x_degrees
    for f, curve in zip(d.functions, graph["curves"]):
        _label_root_behaviour(f.expression, curve, x_min, x_max)
        _exact_vertical_asymptotes(f.expression, curve, x_min, x_max)
        if d.features is not None:
            keep = set(d.features)
            if "roots" not in keep:
                curve["roots"] = []
            if "turning_points" not in keep:
                curve["turning_points"] = []
            if "y_intercept" not in keep:
                curve["y_intercept"] = None
            if "asymptotes" not in keep:
                curve["asymptotes"] = []
    return d.model_copy(update={"graph": graph, "intersections": intersections, "shade_polygons": shades})


def _label_root_behaviour(expression: str, curve: dict, x_min: float, x_max: float) -> None:
    """For a polynomial, replace the numeric root markers with exact ones
    labelled by what the curve does there: an odd-power factor CROSSES the
    x-axis (a cubed factor crosses with a flat point of inflection); an
    even-power factor only TOUCHES it (and bounces back). A touching root is
    also a turning point, so its separate turning-point label is dropped."""
    try:
        poly = sympy.Poly(_safe_parse(expression), _X)
        if poly.degree() < 1:
            return
        real_roots = {r: m for r, m in sympy.roots(poly).items() if r.is_real}
    except Exception:  # noqa: BLE001 - not a polynomial (or unsolvable): keep the numeric roots
        return
    if not real_roots:
        return
    roots = []
    touching = []
    for r, mult in sorted(real_roots.items(), key=lambda kv: float(kv[0])):
        x = float(r)
        if not x_min <= x <= x_max:
            continue
        coords = f"({_fmt(x)}, 0)"
        if mult % 2 == 0:
            label = f"touches {coords}"
            touching.append(x)
        elif mult >= 3:
            label = f"crosses, flattening {coords}"
        else:
            label = f"crosses {coords}"
        roots.append({"x": x, "y": 0.0, "label": label})
    curve["roots"] = roots
    curve["turning_points"] = [
        t for t in curve["turning_points"] if not any(abs(t["x"] - x) < 1e-6 and abs(t["y"]) < 1e-6 for x in touching)
    ]


def _exact_vertical_asymptotes(expression: str, curve: dict, x_min: float, x_max: float) -> None:
    """Vertical asymptotes from the formula itself: real x where the
    denominator is zero and the function really blows up (a removable hole
    like (x^2-1)/(x-1) at x = 1 is not one). The numeric gap-based finder
    misses steep cases such as 2/x^2, so these replace its vertical ones."""
    try:
        expr = _safe_parse(expression)
        # write sec, cosec, cot and tan as fractions so their poles show up in a denominator
        expr = expr.replace(sympy.sec, lambda a: 1 / sympy.cos(a)).replace(sympy.csc, lambda a: 1 / sympy.sin(a))
        expr = expr.replace(sympy.cot, lambda a: sympy.cos(a) / sympy.sin(a)).replace(sympy.tan, lambda a: sympy.sin(a) / sympy.cos(a))
        expr = sympy.together(expr)
        _, den = sympy.fraction(expr)
        if not den.has(_X):
            return
        poles = []
        try:
            candidates = list(sympy.Poly(den, _X).real_roots())
        except sympy.PolynomialError:
            # not a polynomial denominator (sec x, cot x, 1/sin 2x, ...): ask
            # SymPy for the singularities inside the window instead
            found = sympy.calculus.util.singularities(expr, _X, sympy.Interval(x_min, x_max))
            if not isinstance(found, sympy.FiniteSet):
                return
            candidates = list(found)
        for r in candidates:
            x = float(r)
            if not x_min <= x <= x_max or any(abs(x - p) < 1e-9 for p in poles):
                continue
            if sympy.limit(expr, _X, r, "+").is_infinite or sympy.limit(expr, _X, r, "-").is_infinite:
                poles.append(x)
    except Exception:  # noqa: BLE001 - can't analyse the formula: keep the numeric result
        return
    horizontal = [a for a in curve["asymptotes"] if a["kind"] == "horizontal"]
    curve["asymptotes"] = [{"kind": "vertical", "value": x, "label": f"x = {_fmt(x)}"} for x in poles] + horizontal


def _function_grid(d: NoteDiagram) -> NoteDiagram:
    if not 2 <= len(d.panels) <= 4:
        raise DiagramError("a function_grid needs 2-4 panels")
    built = []
    for i, panel in enumerate(d.panels):
        if panel.kind != "function_graph":
            raise DiagramError(f"panel {i} must be a function_graph")
        _check_plain_labels(panel)
        try:
            built.append(_function_graph(panel))
        except DiagramError as exc:
            raise DiagramError(f"panel {i}: {exc}") from exc
    return d.model_copy(update={"panels": built})


def _roots_of(fn, lo: float, hi: float) -> list[float]:
    xs = np.linspace(lo, hi, 2001)
    ys = [_val(fn, x) for x in xs]
    roots: list[float] = []
    for k in range(len(xs) - 1):
        a, b, fa, fb = xs[k], xs[k + 1], ys[k], ys[k + 1]
        if not (math.isfinite(fa) and math.isfinite(fb)):
            continue
        if fa == 0:
            roots.append(float(a))
        elif fa * fb < 0 and abs(fa) < 1e6 and abs(fb) < 1e6:
            for _ in range(50):
                m = (a + b) / 2
                fm = _val(fn, m)
                if fa * fm <= 0:
                    b = m
                else:
                    a, fa = m, fm
            roots.append(float((a + b) / 2))
    deduped: list[float] = []
    for r in roots:
        if not any(abs(r - e) < 1e-6 for e in deduped):
            deduped.append(r)
    return deduped


def _val(fn, x: float) -> float:
    try:
        with np.errstate(all="ignore"):
            v = complex(fn(x))
        return v.real if abs(v.imag) < 1e-9 and math.isfinite(v.real) else float("nan")
    except Exception:  # noqa: BLE001 - undefined at this point
        return float("nan")


def _clip(y: float, lo: float, hi: float) -> float:
    return y if not math.isfinite(y) else min(max(y, lo), hi)


# ---------------------------------------------------------- number lines


def _exact(value: str) -> float:
    try:
        v = float(sympy.N(_safe_parse(value)))
    except Exception as exc:  # noqa: BLE001
        raise DiagramError(f"cannot evaluate {value!r} as a number") from exc
    if not math.isfinite(v):
        raise DiagramError(f"{value!r} is not a finite real number")
    return v


def _nice_step(rough: float) -> float:
    if rough <= 0:
        return 1.0
    mag = 10 ** math.floor(math.log10(rough))
    r = rough / mag
    return (1 if r < 1.5 else 2 if r < 3 else 5 if r < 7 else 10) * mag


def _number_line(d: NoteDiagram) -> NoteDiagram:
    if not d.line_points and not d.intervals:
        raise DiagramError("a number_line needs line_points and/or intervals")
    points = [ComputedNumberLinePoint(value=_exact(p.value), label=p.label or p.value, open=p.open) for p in d.line_points]
    intervals = []
    for iv in d.intervals:
        start = _exact(iv.start) if iv.start is not None else None
        end = _exact(iv.end) if iv.end is not None else None
        if start is not None and end is not None and start >= end:
            raise DiagramError(f"interval start {iv.start} must be less than end {iv.end}")
        intervals.append(
            ComputedInterval(start=start, end=end, include_start=iv.include_start, include_end=iv.include_end, label=iv.label)
        )
    values = [p.value for p in points] + [v for iv in intervals for v in (iv.start, iv.end) if v is not None]
    if not values:
        raise DiagramError("a number_line needs at least one finite value")
    lo, hi = min(values), max(values)
    span = hi - lo
    # a margin that suits the scale of the values: whole units for spread-out
    # values, but a close-up for values only a fraction apart (e.g. 8.35-8.45)
    pad = max(span * 0.15, min(1.0, span * 0.6)) if span > 0 else 1.0
    open_ended = any(iv.start is None or iv.end is None for iv in intervals)
    if open_ended:
        pad *= 2
    step = _nice_step((span + 2 * pad) / 8)
    line_min = math.floor((lo - pad) / step + 1e-9) * step
    line_max = math.ceil((hi + pad) / step - 1e-9) * step
    return d.model_copy(
        update={"number_line_points": points, "number_line_intervals": intervals, "line_min": line_min, "line_max": line_max}
    )


# ------------------------------------------------------------ statistics


def _histogram(d: NoteDiagram) -> NoteDiagram:
    if not d.classes:
        raise DiagramError("a histogram needs classes")
    classes = sorted(d.classes, key=lambda c: c.lower)
    for prev, cur in zip(classes, classes[1:]):
        if abs(prev.upper - cur.lower) > 1e-9:
            raise DiagramError(
                f"classes must be continuous: {prev.upper} then {cur.lower} — use class boundaries (e.g. 9.5, 19.5)"
            )
    bars = []
    for c in classes:
        if c.upper <= c.lower or c.frequency < 0:
            raise DiagramError(f"bad class {c.lower}-{c.upper} (frequency {c.frequency})")
        bars.append(
            ComputedBar(lower=c.lower, upper=c.upper, frequency=c.frequency, frequency_density=c.frequency / (c.upper - c.lower))
        )
    return d.model_copy(update={"bars": bars})


def edexcel_quantile(sorted_data: list[float], p: float) -> float:
    """Edexcel discrete-data rule: position = n*p; if a whole number, take the
    mean of that value and the next; otherwise round up and take that value."""
    n = len(sorted_data)
    pos = n * p
    if abs(pos - round(pos)) < 1e-9:
        k = int(round(pos))
        if k == 0:
            return sorted_data[0]
        if k >= n:
            return sorted_data[-1]
        return (sorted_data[k - 1] + sorted_data[k]) / 2
    return sorted_data[math.ceil(pos) - 1]


def _box_plot(d: NoteDiagram) -> NoteDiagram:
    if not d.series:
        raise DiagramError("a box_plot needs at least one series")
    boxes = []
    for s in d.series:
        if len(s.data) < 4:
            raise DiagramError(f"series {s.label!r} needs at least 4 data values")
        data = sorted(s.data)
        q1, med, q3 = (edexcel_quantile(data, p) for p in (0.25, 0.5, 0.75))
        outliers: list[float] = []
        inliers = data
        if s.outlier_k is not None:
            iqr = q3 - q1
            low_f, high_f = q1 - s.outlier_k * iqr, q3 + s.outlier_k * iqr
            outliers = [v for v in data if v < low_f or v > high_f]
            inliers = [v for v in data if low_f <= v <= high_f]
        boxes.append(
            ComputedBox(
                label=s.label, low_whisker=inliers[0], q1=q1, median=med, q3=q3, high_whisker=inliers[-1], outliers=outliers
            )
        )
    return d.model_copy(update={"boxes": boxes})


def _stem_and_leaf(d: NoteDiagram) -> NoteDiagram:
    if len(d.data) < 3:
        raise DiagramError("a stem_and_leaf needs at least 3 data values")
    if d.stem_unit <= 0:
        raise DiagramError("stem_unit must be positive")
    leaf_unit = d.stem_unit / 10
    rows: dict[int, list[int]] = {}
    for v in sorted(d.data):
        stem = math.floor(v / d.stem_unit + 1e-9)
        leaf = round((v - stem * d.stem_unit) / leaf_unit)
        if not 0 <= leaf <= 9 or abs(stem * d.stem_unit + leaf * leaf_unit - v) > 1e-6:
            raise DiagramError(f"{v} doesn't fit stem unit {d.stem_unit} (one-digit leaves)")
        rows.setdefault(stem, []).append(leaf)
    lo, hi = min(rows), max(rows)
    stem_rows = [ComputedStemRow(stem=s, leaves=rows.get(s, [])) for s in range(lo, hi + 1)]
    return d.model_copy(update={"stem_rows": stem_rows})


def _flowchart(d: NoteDiagram) -> NoteDiagram:
    if len(d.steps) < 2:
        raise DiagramError("a flowchart needs at least 2 steps")
    return d


def _fmt(v: float) -> str:
    r = round(v, 3)
    return str(int(round(r))) if abs(r - round(r)) < 1e-9 else f"{r:g}"


_BUILDERS = {
    "function_graph": _function_graph,
    "function_grid": _function_grid,
    "number_line": _number_line,
    "histogram": _histogram,
    "box_plot": _box_plot,
    "stem_and_leaf": _stem_and_leaf,
    "flowchart": _flowchart,
    **note_figures.BUILDERS,
}


# ------------------------------------------------- plain-text description

DRAWING_CONVENTIONS = (
    "How the app draws these (nothing else is drawn): diagrams are stacked one under another, then "
    "the explanation text. function_graph: solid coloured curves on gridded, numbered axes; dashed "
    "curve only where 'dashed' is set; roots, y-intercepts and turning points are dots with coordinate "
    "labels (on polynomial curves each x-axis root is labelled 'crosses (a, 0)', 'touches (a, 0)' or "
    "'crosses, flattening (a, 0)'); asymptotes are dashed red lines; shaded regions are translucent "
    "fills; marked points and intersections are pink dots with labels. function_grid: 2-4 small titled "
    "graphs in a 2-column grid (one column on phones), each drawn like a function_graph. number_line: "
    "numbered line with arrowheads; points are "
    "dots (filled = included, hollow = excluded) with a dotted guide up to their label; intervals are "
    "coloured bars above the line with filled/hollow end dots. histogram: bars on a numbered x-axis "
    "of class boundaries, y-axis 'Frequency density', 'f = ...' written inside wide bars. box_plot: "
    "box from Q1 to Q3, thick median line, whiskers with end caps, outliers as pink crosses, plus a "
    "table of the five values and outliers underneath. stem_and_leaf: stem | leaves table with key. "
    "flowchart: numbered boxes with down arrows (and a 'back to step 1' note if cyclic). "
    "Overlay lines on a function_graph are thin straight lines (dashed or with an arrowhead if set) with "
    "their label beside them. geometry/triangle: drawn to one equal scale (a 2:1 length really looks "
    "twice as long), y upwards; points are small dots with their letter outside the shape; segments "
    "are lines (coloured ones thicker) with their label beside the middle of the side, outside the "
    "shape; polygons are translucent fills; angle marks are small arcs (or a small square for a right "
    "angle) with the label just inside the angle; a triangle has its first two vertices along the "
    "bottom and the third above. venn: overlapping circles inside a rectangle labelled ξ, set names "
    "beside the circles, each region's label in that region, shaded regions tinted. tree: branches "
    "fan out left to right with probabilities on the branches and each outcome's path probability at "
    "the end (factor tree: top-down, primes circled). scatter: dots on numbered axes; a least-squares "
    "line drawn across if requested; joined-up points form a polyline; guides are dashed reading lines. "
    "bar_chart: vertical bars with the value above each, highlighted bars in pink. dot_plot: stacked "
    "dots above a numbered line, one row per series, with mean/median/mode marked by labelled "
    "triangles under the line. bar_model: horizontal bars split into proportional labelled parts."
)


def describe_diagram(d: NoteDiagram) -> str:
    """Exact facts about what was drawn, for checking the explanation text."""
    head = f"[{d.kind}] title={d.title!r}"
    if d.kind == "function_graph" and d.graph:
        g = d.graph
        parts = [f"window x {_fmt(g['x_min'])}..{_fmt(g['x_max'])}, y {_fmt(g['y_min'])}..{_fmt(g['y_max'])}"]
        for f, c in zip(d.functions, g["curves"]):
            feats = [p["label"] for p in c["roots"] + c["turning_points"]]
            if c.get("y_intercept"):
                feats.append("y-int " + c["y_intercept"]["label"])
            feats += [a["label"] for a in c["asymptotes"]]
            parts.append(f"curve y={f.expression} ({'dashed' if f.dashed else 'solid'}) features: {', '.join(feats) or 'none'}")
        parts += [f"intersection {p.label}" for p in d.intersections]
        parts += [
            f"{'dashed ' if o.dashed else ''}{'arrow' if o.arrow else 'line'} from ({_fmt(o.x1)}, {_fmt(o.y1)}) "
            f"to ({_fmt(o.x2)}, {_fmt(o.y2)})" + (f" labelled {o.label!r}" if o.label else "")
            for o in d.overlay_lines
        ]
        parts += [f"marked point {p.label} at ({_fmt(p.x)}, {_fmt(p.y)})" for p in d.marked_points]
        parts += [
            f"shade {s.side} curve {s.curve}{'' if s.other_curve is None else f' and curve {s.other_curve}'} "
            f"for x in [{_fmt(s.x_from) if s.x_from is not None else 'left edge'}, {_fmt(s.x_to) if s.x_to is not None else 'right edge'}]"
            for s in d.shade
        ]
        return head + "; " + "; ".join(parts)
    if d.kind == "function_grid":
        return head + "; small graphs in a 2-column grid: " + " | ".join(
            f"panel {i + 1}: {describe_diagram(p)}" for i, p in enumerate(d.panels)
        )
    if d.kind == "number_line":
        pts = [f"{p.label}={_fmt(p.value)} ({'hollow' if p.open else 'filled'})" for p in d.number_line_points]
        ivs = [
            f"interval {iv.label!r}: {('-inf' if iv.start is None else _fmt(iv.start))} "
            f"({'incl' if iv.include_start else 'excl'}) to {('+inf' if iv.end is None else _fmt(iv.end))} "
            f"({'incl' if iv.include_end else 'excl'})"
            for iv in d.number_line_intervals
        ]
        return head + f"; line {_fmt(d.line_min)}..{_fmt(d.line_max)}; points: {', '.join(pts) or 'none'}; {'; '.join(ivs)}"
    if d.kind == "histogram":
        bars = [f"{_fmt(b.lower)}-{_fmt(b.upper)} (width {_fmt(b.upper - b.lower)}, f={_fmt(b.frequency)}, fd={_fmt(b.frequency_density)})" for b in d.bars]
        return head + "; bars: " + "; ".join(bars)
    if d.kind == "box_plot":
        boxes = [
            f"{b.label}: whiskers {_fmt(b.low_whisker)}..{_fmt(b.high_whisker)}, Q1={_fmt(b.q1)}, median={_fmt(b.median)}, "
            f"Q3={_fmt(b.q3)}, outliers={[_fmt(o) for o in b.outliers]}"
            for b in d.boxes
        ]
        return head + "; " + "; ".join(boxes)
    if d.kind == "stem_and_leaf":
        rows = [f"{r.stem}|{''.join(map(str, r.leaves))}" for r in d.stem_rows]
        return head + f"; rows: {'  '.join(rows)}; key={d.key!r}"
    if d.kind in note_figures.BUILDERS:
        return note_figures.describe(d)
    return head + f"; steps: {d.steps}; cyclic={d.cyclic}"
