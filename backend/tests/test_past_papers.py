"""The private past-papers routes are invisible (404) to everyone who is not
an ADMIN_EMAILS account, and serve sets to an admin."""
import json

import pytest
from fastapi.testclient import TestClient

from app.auth.dependencies import get_current_user_optional
from app.config import get_settings
from app.db.models import User
from app.main import app

client = TestClient(app)


@pytest.fixture
def private_dir(tmp_path, monkeypatch):
    root = tmp_path / "past_papers" / "p"
    root.mkdir(parents=True)
    (root / "q1.png").write_bytes(b"\x89PNG fake")
    index = {"papers": [{"id": "p", "label": "Test P2", "paper": 2, "questions": [
        {"n": 1, "image": "p/q1.png", "marks": 5, "topic": 5, "subtopic": "x", "parts": []}]}]}
    (tmp_path / "past_papers" / "index.json").write_text(json.dumps(index), encoding="utf-8")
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
        assert client.get("/api/past-papers").status_code == 404
        assert client.get("/api/past-papers/questions", params={"topic": 5}).status_code == 404


def test_open_switch_allows_no_login(private_dir, monkeypatch):
    _as(None)
    monkeypatch.setattr(get_settings(), "past_papers_open", True)
    assert client.get("/api/past-papers").status_code == 200


def test_papers_are_chronological():
    from app.api.routes.past_papers import _chronological

    ids = ["2024-nov-tz1-p2", "2021-may-tz2-p2", "2022-nov-p2", "2021-may-tz1-p2", "2024-may-tz1-p2"]
    ordered = sorted(({"id": i, "paper": 2} for i in ids), key=_chronological)
    assert [p["id"] for p in ordered] == [
        "2021-may-tz1-p2", "2021-may-tz2-p2", "2022-nov-p2", "2024-may-tz1-p2", "2024-nov-tz1-p2",
    ]


def test_admin_gets_sets(private_dir):
    _as("Boss@Example.com")
    listing = client.get("/api/past-papers").json()
    assert listing["papers"][0]["count"] == 1
    assert next(t for t in listing["topics"] if t["number"] == 5)["count"] == 1
    data = client.get("/api/past-papers/questions", params={"topic": 5}).json()
    assert data["questions"][0]["image"].startswith("data:image/png;base64,")
    assert client.get("/api/past-papers/questions", params={"paper": "p"}).json()["title"] == "Test P2"
