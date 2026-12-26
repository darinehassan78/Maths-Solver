"""Syllabus order (app/content/syllabus.py): every finished page sits in the
syllabus of each curriculum it claims to belong to, exactly once, and the
endpoint serves every curriculum with known colours."""
from collections import Counter

from fastapi.testclient import TestClient

from app.api.routes.notes import _AVAILABLE_GUIDES, _AVAILABLE_TOPICS
from app.content.syllabus import OUT_OF_SYLLABUS, PAGE_SECTION, SECTION_COLOUR, SYLLABI, iter_items
from app.content.textbook_courses import get_course, iter_pages
from app.core.curriculum_data import Curriculum
from app.main import app

client = TestClient(app)
LIBRARY = {**_AVAILABLE_TOPICS, **_AVAILABLE_GUIDES}
COLOURS = {"blue", "purple", "green", "orange", "pink", "magenta", "teal", "yellow", "indigo", "red", "cyan", "slate", "amber"}


def test_every_applicable_page_is_placed_exactly_once():
    for curriculum, sections in SYLLABI.items():
        slugs = [i for i in iter_items(sections) if isinstance(i, str)]
        course_slugs = [i["slug"] for i in iter_items(sections) if isinstance(i, dict) and "course" in i]
        assert len(course_slugs) == len(set(course_slugs)), f"{curriculum}: course page listed twice"
        for item in iter_items(sections):
            if isinstance(item, dict) and "course" in item:
                assert any(p["slug"] == item["slug"] for _, _, p in iter_pages(get_course(item["course"]))), item
        dupes = [s for s, n in Counter(slugs).items() if n > 1]
        assert not dupes, f"{curriculum}: listed twice: {dupes}"
        unknown = [s for s in slugs if s not in LIBRARY]
        assert not unknown, f"{curriculum}: unknown slugs {unknown}"
        not_applicable = [s for s in slugs if curriculum not in LIBRARY[s].applicable_curricula]
        assert not not_applicable, f"{curriculum}: pages that don't list this curriculum: {not_applicable}"
        excluded = OUT_OF_SYLLABUS.get(curriculum, {})
        missing = [
            s for s, c in LIBRARY.items()
            if curriculum in c.applicable_curricula and s not in slugs and s not in excluded
        ]
        assert not missing, f"{curriculum}: applicable pages not placed: {missing}"


def test_sections_numbered_in_order_with_known_colours():
    for curriculum, sections in SYLLABI.items():
        numbers = [s["number"] for s in sections]
        assert numbers == sorted(numbers) and len(set(numbers)) == len(numbers), curriculum
        for s in sections:
            assert s["colour"] in COLOURS, (curriculum, s["title"])
            assert s["groups"] and all(g["items"] for g in s["groups"]), (curriculum, s["title"])
        # Adjacent sections never share a colour.
        colours = [s["colour"] for s in sections]
        assert all(a != b for a, b in zip(colours, colours[1:])), curriculum


def test_ib_courses_follow_the_five_ib_topics():
    for curriculum in (Curriculum.IB_AA_SL, Curriculum.IB_AA_HL, Curriculum.IB_AI_SL, Curriculum.IB_AI_HL):
        titles = [s["title"] for s in SYLLABI[curriculum.value]]
        assert titles == [
            "Number and Algebra", "Functions", "Geometry and Trigonometry", "Statistics and Probability", "Calculus",
        ]


def test_every_page_has_a_default_section():
    assert set(LIBRARY) <= set(PAGE_SECTION)
    assert set(PAGE_SECTION.values()) <= set(SECTION_COLOUR)
    assert set(SECTION_COLOUR.values()) <= COLOURS


def test_syllabus_endpoint_covers_every_curriculum():
    data = client.get("/api/notes/syllabus").json()
    assert set(data["curricula"]) == {c.value for c in Curriculum}
    other = [i["slug"] for s in data["curricula"][Curriculum.OTHER.value] for g in s["groups"] for i in g["items"]]
    assert sorted(other) == sorted(LIBRARY)
    for sections in data["curricula"].values():
        for s in sections:
            for g in s["groups"]:
                for item in g["items"]:
                    assert item["available"] == (item["slug"] is not None) == (item["href"] is not None)
                    assert item["title"]
