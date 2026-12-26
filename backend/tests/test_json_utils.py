import pytest

from app.utils.json_utils import extract_json_object


def test_parses_valid_json_unchanged():
    result = extract_json_object('{"answer": "x = 2"}')
    assert result == {"answer": "x = 2"}


def test_repairs_unescaped_latex_backslash_with_unambiguous_letter():
    # \s, \q are not valid JSON escapes at all -> unambiguous repair case.
    raw = r'{"steps": "\sqrt{x} + \quad y"}'
    result = extract_json_object(raw)
    assert result == {"steps": r"\sqrt{x} + \quad y"}


def test_repairs_latex_that_collides_with_a_valid_json_escape_letter():
    # \f, \t, \n, \r, \b ARE valid JSON escapes (form feed, tab, newline,
    # carriage return, backspace) but also start common LaTeX commands.
    # This app biases toward "it's LaTeX" for all of these (see module
    # docstring in json_utils.py) since embedded control characters are
    # essentially never actually intended in this domain.
    raw = r'{"steps": "\frac{1}{2} + \tan(x) - \nabla f + \rho + \beta"}'
    result = extract_json_object(raw)
    assert result == {"steps": r"\frac{1}{2} + \tan(x) - \nabla f + \rho + \beta"}


def test_leaves_structurally_unambiguous_escapes_intact():
    raw = r'{"steps": "a \"quoted\" path\\file and 1\/2"}'
    result = extract_json_object(raw)
    assert result == {"steps": r'a "quoted" path\file and 1/2'}


def test_leaves_valid_unicode_escape_intact():
    raw = r'{"steps": "angle ≤ 90"}'
    result = extract_json_object(raw)
    assert result == {"steps": "angle ≤ 90"}


def test_leaves_already_valid_double_backslash_intact():
    # A model that correctly double-escaped should not be corrupted by repair.
    raw = '{"steps": "\\\\alpha + \\\\beta"}'  # JSON source: \\alpha + \\beta
    result = extract_json_object(raw)
    assert result == {"steps": "\\alpha + \\beta"}


def test_repairs_mixed_valid_and_invalid_escapes_in_one_string():
    # One correctly-escaped backslash immediately followed by an incorrectly
    # -escaped one — the failure mode that broke a naive regex-lookahead fix.
    raw = '{"steps": "\\\\alpha \\sin(x)"}'  # JSON source: \\alpha \sin(x)
    result = extract_json_object(raw)
    assert result == {"steps": "\\alpha \\sin(x)"}


def test_preserves_genuine_newline_before_a_new_sentence():
    # The real bug this guards against: a vision transcription with actual
    # line breaks between parts of a question got its \n before a new,
    # capitalised sentence wrongly treated as unescaped LaTeX, corrupting
    # it into literal "\n" text and gluing surrounding prose together.
    raw = r'{"text": "[with/without GDC]\nConsider the graph G of the function."}'
    result = extract_json_object(raw)
    assert result == {"text": "[with/without GDC]\nConsider the graph G of the function."}


def test_preserves_genuine_newline_before_a_labelled_part():
    raw = r'{"text": "...of the two graphs. [2]\n(a) Sketch the graphs of G."}'
    result = extract_json_object(raw)
    assert result == {"text": "...of the two graphs. [2]\n(a) Sketch the graphs of G."}


def test_repairs_and_preserves_newline_in_the_same_string():
    # \t followed by a lowercase letter ("tan") -> LaTeX, needs repair.
    # \n followed by an uppercase letter ("Then") -> genuine newline.
    raw = r'{"text": "Compute \tan(x).\nThen simplify."}'
    result = extract_json_object(raw)
    assert result == {"text": "Compute \\tan(x).\nThen simplify."}


def test_strips_markdown_fence():
    raw = '```json\n{"answer": "42"}\n```'
    assert extract_json_object(raw) == {"answer": "42"}


def test_raises_when_no_json_object_present():
    with pytest.raises(ValueError):
        extract_json_object("no json here")


# --- parse_partial_json_object: Logic's live (streamed) answer ---------------

from app.utils.json_utils import parse_partial_json_object  # noqa: E402

_FULL = (
    '{"topic": "Calculus", "given": "$f(x) = x^3$", "find": "$\frac{dy}{dx}$", '
    '"steps": [{"step_number": 1, "work": "$3x^2$", "explanation": "Power rule"}, '
    '{"step_number": 2, "work": "done", "explanation": "End"}], "final_answer": "$3x^2$"}'
)


def test_partial_returns_none_before_any_complete_field():
    assert parse_partial_json_object("") is None
    assert parse_partial_json_object('{"topic": "Calc') is None


def test_partial_keeps_only_finished_fields():
    cut = _FULL.index('"find"') + 12  # part-way through the "find" value
    assert parse_partial_json_object(_FULL[:cut]) == {"topic": "Calculus", "given": "$f(x) = x^3$"}


def test_partial_shows_finished_steps_only():
    cut = _FULL.index('{"step_number": 2') + 25
    partial = parse_partial_json_object(_FULL[:cut])
    assert partial["steps"][0] == {"step_number": 1, "work": "$3x^2$", "explanation": "Power rule"}
    assert all(s.get("work") != "done" for s in partial["steps"])
    assert "final_answer" not in partial


def test_partial_repairs_latex_backslashes():
    cut = _FULL.index('"steps"')
    assert parse_partial_json_object(_FULL[:cut])["find"] == "$\frac{dy}{dx}$"


def test_partial_of_complete_text_equals_full_parse():
    assert parse_partial_json_object(_FULL) == extract_json_object(_FULL)


def test_partial_never_raises_on_any_prefix():
    for i in range(len(_FULL) + 1):
        result = parse_partial_json_object(_FULL[:i])
        assert result is None or isinstance(result, dict)
