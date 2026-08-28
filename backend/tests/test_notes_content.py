from app.content.completing_the_square import COMPLETING_THE_SQUARE
from app.core.curriculum_data import Curriculum
from app.schemas.notes import NoteContent
from app.tools.notes_verification import verify_quadratic_graph_spec
from app.tools.sympy_tools import numeric_substitution_check, simplify_and_compare


def test_content_matches_schema():
    # Constructing it in completing_the_square.py already validates this,
    # but assert the type explicitly so a future refactor can't silently
    # swap in a plain dict that skips Pydantic validation.
    assert isinstance(COMPLETING_THE_SQUARE, NoteContent)


def test_content_is_marked_verified():
    assert COMPLETING_THE_SQUARE.verified is True


def test_main_worked_example_is_mathematically_correct():
    # x^2 + 6x + 5 = (x+3)^2 - 4, vertex (-3, -4) — independently
    # recomputed with SymPy, not trusted from the content file's prose.
    equivalence = simplify_and_compare("x**2 + 6*x + 5", "(x+3)**2 - 4")
    assert equivalence["equivalent"] is True

    vertex = numeric_substitution_check("x**2 + 6*x + 5", {"x": -3}, -4)
    assert vertex["matches_expected"] is True


def test_quick_practice_answer_is_mathematically_correct():
    # x^2 - 8x + 7 = (x-4)^2 - 9, vertex (4, -9)
    equivalence = simplify_and_compare("x**2 - 8*x + 7", "(x-4)**2 - 9")
    assert equivalence["equivalent"] is True

    vertex = numeric_substitution_check("x**2 - 8*x + 7", {"x": 4}, -9)
    assert vertex["matches_expected"] is True


def test_challenge_answer_is_mathematically_correct():
    # 2x^2 - 12x + 7 = 2(x-3)^2 - 11, vertex (3, -11)
    equivalence = simplify_and_compare("2*x**2 - 12*x + 7", "2*(x-3)**2 - 11")
    assert equivalence["equivalent"] is True

    vertex = numeric_substitution_check("2*x**2 - 12*x + 7", {"x": 3}, -11)
    assert vertex["matches_expected"] is True


def test_graph_spec_is_present_and_mathematically_correct():
    graph = COMPLETING_THE_SQUARE.graph
    assert graph is not None
    result = verify_quadratic_graph_spec(graph.model_dump())
    assert result["is_correct"] is True, result["issues"]


def test_applicable_curricula_are_populated_with_valid_curriculum_names():
    applicable = COMPLETING_THE_SQUARE.applicable_curricula
    assert len(applicable) >= 5  # this topic is genuinely widespread
    valid_names = {c.value for c in Curriculum}
    assert set(applicable) <= valid_names, "every entry must match the shared Curriculum taxonomy"
    # the notes' own pitched-at curriculum must be included in the list
    assert COMPLETING_THE_SQUARE.curriculum in applicable


def test_worked_example_steps_are_present_and_ordered():
    steps = COMPLETING_THE_SQUARE.worked_example.steps
    assert [s.step_number for s in steps] == list(range(1, len(steps) + 1))


def test_all_required_sections_are_non_empty():
    content = COMPLETING_THE_SQUARE
    assert content.topic_title
    assert content.why_it_matters
    assert len(content.key_ideas) >= 3
    assert len(content.formulas) >= 1
    assert content.visual_explanation
    assert content.worked_example.steps
    assert content.why_the_method_works
    assert len(content.common_mistakes) >= 2
    assert len(content.exam_tips) >= 2
    assert content.memory_trick
    assert content.quick_practice.prompt and content.quick_practice.answer
    assert content.challenge_question.prompt and content.challenge_question.answer
