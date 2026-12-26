"""The private chapter-review routes follow the past papers' rule: 404 for
everyone but an ADMIN_EMAILS account (or PAST_PAPERS_OPEN), and sets for an admin."""
import json

import pytest
from fastapi.testclient import TestClient

from app.auth.dependencies import get_current_user_optional
from app.chapter_reviews.build import _starts_on_page
from app.config import get_settings
from app.db.models import User
from app.main import app

client = TestClient(app)


@pytest.fixture
def private_dir(tmp_path, monkeypatch):
    root = tmp_path / "chapter_reviews" / "p1-ch1"
    root.mkdir(parents=True)
    (root / "q1.png").write_bytes(b"\x89PNG fake")
    index = {"reviews": [{"id": "p1-ch1", "book": "P1", "book_label": "Pure Mathematics 1", "chapter": 1,
                          "title": "Algebraic expressions", "questions": [{"n": 1, "label": "1", "image": "p1-ch1/q1.png"}]}]}
    (tmp_path / "chapter_reviews" / "index.json").write_text(json.dumps(index), encoding="utf-8")
    monkeypatch.setattr(get_settings(), "private_content_dir", str(tmp_path))
    monkeypatch.setattr(get_settings(), "admin_emails", "boss@example.com")
    monkeypatch.setattr(get_settings(), "past_papers_open", False)  # independent of the local .env
    yield
    app.dependency_overrides.clear()


def _as(email):
    app.dependency_overrides[get_current_user_optional] = lambda: (
        User(id="u", email=email, hashed_password="x") if email else None
    )


def test_hidden_from_anonymous_and_students(private_dir):
    for who in (None, "student@example.com"):
        _as(who)
        assert client.get("/api/chapter-reviews").status_code == 404
        assert client.get("/api/chapter-reviews/questions", params={"review": "p1-ch1"}).status_code == 404


def test_admin_gets_sets(private_dir):
    _as("boss@example.com")
    listing = client.get("/api/chapter-reviews").json()["reviews"]
    assert listing[0]["count"] == 1 and listing[0]["solved"] == 0
    data = client.get("/api/chapter-reviews/questions", params={"review": "p1-ch1"}).json()
    assert data["title"] == "Pure Mathematics 1 · Chapter review 1: Algebraic expressions"
    assert data["questions"][0]["image"].startswith("data:image/png;base64,")
    assert data["questions"][0]["parts"] == []
    assert client.get("/api/chapter-reviews/questions", params={"review": "nope"}).status_code == 404


def test_question_starts_skip_icons_and_sub_parts():
    band = (100, 120)
    lines = [
        (10, 30, [(40, 70), (105, 115), (140, 400)]),  # exam icon, then the number "2": a new question
        (40, 60, [(140, 160), (170, 400)]),  # sub-part "a" at the text indent: not a new question
        (70, 90, [(110, 130), (140, 300)]),  # number "3" with no icon
        (100, 120, [(140, 600)]),  # plain text line
    ]
    assert _starts_on_page(lines, band, width=1200) == [10, 70]
