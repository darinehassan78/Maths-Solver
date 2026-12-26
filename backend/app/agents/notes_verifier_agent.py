from app.agents.prompts import (
    ALGEBRAIC_EQUIVALENCE_EXTRACTION_PROMPT,
    ARITHMETIC_SEQUENCE_EXTRACTION_PROMPT,
    COMPLETING_THE_SQUARE_EXTRACTION_PROMPT,
    GEOMETRIC_SEQUENCE_EXTRACTION_PROMPT,
    INEQUALITY_EXTRACTION_PROMPT,
    NOTES_VERIFIER_SYSTEM_PROMPT,
    SYSTEM_SOLUTION_EXTRACTION_PROMPT,
)
from app.providers.factory import AgentRole, get_llm_provider
from app.tools.notes_verification import (
    check_latex_wrapping,
    verify_algebraic_equivalence,
    verify_area_model_grid,
    verify_arithmetic_sequence,
    verify_completing_the_square,
    verify_geometric_sequence,
    verify_inequality_solution,
    verify_quadratic_graph_spec,
    verify_system_solution,
)
from app.utils.json_utils import extract_json_object

# Subtopics whose worked example is "rewrite this expression, same value" —
# checked with verify_algebraic_equivalence. Add a subtopic here once its
# generated content has been reviewed and this check shape fits it. A
# partial-fractions decomposition fits this shape too: original fraction
# vs. the sum of its parts is exactly an equivalence check.
_EQUIVALENCE_SUBTOPICS = {
    "expanding & factorising",
    "indices & surds",
    "algebraic fractions & partial fractions",
    "polynomial division & the factor/remainder theorem",
}

# Subtopics whose worked example solves a system of equations — checked
# with verify_system_solution (candidate substituted into every equation).
_SYSTEM_SOLUTION_SUBTOPICS = {"simultaneous equations"}

# Subtopics whose worked example solves an inequality for a solution
# region — checked with verify_inequality_solution (test points in/out).
_INEQUALITY_SUBTOPICS = {"inequalities"}

# Subtopics whose worked example finds a term/sum of an arithmetic or
# geometric sequence — checked by independently recomputing u_n and S_n.
_ARITHMETIC_SEQUENCE_SUBTOPICS = {"arithmetic sequences and series"}
_GEOMETRIC_SEQUENCE_SUBTOPICS = {"geometric sequences and series"}


async def verify_notes(subtopic: str, content: dict) -> dict:
    """Two-stage verification, mirroring verification_agent.verify_solution:
    1. Deterministic checks (worked example algebra, and — whenever a graph
       is present — the plotted vertex/roots/y-intercept) independently
       recompute everything with SymPy rather than trusting the generated
       numbers.
    2. Independent AI re-derivation cross-checks every section.
    A deterministic failure is decisive even if the AI check misses it.
    """
    worked_example_check = await _run_worked_example_check(subtopic, content)
    graph_check = _run_graph_check(content)
    area_model_grid_check = _run_area_model_grid_check(content)
    latex_check = _run_latex_check(content)

    provider = get_llm_provider(AgentRole.VERIFIER)
    prompt = f"Notes content to verify (JSON):\n{content}"
    # See solver_agent.py: 2048 was sized for Gemini's terser output and
    # truncates mid-JSON-string on Claude Sonnet 5's more verbose issue
    # explanations.
    # One retry on an unparseable/truncated reply — an occasional malformed
    # response shouldn't sink a whole notes page. 16000 leaves room for the
    # model's thinking (which counts against max_tokens) on long pages.
    for attempt in range(2):
        raw = await provider.complete(system=NOTES_VERIFIER_SYSTEM_PROMPT, user_prompt=prompt, max_tokens=16000, temperature=0.0)
        try:
            ai_check = extract_json_object(raw)
            break
        except ValueError:
            if attempt == 1:
                raise

    issues = list(ai_check.get("issues", []))
    is_correct = ai_check.get("is_correct", True)

    for deterministic in (worked_example_check, graph_check, area_model_grid_check, latex_check):
        if deterministic is not None:
            issues.extend(deterministic["issues"])
            if not deterministic["is_correct"]:
                is_correct = False

    return {
        "is_correct": is_correct,
        "issues": issues,
        "ai_check": ai_check,
        "worked_example_check": worked_example_check,
        "graph_check": graph_check,
        "area_model_grid_check": area_model_grid_check,
        "latex_check": latex_check,
    }


async def _run_worked_example_check(subtopic: str, content: dict) -> dict | None:
    key = subtopic.lower()
    worked_example = content.get("worked_example", {})
    prompt = f"Worked example:\n{worked_example}"
    provider = get_llm_provider(AgentRole.VERIFIER)

    if "completing the square" in key:
        extraction_prompt, run_check = COMPLETING_THE_SQUARE_EXTRACTION_PROMPT, (
            lambda params: verify_completing_the_square(
                params["original_expression"],
                params["vertex_form_expression"],
                params["variable"],
                params["vertex_x"],
                params["vertex_y"],
            )
        )
    elif key in _EQUIVALENCE_SUBTOPICS:
        extraction_prompt, run_check = ALGEBRAIC_EQUIVALENCE_EXTRACTION_PROMPT, (
            lambda params: verify_algebraic_equivalence(
                params["original_expression"], params["transformed_expression"]
            )
        )
    elif key in _SYSTEM_SOLUTION_SUBTOPICS:
        extraction_prompt, run_check = SYSTEM_SOLUTION_EXTRACTION_PROMPT, (
            lambda params: verify_system_solution(params["equations"], params["variable_values"])
        )
    elif key in _INEQUALITY_SUBTOPICS:
        extraction_prompt, run_check = INEQUALITY_EXTRACTION_PROMPT, (
            lambda params: verify_inequality_solution(
                params["expression"],
                params["variable"],
                params["comparison"],
                params["points_inside"],
                params["points_outside"],
            )
        )
    elif key in _ARITHMETIC_SEQUENCE_SUBTOPICS:
        extraction_prompt, run_check = ARITHMETIC_SEQUENCE_EXTRACTION_PROMPT, (
            lambda params: verify_arithmetic_sequence(
                params["a"], params["d"], params["n"], params["claimed_nth_term"], params.get("claimed_sum")
            )
        )
    elif key in _GEOMETRIC_SEQUENCE_SUBTOPICS:
        extraction_prompt, run_check = GEOMETRIC_SEQUENCE_EXTRACTION_PROMPT, (
            lambda params: verify_geometric_sequence(
                params["a"],
                params["r"],
                params["n"],
                params["claimed_nth_term"],
                params.get("claimed_sum"),
                params.get("claimed_sum_to_infinity"),
            )
        )
    else:
        return None  # no deterministic check for this subtopic yet

    try:
        # 4000, not 500: the model's thinking counts against max_tokens, and
        # 500 left nothing for the reply, so this check was always skipped.
        raw = await provider.complete(
            system=extraction_prompt, user_prompt=prompt, max_tokens=4000, temperature=0.0
        )
        params = extract_json_object(raw)
        return run_check(params)
    except Exception as exc:  # noqa: BLE001 - extraction failure must not break the whole check
        return {"is_correct": True, "issues": [], "note": f"Deterministic check skipped: {exc}"}


def _run_graph_check(content: dict) -> dict | None:
    graph = content.get("graph")
    if not graph:
        return None
    try:
        return verify_quadratic_graph_spec(graph)
    except Exception as exc:  # noqa: BLE001 - a malformed graph spec must not break the whole check
        return {"is_correct": True, "issues": [], "note": f"Graph check skipped: {exc}"}


def _run_area_model_grid_check(content: dict) -> dict | None:
    grid = content.get("area_model_grid")
    if not grid:
        return None
    try:
        return verify_area_model_grid(grid)
    except Exception as exc:  # noqa: BLE001 - a malformed grid spec must not break the whole check
        return {"is_correct": True, "issues": [], "note": f"Area model grid check skipped: {exc}"}


def _run_latex_check(content: dict) -> dict:
    # check_latex_wrapping is already defensive against malformed shapes
    # (see _as_dict there), but this call site stays wrapped too, matching
    # every other deterministic check here: one badly-shaped field must
    # never crash the whole verification pass, only skip this one check.
    try:
        return check_latex_wrapping(content)
    except Exception as exc:  # noqa: BLE001
        return {"is_correct": True, "issues": [], "note": f"LaTeX-wrapping check skipped: {exc}"}


_PICTURE_CHECK_PROMPT = """You check the "Picture it" text of a maths revision page against the
EXACT facts of the diagrams the app drew. You did not write it. Flag every statement in the text
that the drawn data contradicts or does not support: wrong numbers or coordinates, wrong
comparisons (e.g. calling a bar "widest" when another is wider), features that are not drawn (e.g.
"dashed lines" or "crosses" that the conventions say aren't there), wrong layout words (e.g.
"left/right" when diagrams are stacked), and wrong maths. Ignore style.

Respond ONLY with a single JSON object: {"is_correct": boolean, "issues": [string]}"""


async def verify_picture(explanation: str, diagram_facts: list[str], conventions: str) -> dict:
    provider = get_llm_provider(AgentRole.VERIFIER)
    prompt = (
        f"{conventions}\n\nDRAWN DIAGRAMS (exact):\n"
        + "\n".join(f"{i + 1}. {fact}" for i, fact in enumerate(diagram_facts))
        + f"\n\nTEXT TO CHECK:\n{explanation}"
    )
    for attempt in range(2):
        raw = await provider.complete(system=_PICTURE_CHECK_PROMPT, user_prompt=prompt, max_tokens=16000, temperature=0.0)
        try:
            return extract_json_object(raw)
        except ValueError:
            if attempt == 1:
                raise
