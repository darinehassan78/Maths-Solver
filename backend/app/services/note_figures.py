"""Builders for the non-graph "Picture it" diagrams: geometry (and solved
triangles), Venn diagrams, probability/factor trees, scatter graphs, bar
charts (incl. binomial distributions), dot plots and bar models.

Same rule as note_diagrams.py: whoever writes the note only says WHAT to
draw; every drawn number is computed or checked here. Geometry is drawn to
one equal scale from real coordinates, and a numeric label on a side or an
angle must match the true length/size (to the precision the label is written
to), so a picture can't claim "12 cm" for a side that is really 9 long.
"""
from __future__ import annotations

import math
import re
from fractions import Fraction
from statistics import mean, median, multimode, pstdev

import sympy

from app.schemas.notes import CategoryValue, NoteDiagram

COLOURS = {"ink", "blue", "pink", "magenta", "green", "orange", "purple", "teal", "red", "amber", "slate"}
_NUMBER = re.compile(r"^\s*(-?\d+(?:\.(\d+))?)\s*(°|mm|cm|km|m|units?|)\s*$")


class FigureError(ValueError):
    pass


def _fmt(v: float) -> str:
    r = round(v, 3)
    return str(int(round(r))) if abs(r - round(r)) < 1e-9 else f"{r:g}"


def _check_colour(colour: str, where: str) -> None:
    if colour not in COLOURS:
        raise FigureError(f"{where}: colour {colour!r} must be one of {sorted(COLOURS)}")


def _numeric_label(label: str) -> tuple[float, int, str] | None:
    """'12 cm' -> (12.0, 0 decimals, 'cm'); '35°' -> (35.0, 0, '°'); 'x' -> None."""
    m = _NUMBER.match(label)
    if not m:
        return None
    return float(m.group(1)), len(m.group(2) or ""), m.group(3)


def _matches(true_value: float, label: str) -> bool:
    parsed = _numeric_label(label)
    if parsed is None:
        return True
    value, decimals, _ = parsed
    return abs(value - true_value) <= 0.5 * 10 ** (-decimals) + 1e-9


# --------------------------------------------------------------- geometry


def _angle_between(vx: float, vy: float, ax: float, ay: float, bx: float, by: float) -> float:
    a = math.atan2(ay - vy, ax - vx)
    b = math.atan2(by - vy, bx - vx)
    d = abs(math.degrees(a - b)) % 360
    return 360 - d if d > 180 else d


def build_geometry(d: NoteDiagram) -> NoteDiagram:
    if not d.points:
        raise FigureError("a geometry diagram needs points")
    pts: dict[str, tuple[float, float]] = {}
    for p in d.points:
        if p.name in pts:
            raise FigureError(f"point name {p.name!r} is used twice")
        if not (math.isfinite(p.x) and math.isfinite(p.y)):
            raise FigureError(f"point {p.name!r} has a non-finite coordinate")
        _check_colour(p.colour, f"point {p.name}")
        if not 0.5 <= p.size <= 4:
            raise FigureError(f"point {p.name!r} size must be between 0.5 and 4")
        pts[p.name] = (p.x, p.y)

    def get(name: str, where: str) -> tuple[float, float]:
        if name not in pts:
            raise FigureError(f"{where} refers to unknown point {name!r}")
        return pts[name]

    segments = []
    for s in d.segments:
        _check_colour(s.colour, f"segment {s.start}{s.end}")
        (x1, y1), (x2, y2) = get(s.start, "segment"), get(s.end, "segment")
        length = math.hypot(x2 - x1, y2 - y1)
        if length < 1e-9:
            raise FigureError(f"segment {s.start}{s.end} has zero length")
        if s.to_scale and not _matches(length, s.label):
            raise FigureError(f"segment {s.start}{s.end} is labelled {s.label!r} but is {_fmt(length)} long — draw it to scale")
        segments.append({"x1": x1, "y1": y1, "x2": x2, "y2": y2, "label": s.label, "style": s.style,
                         "colour": s.colour, "length": length, "name": f"{s.start}{s.end}"})

    polygons = []
    for poly in d.polygons:
        _check_colour(poly.colour, "polygon")
        if len(poly.points) < 3:
            raise FigureError("a polygon needs at least 3 points")
        polygons.append({"points": [list(get(n, "polygon")) for n in poly.points], "colour": poly.colour})

    circles = []
    for c in d.circles:
        _check_colour(c.colour, "circle")
        cx, cy = get(c.center, "circle")
        if c.through is not None:
            tx, ty = get(c.through, "circle")
            r = math.hypot(tx - cx, ty - cy)
        elif c.radius is not None:
            r = c.radius
        else:
            raise FigureError("a circle needs a radius or a 'through' point")
        if r <= 0:
            raise FigureError("circle radius must be positive")
        circles.append({"cx": cx, "cy": cy, "r": r, "dashed": c.dashed, "colour": c.colour})

    angles = []
    for a in d.angles:
        _check_colour(a.colour, f"angle at {a.at}")
        (vx, vy), (ax, ay), (bx, by) = get(a.at, "angle"), get(a.start, "angle"), get(a.end, "angle")
        size = _angle_between(vx, vy, ax, ay, bx, by)
        if a.right and abs(size - 90) > 0.05:
            raise FigureError(f"angle {a.start}{a.at}{a.end} is marked as a right angle but is {_fmt(size)}°")
        if not _matches(size, a.label):
            raise FigureError(f"angle {a.start}{a.at}{a.end} is labelled {a.label!r} but is {_fmt(size)}° — draw it to scale")
        angles.append({"x": vx, "y": vy, "ax": ax, "ay": ay, "bx": bx, "by": by, "label": a.label,
                       "right": a.right, "colour": a.colour, "size": size, "name": f"{a.start}{a.at}{a.end}"})

    texts = []
    for t in d.texts:
        _check_colour(t.colour, "text")
        texts.append({"x": t.x, "y": t.y, "text": t.text, "colour": t.colour})

    xs = [x for x, _ in pts.values()] + [t["x"] for t in texts]
    ys = [y for _, y in pts.values()] + [t["y"] for t in texts]
    for c in circles:
        xs += [c["cx"] - c["r"], c["cx"] + c["r"]]
        ys += [c["cy"] - c["r"], c["cy"] + c["r"]]
    if d.axes:
        xs.append(0.0)
        ys.append(0.0)
    geo = {
        "points": [
            {"name": p.name, "x": p.x, "y": p.y, "label": p.name if p.label is None else p.label, "dot": p.dot,
             "colour": p.colour, "size": p.size}
            for p in d.points
        ],
        "segments": segments,
        "polygons": polygons,
        "circles": circles,
        "angles": angles,
        "texts": texts,
        "axes": d.axes,
        "x_min": min(xs), "x_max": max(xs), "y_min": min(ys), "y_max": max(ys),
    }
    return d.model_copy(update={"geo": geo})


# --------------------------------------------------------------- triangle


def _side_key(sides: dict[str, float], u: str, v: str) -> float | None:
    return sides.get(u + v, sides.get(v + u))


def solve_triangle(vertices: list[str], sides_in: dict[str, float], angles_in: dict[str, float]) -> tuple[dict, dict]:
    """Returns ({vertex: angle°}, {vertex: opposite side length}) for the
    triangle fixed by the given sides/angles, or raises FigureError."""
    A, B, C = vertices
    opp_pair = {A: (B, C), B: (A, C), C: (A, B)}
    for key in sides_in:
        if len(key) != 2 or set(key) - set(vertices) or key[0] == key[1]:
            raise FigureError(f"side {key!r} must name two of the vertices {vertices}")
    for key in angles_in:
        if key not in vertices:
            raise FigureError(f"angle {key!r} must be one of the vertices {vertices}")
    side = {v: _side_key(sides_in, *opp_pair[v]) for v in vertices}  # side opposite each vertex
    ang = {v: angles_in.get(v) for v in vertices}
    if any(s is not None and s <= 0 for s in side.values()) or any(a is not None and not 0 < a < 180 for a in ang.values()):
        raise FigureError("sides must be positive and angles between 0° and 180°")

    known_a = [v for v in vertices if ang[v] is not None]
    if len(known_a) == 3 and abs(sum(ang.values()) - 180) > 1e-6:
        raise FigureError("the three angles must add up to 180°")
    if len(known_a) == 2:
        missing = next(v for v in vertices if ang[v] is None)
        ang[missing] = 180 - sum(ang[v] for v in known_a)
        if ang[missing] <= 0:
            raise FigureError("the two given angles add up to 180° or more")
    known_s = [v for v in vertices if side[v] is not None]

    rad = lambda deg: math.radians(deg)  # noqa: E731
    if all(ang[v] is not None for v in vertices):
        pair = next((v for v in known_s), None)
        if pair is None:
            raise FigureError("angles alone don't fix the size — give at least one side")
        k = side[pair] / math.sin(rad(ang[pair]))
        given = {v: side[v] for v in known_s}
        for v in vertices:
            side[v] = k * math.sin(rad(ang[v]))
        for v, s in given.items():
            if abs(side[v] - s) > 1e-6 * max(1, s):
                raise FigureError("the given sides and angles don't fit one triangle")
    elif len(known_s) == 3:
        pass
    elif len(known_s) == 2:
        u, w = known_s
        third = next(v for v in vertices if v not in known_s)
        if ang[third] is not None:  # SAS: the included angle
            side[third] = math.sqrt(side[u] ** 2 + side[w] ** 2 - 2 * side[u] * side[w] * math.cos(rad(ang[third])))
        else:
            v_known = next((v for v in (u, w) if ang[v] is not None), None)
            if v_known is None:
                raise FigureError("two sides need the angle between them (or opposite one of them)")
            other = w if v_known == u else u
            if side[v_known] < side[other] - 1e-9:
                raise FigureError("these two sides and angle fit two different triangles (ambiguous case) — give another measurement")
            s_other = side[other] * math.sin(rad(ang[v_known])) / side[v_known]
            ang[other] = math.degrees(math.asin(min(1.0, s_other)))
            ang[third] = 180 - ang[v_known] - ang[other]
            side[third] = side[v_known] * math.sin(rad(ang[third])) / math.sin(rad(ang[v_known]))
    else:
        raise FigureError("not enough measurements to fix the triangle")

    a, b, c = side[A], side[B], side[C]
    if a + b <= c + 1e-9 or a + c <= b + 1e-9 or b + c <= a + 1e-9:
        raise FigureError("these side lengths can't make a triangle (triangle inequality)")
    out_ang = {
        A: math.degrees(math.acos(max(-1, min(1, (b * b + c * c - a * a) / (2 * b * c))))),
        B: math.degrees(math.acos(max(-1, min(1, (a * a + c * c - b * b) / (2 * a * c))))),
    }
    out_ang[C] = 180 - out_ang[A] - out_ang[B]
    for v, given in angles_in.items():
        if abs(out_ang[v] - given) > 1e-4:
            raise FigureError("the given sides and angles don't fit one triangle")
    return out_ang, side


def build_triangle(d: NoteDiagram) -> NoteDiagram:
    if len(d.vertices) != 3 or len(set(d.vertices)) != 3:
        raise FigureError("a triangle needs 3 distinct vertex names, e.g. ['A', 'B', 'C']")
    ang, side = solve_triangle(d.vertices, d.side_lengths, d.angle_sizes)
    A, B, C = d.vertices
    # vertices[0] -> vertices[1] is the base along the bottom; the third vertex sits above it.
    c = side[C]
    b = side[B]
    coords = {A: (0.0, 0.0), B: (c, 0.0), C: (b * math.cos(math.radians(ang[A])), b * math.sin(math.radians(ang[A])))}
    for key, colour in d.side_colours.items():
        if len(key) != 2 or set(key) - set(d.vertices):
            raise FigureError(f"side_colours key {key!r} must name two vertices")
        _check_colour(colour, f"side {key}")
    for key in d.side_labels:
        if len(key) != 2 or set(key) - set(d.vertices):
            raise FigureError(f"side_labels key {key!r} must name two vertices")
    for key in d.angle_labels:
        if key not in d.vertices:
            raise FigureError(f"angle_labels key {key!r} must be a vertex")

    def side_label(u: str, v: str) -> str:
        return d.side_labels.get(u + v, d.side_labels.get(v + u, ""))

    def side_colour(u: str, v: str) -> str:
        return d.side_colours.get(u + v, d.side_colours.get(v + u, "ink"))

    def with_unit(label: str) -> str:
        return f"{label} {d.unit}" if d.unit and _numeric_label(label) and not _numeric_label(label)[2] else label

    others = {A: (B, C), B: (C, A), C: (A, B)}
    geo_input = NoteDiagram.model_validate(
        {
            **d.model_dump(),
            "points": [{"name": v, "x": coords[v][0], "y": coords[v][1]} for v in d.vertices],
            "segments": [
                {"start": u, "end": v, "label": with_unit(side_label(u, v)), "colour": side_colour(u, v),
                 "style": "thick" if side_colour(u, v) != "ink" else "solid"}
                for u, v in ((A, B), (B, C), (C, A))
            ],
            "polygons": [{"points": [A, B, C], "colour": "blue"}],
            "angles": [
                {"at": v, "start": others[v][0], "end": others[v][1], "label": d.angle_labels.get(v, ""),
                 "right": abs(ang[v] - 90) < 1e-6 and not d.angle_labels.get(v)}
                for v in d.vertices
                if d.angle_labels.get(v) or abs(ang[v] - 90) < 1e-6
            ],
        }
    )
    built = build_geometry(geo_input)
    geo = dict(built.geo)
    geo["triangle"] = {
        "angles": {v: ang[v] for v in d.vertices},
        "sides": {f"{u}{v}": side[w] for u, v, w in ((A, B, C), (B, C, A), (C, A, B))},
    }
    return d.model_copy(update={"geo": geo})


# ------------------------------------------------------------------- venn

_REGIONS_2 = {"A", "B", "AB", "none"}
_REGIONS_3 = {"A", "B", "C", "AB", "AC", "BC", "ABC", "none"}


def build_venn(d: NoteDiagram) -> NoteDiagram:
    if len(d.sets) not in (2, 3):
        raise FigureError("a venn diagram needs 2 or 3 sets")
    allowed = _REGIONS_2 if len(d.sets) == 2 else _REGIONS_3
    bad = [k for k in [*d.regions, *d.shade_regions] if k not in allowed]
    if bad:
        raise FigureError(f"unknown region keys {bad}; use {sorted(allowed)} (letters = sets in order, 'AB' = in A and B only)")
    stats = []
    values = {k: _numeric_label(v) for k, v in d.regions.items()}
    if d.regions and all(v is not None and not v[2] for v in values.values()):
        nums = {k: v[0] for k, v in values.items()}
        letters = "ABC"[: len(d.sets)]
        for i, name in enumerate(d.sets):
            stats.append({"set": name, "total": sum(n for k, n in nums.items() if letters[i] in k and k != "none")})
        stats.append({"set": "everything", "total": sum(nums.values())})
    return d.model_copy(update={"stats": stats})


# ------------------------------------------------------------------- tree


def _prob(text: str) -> Fraction:
    try:
        value = sympy.nsimplify(text.replace(" ", ""), rational=True)
        frac = Fraction(int(value.p), int(value.q))
    except Exception as exc:  # noqa: BLE001
        raise FigureError(f"branch probability {text!r} isn't a number like '3/5' or '0.4'") from exc
    if not 0 <= frac <= 1:
        raise FigureError(f"branch probability {text!r} is outside 0..1")
    return frac


def build_tree(d: NoteDiagram) -> NoteDiagram:
    if not d.tree:
        raise FigureError("a tree needs at least one branch")
    leaves: list[dict] = []

    def walk_prob(nodes, path, p):
        total = sum((_prob(n.prob) for n in nodes), Fraction(0))
        if total != 1:
            raise FigureError(f"branches {[n.label for n in nodes]} after {path or 'the start'} add to {total}, not 1")
        for n in nodes:
            q = p * _prob(n.prob)
            if n.children:
                walk_prob(n.children, [*path, n.label], q)
            else:
                text = str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"
                leaves.append({"path": [*path, n.label], "probability": text, "value": float(q)})

    def walk_factor(nodes, parent):
        for n in nodes:
            if not re.fullmatch(r"\d+", n.label):
                raise FigureError(f"factor tree node {n.label!r} must be a whole number")
        if parent is not None:
            product = math.prod(int(n.label) for n in nodes)
            if product != parent:
                raise FigureError(f"{' × '.join(n.label for n in nodes)} = {product}, not {parent}")
        for n in nodes:
            if n.children:
                walk_factor(n.children, int(n.label))
            else:
                if not sympy.isprime(int(n.label)):
                    raise FigureError(f"leaf {n.label} isn't prime — split it further")
                leaves.append({"path": [n.label], "prime": int(n.label)})

    if d.tree_mode == "probability":
        walk_prob(d.tree, [], Fraction(1))
    else:
        if len(d.tree) != 1:
            raise FigureError("a factor tree starts from one number")
        walk_factor(d.tree, None)
    return d.model_copy(update={"tree_leaves": leaves})


# ---------------------------------------------------------------- scatter


def build_scatter(d: NoteDiagram) -> NoteDiagram:
    if len(d.xy) < 2 or any(len(p) != 2 for p in d.xy):
        raise FigureError("a scatter needs at least 2 [x, y] points")
    xs = [p[0] for p in d.xy]
    ys = [p[1] for p in d.xy]
    fit = None
    if d.regression:
        n = len(xs)
        mx, my = sum(xs) / n, sum(ys) / n
        sxx = sum((x - mx) ** 2 for x in xs)
        syy = sum((y - my) ** 2 for y in ys)
        sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        if sxx == 0:
            raise FigureError("all x values are equal — no regression line")
        b = sxy / sxx
        fit = {"a": my - b * mx, "b": b, "r": sxy / math.sqrt(sxx * syy) if syy else 0.0, "mean_x": mx, "mean_y": my}
    guide_x = []
    if d.guides:
        if not d.connect:
            raise FigureError("guides need a joined-up graph (connect: true)")
        pts = sorted(d.xy)
        for g in d.guides:
            hit = None
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                if min(y1, y2) <= g.y <= max(y1, y2) and y1 != y2:
                    hit = x1 + (g.y - y1) * (x2 - x1) / (y2 - y1)
                    break
            if hit is None:
                raise FigureError(f"guide at y = {_fmt(g.y)} doesn't meet the graph")
            guide_x.append(hit)
    return d.model_copy(update={"fit": fit, "guide_x": guide_x})


# -------------------------------------------------------------- bar chart


def build_bar_chart(d: NoteDiagram) -> NoteDiagram:
    if d.binomial_n is not None:
        n, p = d.binomial_n, d.binomial_p
        if p is None or not 0 < p < 1 or not 1 <= n <= 30:
            raise FigureError("a binomial bar chart needs 1 <= n <= 30 and 0 < p < 1")
        bars = [CategoryValue(label=str(k), value=math.comb(n, k) * p**k * (1 - p) ** (n - k)) for k in range(n + 1)]
    else:
        if not d.categories:
            raise FigureError("a bar chart needs categories (or binomial_n and binomial_p)")
        bars = list(d.categories)
    labels = {b.label for b in bars}
    missing = [h for h in d.highlight if h not in labels]
    if missing:
        raise FigureError(f"highlight labels {missing} aren't bars")
    return d.model_copy(update={"chart_bars": bars})


# --------------------------------------------------------------- dot plot


def build_dot_plot(d: NoteDiagram) -> NoteDiagram:
    if not d.series:
        raise FigureError("a dot plot needs at least one series")
    stats = []
    for s in d.series:
        if len(s.data) < 2:
            raise FigureError(f"series {s.label!r} needs at least 2 values")
        stats.append({
            "label": s.label, "n": len(s.data), "mean": mean(s.data), "median": median(s.data),
            "mode": multimode(s.data) if len(set(s.data)) < len(s.data) else [], "sd": pstdev(s.data),
            "range": max(s.data) - min(s.data),
        })
    return d.model_copy(update={"stats": stats})


# -------------------------------------------------------------- bar model


def build_bar_model(d: NoteDiagram) -> NoteDiagram:
    if not d.model_rows:
        raise FigureError("a bar model needs at least one row")
    totals = []
    for row in d.model_rows:
        if not row.parts or any(p.value <= 0 for p in row.parts):
            raise FigureError("every bar-model part needs a positive value")
        for p in row.parts:
            _check_colour(p.colour, "bar model part")
        totals.append(sum(p.value for p in row.parts))
    return d.model_copy(update={"row_totals": totals})


BUILDERS = {
    "geometry": build_geometry,
    "triangle": build_triangle,
    "venn": build_venn,
    "tree": build_tree,
    "scatter": build_scatter,
    "bar_chart": build_bar_chart,
    "dot_plot": build_dot_plot,
    "bar_model": build_bar_model,
}


def labels_of(d: NoteDiagram) -> list[str]:
    """Every string drawn as SVG text by these kinds (must be plain text)."""
    out = [p.label or "" for p in d.points] + [s.label for s in d.segments] + [a.label for a in d.angles]
    out += [t.text for t in d.texts] + list(d.side_labels.values()) + list(d.angle_labels.values()) + d.vertices
    out += d.sets + list(d.regions.values()) + [d.y_label] + [c.label for c in d.categories] + [g.label for g in d.guides]
    out += [o.label for o in d.overlay_lines]

    def tree_labels(nodes):
        for n in nodes:
            out.extend([n.label, n.prob])
            tree_labels(n.children)

    tree_labels(d.tree)
    for row in d.model_rows:
        out.append(row.label)
        out.extend(p.label for p in row.parts)
    return out


def describe(d: NoteDiagram) -> str:
    head = f"[{d.kind}] title={d.title!r}"
    if d.kind in ("geometry", "triangle") and d.geo:
        g = d.geo
        parts = []
        if d.kind == "triangle":
            t = g["triangle"]
            parts.append("sides " + ", ".join(f"{k}={_fmt(v)}" for k, v in t["sides"].items()))
            parts.append("angles " + ", ".join(f"{k}={_fmt(v)}°" for k, v in t["angles"].items()))
            parts.append(f"drawn with {d.vertices[0]}{d.vertices[1]} along the bottom and {d.vertices[2]} above it")
        parts.append("points " + ", ".join(f"{p['name']}({_fmt(p['x'])}, {_fmt(p['y'])})" for p in g["points"]))
        parts += [
            f"segment {s['name']} length {_fmt(s['length'])} {s['style']} {s['colour']}"
            + (f" labelled {s['label']!r}" if s["label"] else "")
            for s in g["segments"]
        ]
        parts += [
            f"{'right-angle mark' if a['right'] else 'angle mark'} {a['name']} = {_fmt(a['size'])}°"
            + (f" labelled {a['label']!r}" if a["label"] else "")
            for a in g["angles"]
        ]
        parts += [f"circle centre ({_fmt(c['cx'])}, {_fmt(c['cy'])}) radius {_fmt(c['r'])}" for c in g["circles"]]
        parts += [f"shaded polygon {[(_fmt(x), _fmt(y)) for x, y in p['points']]}" for p in g["polygons"]]
        parts += [f"text {t['text']!r} at ({_fmt(t['x'])}, {_fmt(t['y'])})" for t in g["texts"]]
        if g["axes"]:
            parts.append("numbered x and y axes with a grid")
        return head + "; " + "; ".join(parts)
    if d.kind == "venn":
        regions = ", ".join(f"{k}: {v!r}" for k, v in d.regions.items())
        totals = ", ".join(f"n({s['set']})={_fmt(s['total'])}" for s in d.stats)
        return head + f"; sets {d.sets}; regions (letters = sets in order, 'AB' = A and B only) {regions}; shaded {d.shade_regions}; {totals}"
    if d.kind == "tree":
        def show(nodes, depth=0):
            return "; ".join(
                f"{'  ' * depth}{n.label}{f' (p={n.prob})' if n.prob else ''}"
                + (f" -> [{show(n.children, depth + 1)}]" if n.children else "")
                for n in nodes
            )
        leaves = "; ".join(
            f"{' then '.join(lf['path'])} = {lf['probability']}" if "probability" in lf else f"prime {lf['prime']}"
            for lf in d.tree_leaves
        )
        return head + f"; {d.tree_mode} tree: {show(d.tree)}; leaves: {leaves}"
    if d.kind == "scatter":
        out = head + f"; {len(d.xy)} points {'joined' if d.connect else 'plotted'}: {[(_fmt(x), _fmt(y)) for x, y in d.xy]}"
        if d.fit:
            out += f"; least-squares line y = {_fmt(d.fit['a'])} + {_fmt(d.fit['b'])}x, r = {_fmt(d.fit['r'])}"
        out += "".join(f"; guide from y = {_fmt(g.y)} lands at x = {_fmt(x)}" for g, x in zip(d.guides, d.guide_x))
        return out + f"; axes x={d.x_label!r} y={d.y_label!r}"
    if d.kind == "bar_chart":
        bars = ", ".join(f"{b.label}: {b.value:.4g}" for b in d.chart_bars)
        return head + f"; bars {bars}; highlighted {d.highlight}; axes x={d.x_label!r} y={d.y_label!r}"
    if d.kind == "dot_plot":
        return head + "; " + "; ".join(
            f"{s['label']}: n={s['n']}, mean={_fmt(s['mean'])}, median={_fmt(s['median'])}, "
            f"mode={[_fmt(m) for m in s['mode']] or 'none'}, sd={_fmt(s['sd'])}, range={_fmt(s['range'])}"
            for s in d.stats
        ) + f"; marked: {d.show_stats}"
    if d.kind == "bar_model":
        return head + "; " + "; ".join(
            f"row {row.label!r} total {_fmt(t)}: " + ", ".join(f"{p.label or '?'}={_fmt(p.value)}" for p in row.parts)
            for row, t in zip(d.model_rows, d.row_totals)
        )
    return head
