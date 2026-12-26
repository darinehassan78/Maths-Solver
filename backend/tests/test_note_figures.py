"""The non-graph "Picture it" builders (app/services/note_figures.py) compute
what's drawn and refuse pictures that aren't to scale or don't add up."""
import math

import numpy as np
import pytest

from app.services.note_diagrams import DiagramError, build_note_diagrams, describe_diagram


def one(spec: dict):
    return build_note_diagrams([spec])[0]


# --------------------------------------------------------------- triangle

def test_triangle_sss_is_drawn_to_scale():
    d = one({"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AB": 5, "BC": 4, "CA": 3}})
    t = d.geo["triangle"]
    assert t["angles"]["C"] == pytest.approx(90)
    pts = {p["name"]: (p["x"], p["y"]) for p in d.geo["points"]}
    assert math.dist(pts["A"], pts["B"]) == pytest.approx(5)
    assert math.dist(pts["B"], pts["C"]) == pytest.approx(4)
    assert pts["A"] == (0, 0) and pts["B"][1] == 0 and pts["C"][1] > 0
    # the right angle gets its square mark automatically
    assert [a["right"] for a in d.geo["angles"]] == [True]


def test_triangle_sas_aas_and_rhs():
    sas = one({"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AB": 8, "AC": 6}, "angle_sizes": {"A": 40}})
    assert sas.geo["triangle"]["sides"]["BC"] == pytest.approx(math.sqrt(64 + 36 - 96 * math.cos(math.radians(40))))
    aas = one({"kind": "triangle", "vertices": ["P", "Q", "R"], "side_lengths": {"PQ": 10}, "angle_sizes": {"P": 50, "Q": 60}})
    assert aas.geo["triangle"]["angles"]["R"] == pytest.approx(70)
    rhs = one({"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AC": 12, "BC": 5}, "angle_sizes": {"B": 90}})
    assert rhs.geo["triangle"]["sides"]["AB"] == pytest.approx(math.sqrt(144 - 25))


def test_triangle_labels_must_match_the_true_size():
    ok = one({"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AB": 12}, "angle_sizes": {"A": 35, "B": 90},
              "side_labels": {"AB": "12", "BC": "8.4"}, "angle_labels": {"A": "35°"}, "unit": "cm"})
    labels = {s["name"]: s["label"] for s in ok.geo["segments"]}
    assert labels["AB"] == "12 cm" and labels["BC"] == "8.4 cm"
    with pytest.raises(DiagramError, match="draw it to scale"):
        one({"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AB": 12}, "angle_sizes": {"A": 35, "B": 90},
             "side_labels": {"BC": "9"}})


def test_triangle_rejects_ambiguous_and_impossible():
    with pytest.raises(DiagramError, match="ambiguous"):
        one({"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AB": 10, "BC": 7}, "angle_sizes": {"A": 40}})
    with pytest.raises(DiagramError, match="triangle inequality"):
        one({"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AB": 1, "BC": 2, "CA": 5}})
    with pytest.raises(DiagramError, match="not enough"):
        one({"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AB": 1}})


# --------------------------------------------------------------- geometry

def test_geometry_checks_lengths_angles_and_names():
    base = {"kind": "geometry", "points": [{"name": "O", "x": 0, "y": 0}, {"name": "A", "x": 3, "y": 4}, {"name": "B", "x": 3, "y": 0}]}
    d = one({**base, "segments": [{"start": "O", "end": "A", "label": "5"}], "angles": [{"at": "B", "start": "O", "end": "A", "right": True}]})
    assert d.geo["segments"][0]["length"] == pytest.approx(5)
    with pytest.raises(DiagramError, match="draw it to scale"):
        one({**base, "segments": [{"start": "O", "end": "A", "label": "6 cm"}]})
    with pytest.raises(DiagramError, match="right angle"):
        one({**base, "angles": [{"at": "O", "start": "A", "end": "B", "right": True}]})
    with pytest.raises(DiagramError, match="unknown point"):
        one({**base, "segments": [{"start": "O", "end": "Z"}]})
    # non-numeric labels like 'r' or 'x' are allowed anywhere
    one({**base, "segments": [{"start": "O", "end": "A", "label": "r"}], "angles": [{"at": "O", "start": "B", "end": "A", "label": "θ"}]})
    # circle through a point
    c = one({**base, "circles": [{"center": "O", "through": "A"}]})
    assert c.geo["circles"][0]["r"] == pytest.approx(5)
    assert c.geo["x_min"] == pytest.approx(-5)


def test_geometry_rejects_latex_labels():
    with pytest.raises(DiagramError, match="plain text"):
        one({"kind": "geometry", "points": [{"name": "A", "x": 0, "y": 0, "label": "$\\theta$"}]})


# ------------------------------------------------------------- venn, tree

def test_venn_totals_and_region_keys():
    d = one({"kind": "venn", "sets": ["Football", "Tennis"], "regions": {"A": "12", "AB": "5", "B": "8", "none": "3"}})
    assert {s["set"]: s["total"] for s in d.stats} == {"Football": 17, "Tennis": 13, "everything": 28}
    with pytest.raises(DiagramError, match="unknown region"):
        one({"kind": "venn", "sets": ["A", "B"], "regions": {"ABC": "1"}})


def test_probability_tree_products_and_sums():
    d = one({"kind": "tree", "tree": [
        {"label": "R", "prob": "3/5", "children": [{"label": "R", "prob": "2/4"}, {"label": "B", "prob": "2/4"}]},
        {"label": "B", "prob": "2/5", "children": [{"label": "R", "prob": "3/4"}, {"label": "B", "prob": "1/4"}]},
    ]})
    assert [lf["probability"] for lf in d.tree_leaves] == ["3/10", "3/10", "3/10", "1/10"]
    with pytest.raises(DiagramError, match="add to"):
        one({"kind": "tree", "tree": [{"label": "H", "prob": "0.5"}, {"label": "T", "prob": "0.4"}]})


def test_factor_tree_checks_products_and_primes():
    d = one({"kind": "tree", "tree_mode": "factor", "tree": [
        {"label": "60", "children": [{"label": "6", "children": [{"label": "2"}, {"label": "3"}]},
                                     {"label": "10", "children": [{"label": "2"}, {"label": "5"}]}]},
    ]})
    assert sorted(lf["prime"] for lf in d.tree_leaves) == [2, 2, 3, 5]
    with pytest.raises(DiagramError, match="not 60"):
        one({"kind": "tree", "tree_mode": "factor", "tree": [{"label": "60", "children": [{"label": "7"}, {"label": "9"}]}]})
    with pytest.raises(DiagramError, match="isn't prime"):
        one({"kind": "tree", "tree_mode": "factor", "tree": [{"label": "12", "children": [{"label": "3"}, {"label": "4"}]}]})


# ------------------------------------------------------- charts and plots

def test_scatter_regression_matches_numpy_and_guides_interpolate():
    xy = [[1, 2.1], [2, 3.9], [3, 6.2], [4, 7.8], [5, 10.1]]
    d = one({"kind": "scatter", "xy": xy, "regression": True})
    b, a = np.polyfit([p[0] for p in xy], [p[1] for p in xy], 1)
    assert d.fit["b"] == pytest.approx(b) and d.fit["a"] == pytest.approx(a)
    assert d.fit["r"] == pytest.approx(np.corrcoef([p[0] for p in xy], [p[1] for p in xy])[0, 1])
    cf = one({"kind": "scatter", "xy": [[0, 0], [10, 20], [20, 60], [30, 80]], "connect": True, "guides": [{"y": 40, "label": "median"}]})
    assert cf.guide_x == [pytest.approx(15)]


def test_binomial_bar_chart_and_dot_plot_and_bar_model():
    d = one({"kind": "bar_chart", "binomial_n": 5, "binomial_p": 0.3, "highlight": ["0", "1"]})
    assert sum(b.value for b in d.chart_bars) == pytest.approx(1)
    assert d.chart_bars[2].value == pytest.approx(10 * 0.09 * 0.343)
    dp = one({"kind": "dot_plot", "series": [{"label": "A", "data": [2, 3, 3, 4, 8]}], "show_stats": ["mean", "median", "mode"]})
    assert dp.stats[0]["mean"] == 4 and dp.stats[0]["median"] == 3 and dp.stats[0]["mode"] == [3]
    bm = one({"kind": "bar_model", "model_rows": [{"label": "£45", "parts": [{"label": "Amy", "value": 2}, {"label": "Ben", "value": 3, "colour": "pink"}]}]})
    assert bm.row_totals == [5]


def test_overlay_lines_must_sit_inside_the_window():
    good = one({"kind": "function_graph", "functions": [{"expression": "2*x + 1"}], "x_min": -1, "x_max": 4, "y_min": -1, "y_max": 9,
                "overlay_lines": [{"x1": 1, "y1": 3, "x2": 3, "y2": 3, "label": "run 2", "dashed": True}]})
    assert "run 2" in describe_diagram(good)
    with pytest.raises(DiagramError, match="outside"):
        one({"kind": "function_graph", "functions": [{"expression": "x"}], "x_min": -1, "x_max": 1, "y_min": -1, "y_max": 1,
             "overlay_lines": [{"x1": 0, "y1": 0, "x2": 5, "y2": 0}]})


def test_exact_coordinates_and_modulus_graphs():
    d = one({"kind": "function_graph", "functions": [{"expression": "Abs(2*x - 1)", "label": "y = |2x − 1|"}],
             "x_min": "-pi/2", "x_max": "pi", "y_min": -1, "y_max": 5,
             "marked_points": [{"x": "1/2", "y": 0}]})
    assert d.x_min == pytest.approx(-math.pi / 2)
    assert d.marked_points[0].x == 0.5 and d.marked_points[0].label == ""
    # the V really is |2x - 1|: height 3 at x = 2 and at x = -1
    curve = d.graph["curves"][0]["segments"][0]
    near = min(curve, key=lambda p: abs(p[0] - 2))
    assert near[1] == pytest.approx(3, abs=0.05)
    with pytest.raises(DiagramError):
        one({"kind": "function_graph", "functions": [{"expression": "x"}], "x_min": "not a number", "x_max": 1})


def test_trig_graphs_get_exact_asymptotes():
    d = one({"kind": "function_graph", "functions": [{"expression": "sec(x)**2"}],
             "x_min": "-3*pi/4", "x_max": "3*pi/4", "y_min": 0, "y_max": 8})
    poles = sorted(a["value"] for a in d.graph["curves"][0]["asymptotes"] if a["kind"] == "vertical")
    assert poles == [pytest.approx(-math.pi / 2), pytest.approx(math.pi / 2)]
    cot = one({"kind": "function_graph", "functions": [{"expression": "cot(x)"}], "x_min": 0.2, "x_max": 6, "y_min": -5, "y_max": 5})
    assert [round(a["value"], 4) for a in cot.graph["curves"][0]["asymptotes"] if a["kind"] == "vertical"] == [round(math.pi, 4)]


def test_every_new_kind_can_be_described():
    specs = [
        {"kind": "geometry", "points": [{"name": "A", "x": 0, "y": 0}, {"name": "B", "x": 1, "y": 0}], "segments": [{"start": "A", "end": "B"}]},
        {"kind": "triangle", "vertices": ["A", "B", "C"], "side_lengths": {"AB": 3, "BC": 4, "CA": 5}},
        {"kind": "venn", "sets": ["A", "B", "C"], "regions": {"ABC": "x"}},
        {"kind": "tree", "tree": [{"label": "H", "prob": "1/2"}, {"label": "T", "prob": "1/2"}]},
        {"kind": "scatter", "xy": [[0, 1], [1, 2]]},
        {"kind": "bar_chart", "categories": [{"label": "a", "value": 2}]},
        {"kind": "dot_plot", "series": [{"label": "s", "data": [1, 2]}]},
        {"kind": "bar_model", "model_rows": [{"parts": [{"value": 1}]}]},
    ]
    for d in build_note_diagrams(specs):
        assert describe_diagram(d).startswith(f"[{d.kind}]")
