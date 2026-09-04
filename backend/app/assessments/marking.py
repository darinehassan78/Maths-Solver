"""Automatic marking engine (Rule 10 of the spec).

Supports exact/fraction/decimal-tolerance/percentage/algebraically-
equivalent/multiple-choice/multiple-valid-answer marking, so a
mathematically equivalent but differently-written answer is never marked
wrong. Symbolic comparison uses SymPy's `parse_expr` with an explicit,
restricted global_dict (no `__builtins__`, only named maths symbols/
functions) so student-supplied text is never handed to a bare `eval`.
"""
import re

import sympy
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    standard_transformations,
)

from app.assessments.schemas import MarkResult, Question

# convert_xor isn't in standard_transformations by default, but exam-style
# answers (and this bank's own content) write powers as "^" (e.g. "3^6"),
# not Python's "**" -- without it "^" parses as bitwise XOR instead.
_TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application, convert_xor)

# Standard "safe eval" recipe for SymPy's parser: build the eval namespace
# from SymPy's own public API (so auto_number's Integer/Float/Rational
# wrappers and named functions like sqrt/sin/cos all resolve), then
# explicitly zero out __builtins__ so no Python builtin (import, exec,
# open, __import__, ...) is reachable from parsed text. This is what
# blocks a student answer from ever reaching a bare, unrestricted eval.
_SAFE_GLOBAL_DICT: dict = {}
exec("from sympy import *", _SAFE_GLOBAL_DICT)
_SAFE_GLOBAL_DICT["__builtins__"] = {}

# Reject anything containing characters/words that have no business in a
# maths answer before it ever reaches parse_expr — belt-and-braces on top
# of the empty __builtins__ dict above. Applied AFTER _normalise_symbols
# below, so by this point the string is already pure ASCII.
_SAFE_ANSWER_PATTERN = re.compile(r"^[0-9a-zA-Z+\-*/^().,=<>\s_]{1,160}$")

# Simple literal character substitutions applied before anything else --
# the special-character toolbar in the UI inserts these Unicode symbols
# directly (degree, pi, times, divide, superscript 2/3, theta, infinity),
# so answers typed with them must be understood, not just tolerated.
_LITERAL_REPLACEMENTS = [
    ("π", "pi"),
    ("θ", "theta"),
    ("×", "*"),
    ("÷", "/"),
    ("²", "^2"),
    ("³", "^3"),
    ("∞", "oo"),
    ("°", ""),  # degree sign: angle answers are compared as plain numbers
]


def _normalise_symbols(s: str) -> str:
    """Turns the special characters the answer toolbar can insert into
    plain ASCII SymPy understands. Order matters: root replacements run
    before the literal table so "∛(...)"/"√(...)" aren't half-mangled by
    the later pi/theta substitutions (neither symbol overlaps root
    syntax, but keeping roots first keeps the two passes independent).
    """
    s = s.strip()
    s = re.sub(r"∛\(([^()]*)\)", r"root(\1,3)", s)
    s = re.sub(r"∛\s*([0-9A-Za-z.]+)", r"root(\1,3)", s)
    s = s.replace("√(", "sqrt(")
    s = re.sub(r"√\s*([0-9A-Za-z.]+)", r"sqrt(\1)", s)
    for old, new in _LITERAL_REPLACEMENTS:
        s = s.replace(old, new)
    return s


class AnswerType:
    EXACT = "exact"
    NUMERIC_TOLERANCE = "numeric_tolerance"
    FRACTION_EQUIVALENT = "fraction_equivalent"
    PERCENTAGE = "percentage"
    ALGEBRAIC_EQUIVALENT = "algebraic_equivalent"
    MULTIPLE_CHOICE = "multiple_choice"
    MULTIPLE_VALID = "multiple_valid"


def _normalise(s: str) -> str:
    return _normalise_symbols(s).strip().lower().replace(" ", "").replace("$", "")


def _is_safe(s: str) -> bool:
    return bool(_SAFE_ANSWER_PATTERN.match(s.strip())) and "__" not in s


def _safe_parse(s: str):
    s = _normalise_symbols(s)
    if not _is_safe(s):
        return None
    try:
        expr = sympy.parse_expr(s, local_dict=_SAFE_GLOBAL_DICT, global_dict=_SAFE_GLOBAL_DICT, transformations=_TRANSFORMATIONS)
    except (sympy.SympifyError, SyntaxError, TypeError, ValueError):
        return None
    # A bare "e" parses as an unbound Symbol, not Euler's number -- the
    # toolbar's "e" button means the constant, so treat it that way here
    # rather than requiring students to type sympy's capital "E".
    return expr.subs(sympy.Symbol("e"), sympy.E)


def mark_exact(student_answer: str, correct_answer: str) -> bool:
    return _normalise(student_answer) == _normalise(correct_answer)


def mark_numeric_tolerance(student_answer: str, correct_answer: str, tolerance: float = 0.01) -> bool:
    def to_number(s: str) -> float | None:
        s = _normalise_symbols(s).strip().replace(",", "")
        try:
            return float(s)
        except ValueError:
            pass
        # Handles a pi/sqrt-valued numeric answer (e.g. "2pi", "sqrt(50)")
        # typed via the toolbar rather than a plain decimal.
        expr = _safe_parse(s)
        if expr is None or not expr.is_number:
            return None
        try:
            return float(expr)
        except TypeError:
            return None

    student_val = to_number(student_answer)
    correct_val = to_number(correct_answer)
    if student_val is None or correct_val is None:
        return mark_exact(student_answer, correct_answer)
    return abs(student_val - correct_val) <= tolerance


def mark_fraction_or_algebraic_equivalent(student_answer: str, correct_answer: str) -> bool:
    student_expr = _safe_parse(student_answer)
    correct_expr = _safe_parse(correct_answer)
    if student_expr is None or correct_expr is None:
        return mark_exact(student_answer, correct_answer)
    try:
        return sympy.simplify(student_expr - correct_expr) == 0
    except (TypeError, ValueError):
        return False


def mark_percentage(student_answer: str, correct_answer: str, tolerance: float = 0.1) -> bool:
    def to_number(s: str) -> float | None:
        s = _normalise_symbols(s).strip().replace("%", "")
        try:
            return float(s)
        except ValueError:
            return None

    student_val = to_number(student_answer)
    correct_val = to_number(correct_answer)
    if student_val is None or correct_val is None:
        return mark_exact(student_answer, correct_answer)
    return abs(student_val - correct_val) <= tolerance


def mark_multiple_choice(student_index: int, correct_index: int) -> bool:
    return student_index == correct_index


def mark_multiple_valid(student_answer: str, accepted_answers: list[str]) -> bool:
    return any(
        mark_exact(student_answer, a) or mark_fraction_or_algebraic_equivalent(student_answer, a)
        for a in accepted_answers
    )


def mark_question(question: Question, student_answer: str) -> MarkResult:
    answer_type = question.answer_type
    if answer_type == AnswerType.EXACT:
        correct = mark_exact(student_answer, question.answer)
    elif answer_type == AnswerType.NUMERIC_TOLERANCE:
        correct = mark_numeric_tolerance(student_answer, question.answer)
    elif answer_type in (AnswerType.FRACTION_EQUIVALENT, AnswerType.ALGEBRAIC_EQUIVALENT):
        correct = mark_fraction_or_algebraic_equivalent(student_answer, question.answer)
    elif answer_type == AnswerType.PERCENTAGE:
        correct = mark_percentage(student_answer, question.answer)
    elif answer_type == AnswerType.MULTIPLE_CHOICE:
        try:
            correct = mark_multiple_choice(int(student_answer), question.correct_option_index)
        except (ValueError, TypeError):
            correct = False
    elif answer_type == AnswerType.MULTIPLE_VALID:
        correct = mark_multiple_valid(student_answer, [question.answer, *question.accepted_equivalents])
    else:
        correct = mark_exact(student_answer, question.answer)

    return MarkResult(
        question_id=question.id,
        correct=correct,
        marks_awarded=question.marks if correct else 0,
        marks_available=question.marks,
        feedback=(
            "Correct."
            if correct
            else f"Not quite — the correct answer is {question.answer}. See the worked solution for the full method."
        ),
    )
