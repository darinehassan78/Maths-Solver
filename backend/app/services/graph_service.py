"""Builds an exact, SymPy-derived plot of one or more single-variable real
functions on shared axes (e.g. "sketch f(x) and g(x) on the same diagram").

Design principle (matches app/tools/sympy_tools.py's whole approach): the
LLM only supplies WHICH function(s) to graph (the solver's `graphs` field,
see app/agents/prompts.py) — every number that ends up on the picture (each
curve's own sample points, roots, turning points, intercepts, asymptotes,
even the shared viewing window) is derived here directly from those
expressions, so the rendered sketch can never silently disagree with the
worked solution's algebra.

Numeric-first, not purely symbolic: root/turning-point finding scans a
dense numeric sample (via numpy + sympy.lambdify) for sign changes rather
than calling `sympy.solve`, which can fail outright or return an unusable
infinite/parametrised solution set for transcendental equations (sin(x) = 0
has infinitely many roots) or hang on unusual expressions. Numeric scanning
degrades gracefully instead — it only ever reports the roots/turning points
that are actually visible in the plotted window, which is exactly what a
sketch needs, and every helper here is wrapped so a single unusual
expression can never take the whole solve pipeline down with it (see the
top-level try/except in build_function_graphs).
"""
from __future__ import annotations

import logging

import numpy as np
import sympy
from sympy import symbols

from app.schemas.solve import GraphAsymptote, GraphPoint, MultiFunctionGraphSpec, PlottedCurve
from app.tools.sympy_tools import _safe_parse

logger = logging.getLogger(__name__)

_SCAN_HALF_RANGE = 25.0  # wide coarse scan used only to locate features
_SCAN_POINTS = 2000
_PLOT_SAMPLES = 500
_BIG = 1e6  # |f(x)| beyond this in the coarse scan is treated as "blown up"
_MAX_FEATURES = 8  # cap reported roots/turning points so busy graphs stay legible
_MAX_CURVES = 4  # cap how many functions can share one sketch, for legibility


def build_function_graphs(
    functions: list[dict] | None,
    variable: str | None = "x",
    x_window: tuple[float, float] | None = None,
    y_window: tuple[float, float] | None = None,
) -> MultiFunctionGraphSpec | None:
    """`functions` is the solver's raw `graphs` field: a list of
    {"expression": str, "label": str | None} dicts, one per curve to plot
    on the same axes. Returns None (never raises) if nothing plottable is
    found, so a graphing failure degrades to today's text-only answer
    rather than breaking the solve pipeline. `x_window`/`y_window` override
    the automatically chosen viewing window (Newton's notes diagrams use
    this to frame a specific feature).
    """
    if not functions:
        return None
    try:
        var_name = (variable or "x").strip() or "x"
        var = symbols(var_name)

        parsed = []
        for item in functions[:_MAX_CURVES]:
            expr_str = str((item or {}).get("expression") or "").strip()
            if not expr_str:
                continue
            f = _safe_parse(expr_str)
            free = f.free_symbols
            if free and free != {var}:
                continue  # not a single-variable function of `variable` — can't share these axes
            f_np = sympy.lambdify(var, f, modules=["numpy"])
            f_prime = sympy.diff(f, var) if free else None
            fp_np = sympy.lambdify(var, f_prime, modules=["numpy"]) if f_prime is not None else None
            label = str((item or {}).get("label") or expr_str).strip()
            parsed.append({"f": f, "f_np": f_np, "fp_np": fp_np, "label": label})
        if not parsed:
            return None

        scan_x = np.linspace(-_SCAN_HALF_RANGE, _SCAN_HALF_RANGE, _SCAN_POINTS)
        all_features: list[float] = []
        for p in parsed:
            scan_y = _safe_eval(p["f_np"], scan_x)
            roots = _find_sign_changes(scan_x, scan_y, p["f_np"])
            turning_x = _find_sign_changes(scan_x, _safe_eval(p["fp_np"], scan_x), p["fp_np"]) if p["fp_np"] is not None else []
            asymptote_candidates = _find_asymptote_candidates(scan_x, scan_y)
            all_features.extend([*roots, *turning_x, *asymptote_candidates])

        x_min, x_max = x_window or _viewing_window(all_features)
        plot_x = np.linspace(x_min, x_max, _PLOT_SAMPLES)

        curves: list[PlottedCurve] = []
        all_finite_y: list[float] = []
        for p in parsed:
            plot_y = _safe_eval(p["f_np"], plot_x)
            segments = _segments(plot_x, plot_y)
            if not segments:
                continue

            if not p["f"].free_symbols:
                # A constant (e.g. y = 0) has no isolated roots, turning points or
                # asymptotes — without this, y = 0 "has a root" at every sample.
                roots, turning_points, vertical_asymptotes, horizontal_asymptotes = [], [], [], []
            else:
                roots = _find_sign_changes(plot_x, plot_y, p["f_np"])
                turning_x = _find_sign_changes(plot_x, _safe_eval(p["fp_np"], plot_x), p["fp_np"]) if p["fp_np"] is not None else []
                turning_points = _classify_turning_points(turning_x, p["f_np"], p["fp_np"])
                vertical_asymptotes = _vertical_asymptotes(plot_x, segments)
                horizontal_asymptotes = _horizontal_asymptotes(p["f"], var)
            y_intercept_val = _safe_scalar(p["f_np"], 0.0) if x_min <= 0 <= x_max else float("nan")
            y_intercept = (
                GraphPoint(x=0.0, y=float(y_intercept_val), label=f"(0, {_fmt(y_intercept_val)})")
                if np.isfinite(y_intercept_val)
                else None
            )

            finite_y = np.concatenate([np.array(seg)[:, 1] for seg in segments])
            all_finite_y.extend(finite_y.tolist())
            all_finite_y.extend(y for _, y, _ in turning_points)
            if y_intercept is not None:
                all_finite_y.append(y_intercept.y)

            curves.append(
                PlottedCurve(
                    expression=str(p["f"]),
                    expression_latex=sympy.latex(p["f"]),
                    label=p["label"],
                    segments=segments,
                    roots=[GraphPoint(x=r, y=0.0, label=f"({_fmt(r)}, 0)") for r in roots[:_MAX_FEATURES]],
                    turning_points=[
                        GraphPoint(x=x, y=y, label=f"{kind} ({_fmt(x)}, {_fmt(y)})")
                        for x, y, kind in turning_points[:_MAX_FEATURES]
                    ],
                    y_intercept=y_intercept,
                    asymptotes=[*vertical_asymptotes, *horizontal_asymptotes],
                )
            )
        if not curves:
            return None

        y_min, y_max = y_window or _y_range(all_finite_y)

        return MultiFunctionGraphSpec(
            variable=var_name,
            x_min=x_min,
            x_max=x_max,
            y_min=y_min,
            y_max=y_max,
            curves=curves,
        )
    except Exception as exc:  # noqa: BLE001 - graphing is a best-effort enhancement to the
        # text solution; a single unusual expression must never break the solve response.
        logger.warning("Graph construction failed for %r: %s", functions, exc)
        return None


def _safe_scalar(fn, xi: float) -> float:
    if fn is None:
        return float("nan")
    try:
        val = complex(fn(xi))
        if abs(val.imag) > 1e-9:
            return float("nan")
        return val.real
    except Exception:  # noqa: BLE001 - any domain error at this single point is just "undefined here"
        return float("nan")


def _safe_eval(fn, x: np.ndarray) -> np.ndarray:
    if fn is None:
        return np.full_like(x, np.nan, dtype=float)
    with np.errstate(all="ignore"):
        try:
            raw = np.asarray(fn(x), dtype=complex)
            if raw.shape != x.shape:
                # A constant expression (e.g. the derivative of a linear
                # function) lambdifies to something that ignores its input
                # and returns a bare scalar — broadcast it back to match x
                # rather than let every array op downstream break on shape.
                raw = np.full(x.shape, complex(raw), dtype=complex)
            y = np.where(np.abs(raw.imag) > 1e-9, np.nan, raw.real)
        except Exception:  # noqa: BLE001 - some lambdified expressions don't vectorize cleanly
            y = np.array([_safe_scalar(fn, xi) for xi in x])
    y = np.asarray(y, dtype=float)
    y[~np.isfinite(y)] = np.nan
    return y


def _bisect(fn, a: float, b: float, iterations: int = 40) -> float | None:
    fa, fb = _safe_scalar(fn, a), _safe_scalar(fn, b)
    if not (np.isfinite(fa) and np.isfinite(fb)) or fa * fb > 0:
        return None
    for _ in range(iterations):
        mid = (a + b) / 2
        fm = _safe_scalar(fn, mid)
        if not np.isfinite(fm):
            return None
        if fa * fm <= 0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm
    return (a + b) / 2


def _find_sign_changes(scan_x: np.ndarray, scan_y: np.ndarray, fn) -> list[float]:
    found: list[float] = []
    for i in range(len(scan_x) - 1):
        y0, y1 = scan_y[i], scan_y[i + 1]
        if not (np.isfinite(y0) and np.isfinite(y1)):
            continue
        if y0 == 0.0:
            found.append(float(scan_x[i]))
            continue
        if y0 * y1 < 0:
            if abs(y0) > _BIG or abs(y1) > _BIG:
                continue  # a huge jump either side is a pole, not a genuine root
            root = _bisect(fn, float(scan_x[i]), float(scan_x[i + 1]))
            if root is not None:
                found.append(root)
    deduped: list[float] = []
    for r in found:
        if not any(abs(r - existing) < 1e-4 for existing in deduped):
            deduped.append(r)
    return deduped


def _classify_turning_points(turning_x: list[float], f_np, fp_np) -> list[tuple[float, float, str]]:
    results: list[tuple[float, float, str]] = []
    for x in turning_x:
        y = _safe_scalar(f_np, x)
        if not np.isfinite(y):
            continue
        eps = max(abs(x) * 1e-4, 1e-4)
        before, after = _safe_scalar(fp_np, x - eps), _safe_scalar(fp_np, x + eps)
        if not (np.isfinite(before) and np.isfinite(after)):
            continue
        if before > 0 and after < 0:
            results.append((x, y, "local max"))
        elif before < 0 and after > 0:
            results.append((x, y, "local min"))
    return results


def _find_asymptote_candidates(scan_x: np.ndarray, scan_y: np.ndarray) -> list[float]:
    """Coarse-scan locations that look like a genuine pole — used only to
    steer the viewing window towards real asymptotes (e.g. 1/(x-2) has no
    roots or turning points at all, so without this the window would
    default to somewhere that never shows the asymptote). `_vertical_
    asymptotes` does the actual, precise asymptote reporting later from the
    final plotted segments.

    The signature that actually distinguishes a pole from a function that's
    simply unbounded (exp(x), a steep polynomial, ...) is a HUGE jump in a
    single scan step relative to the smaller side's own scale — a pole goes
    from a normal value to (near-)infinite within one step, whereas ordinary
    unbounded growth only ever changes by a small proportion step to step,
    even once its magnitude has grown enormous. A threshold crossing test
    (e.g. "did |y| pass 1e6 between these two samples") does NOT tell these
    apart — every unbounded monotonic function crosses any fixed threshold
    exactly once, however gradually.
    """
    candidates: list[float] = []
    for i in range(len(scan_x) - 1):
        y0, y1 = scan_y[i], scan_y[i + 1]
        finite0, finite1 = np.isfinite(y0), np.isfinite(y1)
        is_pole = False
        if finite0 and finite1:
            jump = abs(y1 - y0)
            local_scale = max(min(abs(y0), abs(y1)), 1.0)
            is_pole = jump > local_scale * 20
        elif finite0 != finite1:
            is_pole = True  # a defined value right next to an undefined one is always notable
        if is_pole:
            candidates.append(float((scan_x[i] + scan_x[i + 1]) / 2))
    deduped: list[float] = []
    for c in candidates:
        if not any(abs(c - existing) < 1e-2 for existing in deduped):
            deduped.append(c)
    return deduped


def _viewing_window(features: list[float]) -> tuple[float, float]:
    if not features:
        return -6.0, 6.0  # nothing interesting found anywhere in the coarse scan

    # For a busy/periodic function (many roots and turning points spread
    # across the whole coarse-scan range), keep only the features nearest
    # x = 0 rather than the full min/max span, or the window would end up
    # dozens of units wide and the sketch would be too small to read.
    unique_sorted = sorted({round(f, 6) for f in features}, key=abs)
    kept = unique_sorted[:10]

    xs = [*kept, 0.0]
    lo, hi = min(xs), max(xs)
    span = max(hi - lo, 2.0)
    pad = span * 0.4
    x_min, x_max = lo - pad, hi + pad
    if x_max - x_min < 6:
        mid = (x_min + x_max) / 2
        x_min, x_max = mid - 3, mid + 3
    return float(x_min), float(x_max)


def _segments(plot_x: np.ndarray, plot_y: np.ndarray) -> list[list[list[float]]]:
    finite = plot_y[np.isfinite(plot_y)]
    if finite.size == 0:
        return []
    # A generous cap so an asymptote's spike gets cut off before it dominates
    # the plot, while any genuinely large-but-finite legitimate value (a
    # steep polynomial, say) still renders in full.
    scale = float(np.percentile(np.abs(finite), 90)) or 1.0
    cap = max(scale * 20, 50.0)

    segments: list[list[list[float]]] = []
    current: list[list[float]] = []
    for x, y in zip(plot_x, plot_y):
        if np.isfinite(y) and abs(y) <= cap:
            current.append([float(x), float(y)])
        else:
            if len(current) >= 2:
                segments.append(current)
            current = []
    if len(current) >= 2:
        segments.append(current)
    return segments


def _vertical_asymptotes(plot_x: np.ndarray, segments: list[list[list[float]]]) -> list[GraphAsymptote]:
    if len(segments) < 2:
        return []
    step = float(plot_x[1] - plot_x[0])
    asymptotes: list[GraphAsymptote] = []
    for i in range(len(segments) - 1):
        end_x, start_x = segments[i][-1][0], segments[i + 1][0][0]
        gap = start_x - end_x
        # A narrow gap means the function blew up right at that boundary — a
        # genuine asymptote. A wide gap more likely means the function's
        # domain simply excludes that whole region (nothing to label there).
        if gap <= step * 6:
            loc = (end_x + start_x) / 2
            asymptotes.append(GraphAsymptote(kind="vertical", value=round(loc, 4), label=f"x = {_fmt(loc)}"))
    return asymptotes


def _horizontal_asymptotes(f, var) -> list[GraphAsymptote]:
    results: list[GraphAsymptote] = []
    for direction in (sympy.oo, -sympy.oo):
        try:
            lim = sympy.limit(f, var, direction)
            if lim.is_real and lim.is_finite:
                val = float(lim)
                if not any(abs(val - existing.value) < 1e-9 for existing in results):
                    results.append(GraphAsymptote(kind="horizontal", value=val, label=f"y = {_fmt(val)}"))
        except Exception:  # noqa: BLE001 - limit() can fail to resolve for unusual expressions
            continue
    return results


def _y_range(values: list[float]) -> tuple[float, float]:
    values = [v for v in values if np.isfinite(v)] or [0.0, 1.0]
    if 0.0 not in values:
        values.append(0.0)
    lo, hi = min(values), max(values)
    span = max(hi - lo, 2.0)
    pad = span * 0.15
    return float(lo - pad), float(hi + pad)


def _fmt(value: float) -> str:
    if not np.isfinite(value):
        return "?"
    rounded = round(value, 3)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(int(round(rounded)))
    return f"{rounded:g}"
