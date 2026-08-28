"""Deterministic checks for "completing the square" style revision-notes
content: does the vertex-form expression actually expand back to the
original quadratic, and does the stated vertex point actually sit on the
curve? Reuses the same SymPy primitives the Maths Tutor's own verification
agent uses (app/tools/sympy_tools.py) rather than duplicating algebra logic.

This is intentionally scoped to the one sample topic rather than a fully
generic "verify any topic's worked example" system — that generalisation
is future work once more topics are approved (see notes_service.py).
"""
from app.tools.sympy_tools import numeric_substitution_check, simplify_and_compare


def verify_completing_the_square(
    original_expression: str,
    vertex_form_expression: str,
    variable: str,
    vertex_x: float,
    vertex_y: float,
) -> dict:
    """`original_expression` e.g. "x**2 + 6*x + 5"; `vertex_form_expression`
    e.g. "(x + 3)**2 - 4"; checks they're symbolically identical, and that
    substituting `vertex_x` into the original expression gives `vertex_y`.
    """
    equivalence = simplify_and_compare(original_expression, vertex_form_expression)
    vertex_check = numeric_substitution_check(original_expression, {variable: vertex_x}, vertex_y)

    issues = []
    if equivalence.get("equivalent") is not True:
        issues.append(
            f"Vertex form does not expand back to the original expression: {equivalence.get('detail')}"
        )
    if vertex_check.get("matches_expected") is not True:
        issues.append(
            f"Vertex point ({vertex_x}, {vertex_y}) does not lie on the curve "
            f"{original_expression}: {vertex_check}"
        )

    return {
        "is_correct": not issues,
        "issues": issues,
        "expression_equivalence": equivalence,
        "vertex_check": vertex_check,
    }


def verify_quadratic_graph_spec(graph: dict) -> dict:
    """Independently re-derives the graph's vertex, roots, and y-intercept
    from its own a/b/c and checks them against what the spec claims — the
    same "never trust a generated graph blindly" principle applied to the
    plotted points, not just the worked example.
    """
    a, b, c = graph["a"], graph["b"], graph["c"]
    expr = f"{a}*x**2 + {b}*x + {c}"
    issues: list[str] = []

    vertex_x = -b / (2 * a)
    vertex_y_check = numeric_substitution_check(expr, {"x": vertex_x}, graph["vertex"]["y"])
    if abs(vertex_x - graph["vertex"]["x"]) > 1e-6:
        issues.append(f"Vertex x should be {vertex_x}, spec says {graph['vertex']['x']}.")
    if vertex_y_check.get("matches_expected") is not True:
        issues.append(f"Vertex y does not satisfy y=f(x) at x={vertex_x}: {vertex_y_check}.")
    if abs(vertex_x - graph["axis_of_symmetry_x"]) > 1e-6:
        issues.append("axis_of_symmetry_x does not match the vertex x-coordinate.")

    for root in graph.get("roots", []):
        root_check = numeric_substitution_check(expr, {"x": root["x"]}, 0)
        if root_check.get("matches_expected") is not True:
            issues.append(f"Claimed root x={root['x']} does not satisfy f(x)=0: {root_check}.")

    if graph.get("y_intercept") is not None:
        yi = graph["y_intercept"]
        yi_check = numeric_substitution_check(expr, {"x": 0}, yi["y"])
        if yi["x"] != 0 or yi_check.get("matches_expected") is not True:
            issues.append(f"y-intercept should be (0, f(0)), spec says {yi}.")

    return {"is_correct": not issues, "issues": issues}
