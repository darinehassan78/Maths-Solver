"""Deterministic checks for revision-notes worked examples. Reuses the same
SymPy primitives the Maths Tutor's own verification agent uses
(app/tools/sympy_tools.py) rather than duplicating algebra logic.

Started scoped to one sample topic ("completing the square"); now covers a
few more algebra-family worked-example shapes (expression-equivalence,
system-of-equations solutions) as more topics are approved. Still not a
fully generic "verify any topic's worked example" system — each new family
of topics (trig identities, calculus, statistics, ...) gets its own small
check here as it's built, dispatched by app/agents/notes_verifier_agent.py.
"""
import re

from app.tools.sympy_tools import evaluate_at, numeric_substitution_check, simplify_and_compare

_INEQUALITY_COMPARISONS = {
    "<": lambda v: v < -1e-9,
    "<=": lambda v: v <= 1e-9,
    ">": lambda v: v > 1e-9,
    ">=": lambda v: v >= -1e-9,
}

_LATEX_COMMAND = re.compile(r"\\[a-zA-Z]+")


def _strip_delimited_math(text: str) -> str:
    """Removes well-formed $$...$$ and $...$ spans, leaving only the prose
    that sits OUTSIDE any math delimiter — so a LaTeX command found in what
    remains means it's rendered as raw, unrendered source on the frontend.
    """
    text = re.sub(r"\$\$.*?\$\$", "", text, flags=re.DOTALL)
    text = re.sub(r"\$[^$]*\$", "", text)
    return text


def _as_dict(value) -> dict:
    """This function runs on raw, unvalidated LLM JSON — a field the schema
    expects to be an object can still arrive as a string, number, or list
    if the generation went wrong in some other way. Treat anything that
    isn't actually a dict as empty rather than crashing on it; a shape
    mismatch here is exactly the kind of problem Pydantic validation
    catches downstream (see notes_service._try_build), not this check.
    """
    return value if isinstance(value, dict) else {}


def check_latex_wrapping(content: dict) -> dict:
    """Catches the single most common notes-content bug: a field containing
    LaTeX (a backslash command, or a "formulas" entry with no $ at all) that
    isn't wrapped in $...$/$$...$$, which the frontend then shows as broken
    raw source instead of rendered maths. Purely a string-pattern check —
    applies to every topic, not just one subtopic family.
    """
    issues: list[str] = []

    def flag(field: str, value):
        if not isinstance(value, str) or not value.strip():
            return
        remainder = _strip_delimited_math(value)
        if _LATEX_COMMAND.search(remainder):
            issues.append(f"{field} has a LaTeX command outside $...$/$$...$$ delimiters: {value!r}")

    for i, formula in enumerate(content.get("formulas") or []):
        if isinstance(formula, str) and formula.strip() and not formula.strip().startswith("$"):
            issues.append(f"formulas[{i}] is not wrapped in $...$/$$...$$ at all: {formula!r}")
        else:
            flag(f"formulas[{i}]", formula)

    worked = _as_dict(content.get("worked_example"))
    for step in worked.get("steps") or []:
        step = _as_dict(step)
        flag(f"worked_example.steps[{step.get('step_number')}].work", step.get("work"))
    flag("worked_example.result", worked.get("result"))

    flag("quick_practice.answer", _as_dict(content.get("quick_practice")).get("answer"))
    flag("challenge_question.answer", _as_dict(content.get("challenge_question")).get("answer"))

    # MethodsGuideContent's "methods" list — same field shapes nested one
    # level deeper (each method has its own formula + mini_example), so
    # this shares the check rather than duplicating it for that schema.
    for m_i, method in enumerate(content.get("methods") or []):
        method = _as_dict(method)
        flag(f"methods[{m_i}].formula", method.get("formula"))
        mini = _as_dict(method.get("mini_example"))
        for step in mini.get("steps") or []:
            step = _as_dict(step)
            flag(f"methods[{m_i}].mini_example.steps[{step.get('step_number')}].work", step.get("work"))
        flag(f"methods[{m_i}].mini_example.result", mini.get("result"))

    return {"is_correct": not issues, "issues": issues}


def verify_algebraic_equivalence(original_expression: str, transformed_expression: str) -> dict:
    """Generic "does the rewritten form still equal the original?" check —
    covers expanding/factorising, simplifying surds/indices, or any other
    worked example whose whole point is that two expressions are the same
    thing written differently.
    """
    equivalence = simplify_and_compare(original_expression, transformed_expression)
    issues = []
    if equivalence.get("equivalent") is not True:
        issues.append(
            f"Rewritten expression is not equivalent to the original: {equivalence.get('detail')}"
        )
    return {"is_correct": not issues, "issues": issues, "expression_equivalence": equivalence}


def verify_inequality_solution(
    expression: str,
    variable: str,
    comparison: str,
    points_inside: list[float],
    points_outside: list[float],
) -> dict:
    """Checks a claimed inequality solution region by testing sample
    points — the same "plug a number in and check" technique a student
    would use, not symbolic interval algebra. `expression <comparison> 0`
    is the inequality in standard form (e.g. "x**2-2*x-8" with
    comparison="<="); every point in `points_inside` must satisfy it,
    every point in `points_outside` must not.
    """
    check_fn = _INEQUALITY_COMPARISONS.get(comparison)
    if check_fn is None:
        return {"is_correct": False, "issues": [f"Unknown comparison operator: {comparison!r}"]}

    issues: list[str] = []
    for pt in points_inside:
        result = evaluate_at(expression, {variable: pt})
        value = result.get("value")
        if value is None or not check_fn(value):
            issues.append(
                f"Point {variable}={pt} is claimed to be INSIDE the solution but "
                f"{expression}={value} does not satisfy {comparison} 0."
            )
    for pt in points_outside:
        result = evaluate_at(expression, {variable: pt})
        value = result.get("value")
        if value is None or check_fn(value):
            issues.append(
                f"Point {variable}={pt} is claimed to be OUTSIDE the solution but "
                f"{expression}={value} unexpectedly satisfies {comparison} 0."
            )

    return {"is_correct": not issues, "issues": issues}


def verify_arithmetic_sequence(
    a: float, d: float, n: int, claimed_nth_term: float, claimed_sum: float | None = None
) -> dict:
    """Independently recomputes the $n$-th term ($a+(n-1)d$) and, if given,
    the sum of the first $n$ terms ($\\tfrac n2[2a+(n-1)d]$) of an
    arithmetic sequence, checking both against what the worked example
    claims — plain arithmetic, but recomputed rather than trusted.
    """
    issues: list[str] = []
    true_nth = a + (n - 1) * d
    if abs(true_nth - claimed_nth_term) > 1e-9:
        issues.append(f"u_{n} should be {true_nth}, claimed {claimed_nth_term}.")
    if claimed_sum is not None:
        true_sum = n / 2 * (2 * a + (n - 1) * d)
        if abs(true_sum - claimed_sum) > 1e-9:
            issues.append(f"S_{n} should be {true_sum}, claimed {claimed_sum}.")
    return {"is_correct": not issues, "issues": issues}


def verify_geometric_sequence(
    a: float,
    r: float,
    n: int,
    claimed_nth_term: float,
    claimed_sum: float | None = None,
    claimed_sum_to_infinity: float | None = None,
) -> dict:
    """Independently recomputes the $n$-th term ($ar^{n-1}$), the sum of
    the first $n$ terms, and (when $|r|<1$) the sum to infinity of a
    geometric sequence, checking each against what the worked example
    claims.
    """
    issues: list[str] = []
    true_nth = a * r ** (n - 1)
    if abs(true_nth - claimed_nth_term) > 1e-9:
        issues.append(f"u_{n} should be {true_nth}, claimed {claimed_nth_term}.")
    if claimed_sum is not None:
        true_sum = a * n if r == 1 else a * (1 - r**n) / (1 - r)
        if abs(true_sum - claimed_sum) > 1e-9:
            issues.append(f"S_{n} should be {true_sum}, claimed {claimed_sum}.")
    if claimed_sum_to_infinity is not None:
        if abs(r) >= 1:
            issues.append(
                f"Sum to infinity was claimed as {claimed_sum_to_infinity}, but |r|={abs(r)} "
                ">= 1 means the series doesn't converge at all."
            )
        else:
            true_sum_inf = a / (1 - r)
            if abs(true_sum_inf - claimed_sum_to_infinity) > 1e-9:
                issues.append(
                    f"Sum to infinity should be {true_sum_inf}, claimed {claimed_sum_to_infinity}."
                )
    return {"is_correct": not issues, "issues": issues}


def verify_system_solution(equations: list[str], variable_values: dict[str, float]) -> dict:
    """Checks a claimed solution to a system of equations (e.g. simultaneous
    equations) actually satisfies EVERY equation, by substituting it into
    each one independently — not just the one the worked example happened
    to solve for last.
    """
    issues = []
    for equation in equations:
        if "=" not in equation:
            issues.append(f"Could not parse equation (no '='): {equation!r}")
            continue
        lhs, rhs = equation.split("=", 1)
        check = numeric_substitution_check(f"({lhs})-({rhs})", variable_values, 0)
        if check.get("matches_expected") is not True:
            issues.append(f"Solution {variable_values} does not satisfy {equation!r}: {check}")

    return {"is_correct": not issues, "issues": issues}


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


def verify_area_model_grid(grid: dict) -> dict:
    """Independently re-derives every cell of a grid/box-method diagram as
    side_terms[row] * top_terms[col], and the final sum of all cells,
    checking both against what the spec claims — the same "never trust a
    generated diagram blindly" principle already applied to graphs.
    """
    top_terms, side_terms, cells, result = (
        grid["top_terms"],
        grid["side_terms"],
        grid["cells"],
        grid["result"],
    )
    issues: list[str] = []

    if len(cells) != len(side_terms) or any(len(row) != len(top_terms) for row in cells):
        issues.append(
            f"cells shape {[len(r) for r in cells]} doesn't match "
            f"{len(side_terms)} side_terms x {len(top_terms)} top_terms."
        )
        return {"is_correct": False, "issues": issues}

    cell_terms = []
    for i, side in enumerate(side_terms):
        for j, top in enumerate(top_terms):
            product = f"({side})*({top})"
            cell_terms.append(cells[i][j])
            equivalence = simplify_and_compare(product, cells[i][j])
            if equivalence.get("equivalent") is not True:
                issues.append(
                    f"cell[{i}][{j}] should be {side}×{top}, claimed {cells[i][j]!r}: "
                    f"{equivalence.get('detail')}"
                )

    total_expr = "+".join(f"({t})" for t in cell_terms)
    total_equivalence = simplify_and_compare(total_expr, result)
    if total_equivalence.get("equivalent") is not True:
        issues.append(
            f"Sum of all cells does not match the claimed result {result!r}: "
            f"{total_equivalence.get('detail')}"
        )

    return {"is_correct": not issues, "issues": issues}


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
