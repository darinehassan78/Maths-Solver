"""Newton's "Picture it" diagrams: every drawn number is computed exactly
from the inputs (app/services/note_diagrams.py)."""
import pytest

from app.services.note_diagrams import DiagramError, build_note_diagrams, edexcel_quantile
from app.services.notes_service import _try_build
from app.schemas.notes import NotesRequest


def _one(spec: dict):
    return build_note_diagrams([spec])[0]


def test_function_graph_intersections_are_exact():
    d = _one(
        {
            "kind": "function_graph",
            "functions": [{"expression": "x**2 - x - 6"}, {"expression": "x + 2"}],
            "show_intersections": True,
        }
    )
    pts = sorted((round(p.x, 6), round(p.y, 6)) for p in d.intersections)
    assert pts == [(-2.0, 0.0), (4.0, 6.0)]
    assert d.graph["curves"][0]["roots"]


def test_function_graph_window_override_and_shading():
    d = _one(
        {
            "kind": "function_graph",
            "functions": [{"expression": "x**2 - 4", "dashed": True}],
            "x_min": -4, "x_max": 4, "y_min": -6, "y_max": 12,
            "shade": [{"curve": 0, "side": "below", "x_from": -2, "x_to": 2}],
        }
    )
    assert (d.graph["x_min"], d.graph["x_max"], d.graph["y_min"], d.graph["y_max"]) == (-4, 4, -6, 12)
    xs = [p[0] for p in d.shade_polygons[0].points]
    assert min(xs) == pytest.approx(-2) and max(xs) == pytest.approx(2)


def test_number_line_uses_exact_values():
    d = _one({"kind": "number_line", "line_points": [{"value": "sqrt(72)", "label": "√72"}],
              "intervals": [{"start": None, "end": "-2"}, {"start": "3", "end": None, "include_start": True}]})
    assert d.number_line_points[0].value == pytest.approx(6 * 2 ** 0.5)
    assert d.line_min < -2 and d.line_max > 6 * 2 ** 0.5


def test_histogram_heights_are_frequency_density():
    d = _one({"kind": "histogram", "classes": [{"lower": 0, "upper": 10, "frequency": 20},
                                              {"lower": 10, "upper": 30, "frequency": 30}]})
    assert [b.frequency_density for b in d.bars] == [2.0, 1.5]


def test_histogram_rejects_gaps():
    with pytest.raises(DiagramError, match="continuous"):
        _one({"kind": "histogram", "classes": [{"lower": 0, "upper": 9, "frequency": 2},
                                              {"lower": 10, "upper": 19, "frequency": 3}]})


@pytest.mark.parametrize(
    "data,p,expected",
    [(list(range(1, 16)), 0.25, 4), (list(range(1, 16)), 0.5, 8), (list(range(1, 16)), 0.75, 12),
     (list(range(1, 21)), 0.25, 5.5), ([1, 2, 3, 4], 0.5, 2.5)],
)
def test_edexcel_quartile_rule(data, p, expected):
    assert edexcel_quantile(data, p) == expected


def test_box_plot_outliers_and_whiskers():
    d = _one({"kind": "box_plot", "series": [{"label": "A", "data": [*range(1, 15), 40], "outlier_k": 1.5}]})
    box = d.boxes[0]
    assert (box.q1, box.median, box.q3) == (4, 8, 12)
    assert box.outliers == [40] and box.high_whisker == 14


def test_stem_and_leaf_rows_include_empty_stems():
    d = _one({"kind": "stem_and_leaf", "data": [12, 15, 38], "stem_unit": 10})
    assert [(r.stem, r.leaves) for r in d.stem_rows] == [(1, [2, 5]), (2, []), (3, [8])]


def test_latex_labels_rejected():
    with pytest.raises(DiagramError, match="plain text"):
        _one({"kind": "number_line", "line_points": [{"value": "2", "label": "$\\sqrt{4}$"}]})


def test_bad_expression_rejected():
    with pytest.raises(DiagramError):
        _one({"kind": "function_graph", "functions": [{"expression": "x**2 + y"}]})


def test_generated_notes_without_diagrams_are_sent_back():
    request = NotesRequest(topic="Algebra", subtopic="Surds", curriculum="Edexcel International A-Level")
    note, error = _try_build({"topic_title": "Surds"}, request, {"is_correct": True})
    assert note is None and "diagrams" in error


def test_polynomial_roots_labelled_touch_or_cross():
    d = _one({"kind": "function_graph", "functions": [{"expression": "(x-2)*(x+1)**2"}, {"expression": "x**3"}]})
    cubic, triple = d.graph["curves"]
    assert [r["label"] for r in cubic["roots"]] == ["touches (-1, 0)", "crosses (2, 0)"]
    # the touching root is not also labelled as a separate turning point
    assert all(abs(t["x"] + 1) > 1e-6 for t in cubic["turning_points"])
    assert [r["label"] for r in triple["roots"]] == ["crosses, flattening (0, 0)"]


def test_function_grid_builds_each_panel():
    panel = lambda e: {"kind": "function_graph", "title": e, "functions": [{"expression": e}],  # noqa: E731
                       "x_min": -5, "x_max": 5, "y_min": -5, "y_max": 5}
    d = _one({"kind": "function_grid", "panels": [panel("2/x"), panel("-2/x"), panel("2/x**2"), panel("-2/x**2")]})
    assert len(d.panels) == 4 and all(p.graph for p in d.panels)
    with pytest.raises(DiagramError, match="2-4 panels"):
        _one({"kind": "function_grid", "panels": [panel("2/x")]})


def test_constant_function_has_no_spurious_roots():
    d = _one({"kind": "function_graph", "functions": [{"expression": "(x-2)**2"}, {"expression": "0"}],
              "show_intersections": True})
    flat = d.graph["curves"][1]
    assert flat["roots"] == [] and flat["turning_points"] == [] and flat["asymptotes"] == []
    assert [r["label"] for r in d.graph["curves"][0]["roots"]] == ["touches (2, 0)"]


@pytest.mark.parametrize(
    "expr,expected",
    [("2/x", [0.0]), ("-2/x**2", [0.0]), ("1/(x-2) + 3", [2.0]), ("(x**2-1)/(x-1)", []), ("x**2", [])],
)
def test_vertical_asymptotes_are_exact(expr, expected):
    d = _one({"kind": "function_graph", "functions": [{"expression": expr}], "x_min": -5, "x_max": 5, "y_min": -5, "y_max": 5})
    assert [a["value"] for a in d.graph["curves"][0]["asymptotes"] if a["kind"] == "vertical"] == expected
