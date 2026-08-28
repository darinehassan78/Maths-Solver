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
