from app.services.graph_service import build_function_graphs


def _one(expression: str, variable: str = "x", label: str | None = None):
    spec = build_function_graphs([{"expression": expression, "label": label or expression}], variable)
    if spec is None:
        return None
    assert len(spec.curves) == 1
    return spec.curves[0]


def test_quadratic_roots_and_vertex():
    curve = _one("x**2 - 4*x + 3")
    assert curve is not None
    root_xs = sorted(round(r.x) for r in curve.roots)
    assert root_xs == [1, 3]
    assert len(curve.turning_points) == 1
    tp = curve.turning_points[0]
    assert round(tp.x) == 2 and round(tp.y) == -1
    assert "min" in tp.label
    assert curve.y_intercept is not None and round(curve.y_intercept.y) == 3


def test_cubic_has_two_turning_points():
    curve = _one("x**3 - 3*x")
    assert curve is not None
    assert len(curve.turning_points) == 2
    kinds = {" ".join(tp.label.split(" ")[:2]) for tp in curve.turning_points}
    assert "local max" in kinds
    assert "local min" in kinds


def test_linear_function_does_not_crash():
    # Regression: a constant derivative (2, for y = 2x + 5) used to break
    # numpy shape handling and raise instead of returning a valid spec.
    curve = _one("2*x + 5")
    assert curve is not None
    assert len(curve.roots) == 1
    assert round(curve.roots[0].x, 1) == -2.5
    assert curve.turning_points == []


def test_rational_function_splits_into_segments_at_asymptote():
    curve = _one("1/(x-2)")
    assert curve is not None
    assert len(curve.segments) == 2
    vertical = [a for a in curve.asymptotes if a.kind == "vertical"]
    assert len(vertical) == 1
    assert round(vertical[0].value) == 2
    horizontal = [a for a in curve.asymptotes if a.kind == "horizontal"]
    assert any(round(a.value) == 0 for a in horizontal)


def test_exponential_does_not_falsely_flag_growth_as_asymptote():
    # Regression: unbounded-but-smooth growth (exp(x)) was previously
    # mistaken for a vertical asymptote once it crossed a fixed magnitude
    # threshold, blowing the viewing window out to millions on the y-axis.
    spec = build_function_graphs([{"expression": "exp(x) - 3", "label": "f(x)"}], "x")
    assert spec is not None
    assert spec.y_max < 1000
    curve = spec.curves[0]
    assert len(curve.segments) == 1
    horizontal = [a for a in curve.asymptotes if a.kind == "horizontal"]
    assert any(round(a.value) == -3 for a in horizontal)


def test_invalid_expression_returns_none_not_raises():
    assert build_function_graphs([{"expression": "not a valid expr (((", "label": "f"}], "x") is None


def test_two_variable_expression_returns_none():
    # Can't plot a 2D sketch of a function that isn't single-variable.
    assert build_function_graphs([{"expression": "x + y", "label": "f"}], "x") is None


def test_none_or_empty_functions_returns_none():
    assert build_function_graphs(None, "x") is None
    assert build_function_graphs([], "x") is None


def test_two_functions_on_shared_axes():
    # Regression: "sketch f(x) and g(x) on the same diagram" is a common
    # exam pattern that the single-function-only schema couldn't express at
    # all, so the solver silently produced no graph whatsoever for it.
    spec = build_function_graphs(
        [
            {"expression": "-x**2 - x + 6", "label": "f(x)"},
            {"expression": "(2*x+1)**2 - 9", "label": "g(x)"},
        ],
        "x",
    )
    assert spec is not None
    assert len(spec.curves) == 2
    labels = {c.label for c in spec.curves}
    assert labels == {"f(x)", "g(x)"}

    f_curve = next(c for c in spec.curves if c.label == "f(x)")
    g_curve = next(c for c in spec.curves if c.label == "g(x)")
    # f(x) = -x^2 - x + 6 has vertex (-0.5, 6.25); g(x) = (2x+1)^2 - 9 has vertex (-0.5, -9)
    assert len(f_curve.turning_points) == 1
    assert round(f_curve.turning_points[0].x, 1) == -0.5
    assert round(f_curve.turning_points[0].y, 2) == 6.25
    assert len(g_curve.turning_points) == 1
    assert round(g_curve.turning_points[0].x, 1) == -0.5
    assert round(g_curve.turning_points[0].y) == -9
    # both curves must share one viewing window/axes, not each pick their own
    assert spec.x_min <= -0.5 <= spec.x_max


def test_curve_count_is_capped():
    functions = [{"expression": f"x + {i}", "label": f"f{i}"} for i in range(10)]
    spec = build_function_graphs(functions, "x")
    assert spec is not None
    assert len(spec.curves) <= 4
