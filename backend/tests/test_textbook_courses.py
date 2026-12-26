"""Textbook courses (app/content/textbook_courses): the manifest is
well-formed, every generated page validates, and the endpoints list and
serve them without touching the finished library."""
from fastapi.testclient import TestClient

from app.api.routes.notes import _AVAILABLE_TOPICS
from app.content.textbook_courses import COURSES, iter_pages, load_page, page_path
from app.core.curriculum_data import TOPICS, Curriculum
from app.main import app

client = TestClient(app)


def test_manifest_slugs_unique_and_topics_valid():
    curricula = {c.value for c in Curriculum}
    for course in COURSES:
        assert course["curriculum"] in curricula
        assert set(course["applicable_curricula"]) <= curricula
        slugs = [page["slug"] for _, _, page in iter_pages(course)]
        assert len(slugs) == len(set(slugs))
        for _, _, page in iter_pages(course):
            assert page["topic"] in TOPICS


def test_course_slugs_never_collide_with_finished_library():
    for course in COURSES:
        for _, _, page in iter_pages(course):
            assert page["slug"] not in _AVAILABLE_TOPICS


def test_generated_pages_validate():
    for course in COURSES:
        for _, _, page in iter_pages(course):
            if page_path(course["id"], page["slug"]).exists():
                note = load_page(course["id"], page["slug"])
                assert note.curriculum == course["curriculum"]
                assert note.applicable_curricula == course["applicable_curricula"]


def test_courses_endpoint_lists_every_page():
    data = client.get("/api/notes/courses").json()
    listed = {
        page["slug"]
        for course in data["courses"]
        for book in course["books"]
        for chapter in book["chapters"]
        for page in chapter["pages"]
    }
    expected = {page["slug"] for course in COURSES for _, _, page in iter_pages(course)}
    assert listed == expected


def test_course_page_endpoint_404s():
    assert client.get("/api/notes/courses/edexcel-ial/not-a-page").status_code == 404
    assert client.get("/api/notes/courses/no-such-course/p1-surds").status_code == 404


def test_course_pages_not_in_finished_library_listing():
    slugs = set(client.get("/api/notes/available").json()["slugs"])
    for course in COURSES:
        for _, _, page in iter_pages(course):
            assert page["slug"] not in slugs
