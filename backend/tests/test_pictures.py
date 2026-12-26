""""Picture it" for the finished library (app/content/pictures.py): every
page has a picture, every picture builds, and nothing drawn falls outside
its window."""
import pytest
from fastapi.testclient import TestClient

from app.api.routes.notes import _AVAILABLE_TOPICS, library_page
from app.content.pictures import PICTURES
from app.main import app

client = TestClient(app)
LEGACY = ("area_model_grid", "binomial_diagram")


def test_pictures_only_name_library_pages():
    assert set(PICTURES) <= set(_AVAILABLE_TOPICS)


@pytest.mark.parametrize("slug", sorted(_AVAILABLE_TOPICS))
def test_every_page_has_a_picture(slug):
    page = library_page(slug)
    assert page.diagrams or any(getattr(page, k) for k in LEGACY), f"{slug} has nothing to picture"
    if slug in PICTURES:
        assert page.visual_explanation == PICTURES[slug]["visual_explanation"]


@pytest.mark.parametrize("slug", sorted(PICTURES))
def test_marked_points_sit_inside_their_window(slug):
    def check(d):
        for p in d.marked_points:
            assert d.graph["x_min"] <= p.x <= d.graph["x_max"], (slug, p.label)
            assert d.graph["y_min"] <= p.y <= d.graph["y_max"], (slug, p.label)
        for panel in d.panels:
            check(panel)

    for d in library_page(slug).diagrams:
        if d.kind in ("function_graph", "function_grid"):
            check(d)


def test_sample_endpoint_serves_the_pictures():
    data = client.get("/api/notes/sample/right-angled-trigonometry").json()
    assert data["diagrams"][0]["kind"] == "triangle"
    assert data["diagrams"][0]["geo"]["triangle"]["angles"]["B"] == pytest.approx(90)


def test_picture_numbers_match_the_worked_examples():
    # a few spot checks that the drawn data is the worked example's data
    cf = library_page("box-plots-cumulative-frequency").diagrams[0]
    assert cf.guide_x[1] == pytest.approx(26)
    fit = library_page("least-squares-regression").diagrams[0].fit
    assert (fit["a"], fit["b"]) == (pytest.approx(1.9), pytest.approx(1.1))
    hot = library_page("scatter-graphs-and-correlation").diagrams[0].fit
    assert hot["a"] + hot["b"] * 12 == pytest.approx(89.2)
    tree = library_page("tree-and-venn-diagrams").diagrams[0]
    assert tree.tree_leaves[0]["probability"] == "5/14"
    tri = library_page("sine-cosine-rule").diagrams[0].geo["triangle"]["sides"]["AB"]
    assert round(tri, 1) == 5.8
    binom = library_page("binomial-distribution").diagrams[0].chart_bars[5].value
    assert binom == pytest.approx(0.21875)
