"""Builds the PRIVATE Edexcel IAL "Chapter review" sets from the student books
(see .gitignore: backend/private_content/ is never committed or deployed).

    python -m app.chapter_reviews.build --crop            # questions -> images (no AI)
    python -m app.chapter_reviews.build --solve p1-ch1    # model answers (1 AI call per question)

The books are scans with no text layer, so questions are found from the page
pixels: question numbers start in a fixed x band (one for left-hand pages,
one for right-hand), with the text indent to its right, so a line whose first
ink starts in that band begins a new question. Exam icons (E, P, E/P) sit
left of the band and are kept in the crop. Each review's page range was
read off the book (pixel rows at 150 dpi): from just under the "Chapter
review" label to the top of the Challenge / Summary of key points box. The
Challenge box becomes the last item.
"""
import argparse
import asyncio
import base64
import json
import re
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

from app.config import get_settings
from app.providers.base import ImagePayload
from app.providers.factory import AgentRole, get_llm_provider
from app.schemas.notes import NoteDiagram
from app.services.note_diagrams import DiagramError, build_note_diagrams
from app.utils.json_utils import extract_json_object

SOURCE = Path(r"C:\Users\Asus\My Drive (darinehassan78@gmail.com)\A Level MAths-GCSE WEK")
BOOKS = {
    "P1": {
        "label": "Pure Mathematics 1",
        "pdf": SOURCE / "dokumen.pub_edexcel-international-a-level-mathematics-pure-mathematics-1-student-book-student-book-1nbsped-1292244798-9781292244792.pdf",
        # x band (px at 150 dpi) where question numbers start, for even and odd
        # PDF pages: exam icons sit left of it, the text indent right of it
        "numbers": {0: (326, 372), 1: (176, 222)},
    },
    "S1": {
        "label": "Statistics 1",
        "pdf": SOURCE / "edexcel-international-a-level-mathematics-statistics-1-student-book-1nbsped-129224514x-9781292245140_compress.pdf",
        "numbers": {0: (206, 230), 1: (112, 136)},
    },
}
# pages: (PDF page, top px or None for the page top, bottom px or None for the page bottom)
# challenge: (PDF page, top px, bottom px) of the Challenge box, if the review has one
# lift: {question number: px} to start a question higher (a diagram drawn above its number)
REVIEWS = [
    {"id": "p1-ch1", "book": "P1", "chapter": 1, "title": "Algebraic expressions",
     "pages": [(26, 1730, None), (27, None, None), (28, None, 955)], "challenge": (28, 955, 1215)},
    {"id": "p1-ch2", "book": "P1", "chapter": 2, "title": "Quadratics",
     "pages": [(44, 345, None), (45, None, 1218)], "challenge": (45, 1218, 1802)},
    {"id": "p1-ch3", "book": "P1", "chapter": 3, "title": "Equations and inequalities",
     "pages": [(65, 345, None), (66, None, 2033)], "challenge": (66, 2033, 2370)},
    {"id": "p1-ch4", "book": "P1", "chapter": 4, "title": "Graphs and transformations",
     "pages": [(89, 342, None), (90, None, None)], "challenge": (91, 270, 448),
     "lift": {4: 36}},  # Q4's graph (its y-axis label) starts above the question number
    {"id": "p1-ch5", "book": "P1", "chapter": 5, "title": "Straight-line graphs",
     "pages": [(110, 1700, None), (111, None, None), (112, None, None), (113, None, 760)], "challenge": (113, 760, 1760)},
    {"id": "p1-ch6", "book": "P1", "chapter": 6, "title": "Trigonometric ratios",
     "pages": [(140, 1905, None), (141, None, None), (142, None, None)], "challenge": (143, 265, 700)},
    {"id": "s1-ch1", "book": "S1", "chapter": 1, "title": "Mathematical modelling",
     "pages": [(15, 558, 815)], "challenge": None},
    {"id": "s1-ch2", "book": "S1", "chapter": 2, "title": "Measures of location and spread",
     "pages": [(36, 829, None), (37, None, None), (38, None, 1262)], "challenge": (38, 1262, 1508)},
    {"id": "s1-ch3", "book": "S1", "chapter": 3, "title": "Representations of data",
     "pages": [(60, 1107, None), (61, None, None), (62, None, None), (63, None, None)], "challenge": (64, 172, 604)},
    {"id": "s1-ch4", "book": "S1", "chapter": 4, "title": "Probability",
     "pages": [(93, 1177, None), (94, None, None), (95, None, None), (96, None, None), (97, None, None)],
     "challenge": (98, 172, 691)},
]

DPI = 150
DARK = 110  # grey level counted as ink when finding lines
PAD = 12


def out_dir() -> Path:
    d = Path(get_settings().private_content_dir) / "chapter_reviews"
    d.mkdir(parents=True, exist_ok=True)
    return d


# ------------------------------------------------------------------ layout


def _lines(im: Image.Image, top: int, bottom: int) -> list[tuple[int, int, list[tuple[int, int]]]]:
    """Text lines (and diagrams) between top and bottom as (top, bottom, ink
    runs left to right). Only black/grey ink counts: the coloured exam icons
    (E, P, E/P) and coloured labels are ignored."""
    a = np.asarray(im.convert("RGB")).astype(int)
    ink = (a.max(2) < DARK + 40) & (a.max(2) - a.min(2) < 60) & (a.min(2) < DARK)
    ink[:, 1::2] = False  # every other column is plenty and halves the work
    rows = ink.any(1)
    out, y = [], top
    while y < bottom:
        if rows[y]:
            y0 = y
            while y < bottom and rows[y]:
                y += 1
            xs = np.where(ink[y0:y].any(0))[0]
            runs, s, p = [], int(xs[0]), int(xs[0])
            for x in xs[1:]:
                if x - p > 6:
                    runs.append((s, p))
                    s = int(x)
                p = int(x)
            runs.append((s, p))
            out.append((y0, y, runs))
        y += 1
    return out


def _starts_on_page(lines, band: tuple[int, int], width: int) -> list[int]:
    """Tops of the lines that begin a question: the first ink right of any exam
    icon is a number (narrow) starting inside the page's number band."""
    tops, near = [], width // 200
    for i, (y0, _, runs) in enumerate(lines):
        run = next((r for r in runs if r[1] >= band[0]), None)
        if run and band[0] <= run[0] <= band[1] and run[1] - run[0] <= 48:
            # a fraction's numerator, mid-sentence, can stand just above the
            # number's line (an ordinary line above starts at the text indent)
            prev = lines[i - 1] if i else None
            if prev and y0 - prev[1] <= near and prev[2][0][0] > band[1] + width * 0.05:
                y0 = prev[0]
            tops.append(y0)
    return tops


def _ink_trim(piece: Image.Image, left_pad: int = PAD) -> Image.Image | None:
    box = ImageOps.invert(piece.convert("L")).point(lambda v: 255 if v > 60 else 0).getbbox()
    if box is None:
        return None
    return piece.crop((max(0, box[0] - left_pad), max(0, box[1] - PAD), min(piece.width, box[2] + PAD), min(piece.height, box[3] + PAD)))


def _stack(pieces: list[Image.Image]) -> Image.Image:
    width = max(p.width for p in pieces)
    sheet = Image.new("RGB", (width, sum(p.height for p in pieces) + 16 * (len(pieces) - 1)), "white")
    y = 0
    for p in pieces:
        sheet.paste(p, (0, y))
        y += p.height + 16
    return sheet


def crop_review(review: dict, images: dict[int, Image.Image]) -> list[dict]:
    book = BOOKS[review["book"]]
    target = out_dir() / review["id"]
    target.mkdir(exist_ok=True)
    # every question start as (page, y); the region of each page in the review
    starts, regions, left = [], {}, {}
    for page, top, bottom in review["pages"]:
        im = images[page]
        top = top if top is not None else int(im.height * 0.075)  # below the coloured page header
        bottom = bottom if bottom is not None else int(im.height * 0.975)
        band = book["numbers"][page % 2]
        regions[page] = (top, bottom)
        left[page] = max(0, band[0] - int(im.width * 0.05))  # room for the exam icons left of the numbers
        starts += [(page, y) for y in _starts_on_page(_lines(im, top, bottom), band, im.width)]
    for n, px in review.get("lift", {}).items():  # hand fixes: start question n higher up
        starts[n - 1] = (starts[n - 1][0], starts[n - 1][1] - px)
    questions = []
    order = [p for p, _, _ in review["pages"]]
    for i, (page, y) in enumerate(starts):
        end_page, end_y = starts[i + 1] if i + 1 < len(starts) else (order[-1], regions[order[-1]][1])
        pieces = []
        for p in order[order.index(page): order.index(end_page) + 1]:
            top = y - PAD if p == page else regions[p][0]
            bottom = end_y - PAD if p == end_page else regions[p][1]
            if bottom - top < 10:
                continue
            im = images[p]
            piece = _ink_trim(im.crop((left[p], top, im.width, bottom)))
            if piece is not None:
                pieces.append(piece)
        n = i + 1
        _stack(pieces).save(target / f"q{n}.png", optimize=True)
        questions.append({"n": n, "label": str(n), "image": f"{review['id']}/q{n}.png"})
    if review["challenge"]:
        page, top, bottom = review["challenge"]
        piece = _ink_trim(images[page].crop((0, top, images[page].width, bottom)))
        n = len(questions) + 1
        piece.save(target / f"q{n}.png", optimize=True)
        questions.append({"n": n, "label": "Challenge", "image": f"{review['id']}/q{n}.png"})
    print(f"{review['id']}: {len(starts)} questions{' + challenge' if review['challenge'] else ''}")
    return questions


def _render(book: str, pages: set[int]) -> dict[int, Image.Image]:
    images = {}
    with tempfile.TemporaryDirectory() as tmp:
        for p in sorted(pages):
            subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(p), "-l", str(p), "-png", str(BOOKS[book]["pdf"]), str(Path(tmp) / f"p{p}")], check=True)
            f = next(Path(tmp).glob(f"p{p}-*.png"))
            images[p] = Image.open(f).convert("RGB")
            images[p].load()
    return images


def crop_all() -> None:
    """Re-crops the images; answers already written are kept, so re-cropping
    never costs another AI call (as long as the numbering is unchanged)."""
    path = out_dir() / "index.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"reviews": []}
    solved = {(r["id"], q["n"]): {k: q[k] for k in ("marks", "parts") if k in q} for r in old["reviews"] for q in r["questions"]}
    index = {"reviews": []}
    for review in REVIEWS:
        pages = {p for p, _, _ in review["pages"]} | ({review["challenge"][0]} if review["challenge"] else set())
        questions = crop_review(review, _render(review["book"], pages))
        questions = [{**q, **solved.get((review["id"], q["n"]), {})} for q in questions]
        index["reviews"].append({
            "id": review["id"], "book": review["book"], "book_label": BOOKS[review["book"]]["label"],
            "chapter": review["chapter"], "title": review["title"], "questions": questions,
        })
    # sets built elsewhere (the GCSE revision guide, gcse_guide.py) are kept as they are
    ours = {r["id"] for r in REVIEWS}
    index["reviews"] += [r for r in old["reviews"] if r["id"] not in ours]
    path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")


# ------------------------------------------------------------------ solving

# The book's printed answers for each review: (PDF page, (left, top, right,
# bottom) px at 150 dpi), in reading order; given to Logic with every
# question as the answer key.
# P1 answers pages have two columns (split near x 950 on even printed pages,
# 1080 on odd ones); S1 pages are small enough to send whole.
S1_PAGE = (0, 0, 1294, 1630)
ANSWER_KEYS: dict[str, list[tuple[int, tuple[int, int, int, int]]]] = {
    "p1-ch1": [(202, (300, 2215, 1080, 2410)), (202, (1085, 230, 2030, 1790))],  # printed p191
    "p1-ch2": [(205, (120, 230, 960, 2420)), (205, (945, 230, 1880, 700))],  # p194
    "p1-ch3": [(207, (945, 1450, 1880, 2420)), (208, (300, 200, 1085, 1650))],  # p196-197
    "p1-ch4": [(217, (945, 230, 1880, 2420)), (218, (300, 200, 1085, 2420)), (218, (1080, 200, 2030, 1460))],  # p206-207
    "p1-ch5": [(221, (945, 250, 1880, 2380))],  # p210
    "p1-ch6": [(225, (945, 720, 1880, 2380)), (226, (300, 250, 1085, 2400)), (226, (1080, 250, 2030, 900))],  # p214-215
    "s1-ch1": [(198, S1_PAGE)],  # p187
    "s1-ch2": [(199, S1_PAGE), (200, S1_PAGE)],  # p188-189
    "s1-ch3": [(201, S1_PAGE), (202, S1_PAGE)],  # p190-191
    "s1-ch4": [(206, S1_PAGE), (207, S1_PAGE)],  # p195-196
}

SYSTEM = """You are Logic, an expert Edexcel International A Level Mathematics teacher.
You are given ONE end-of-chapter review question from the Pearson Edexcel IAL student book
(as an image) and the book's printed answers page(s) for that chapter review (they show
every question's answers: use only the requested question number).

Write a clear MODEL ANSWER a strong student would write in the exam: every part, step by step,
showing the method and working that would earn the marks (method before answers), with
final answers that AGREE with the book's answers (same values and form). If the question says
"do not use your calculator", show every non-calculator step. For "show that" parts, reach the
given result exactly. Marks: copy a part's marks ONLY if "(N marks)" is printed next to it in the
image; many review questions print no marks, and then "marks" MUST be null (never estimate).

Write maths in LaTeX inside $...$. Respond ONLY with one JSON object:
{"parts": [{"label": "(a)", "marks": 2, "steps": ["...", "..."], "answer": "final answer"}]}
Use "parts" in the question's own order (a single entry with label "" if it has no parts;
nested parts like b(i) get labels "(b)(i)")."""


def _answer_key_images(review_id: str) -> list[ImagePayload]:
    review = next(r for r in REVIEWS if r["id"] == review_id)
    spans = ANSWER_KEYS[review_id]
    images = _render(review["book"], {p for p, _ in spans})
    out = []
    for page, box in spans:
        piece = images[page].crop(box)
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "a.png"
            piece.save(f)
            out.append(ImagePayload(base64_data=base64.b64encode(f.read_bytes()).decode(), media_type="image/png"))
    return out


async def solve_review(review_id: str, concurrency: int = 3) -> None:
    index_path = out_dir() / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    entry = next(r for r in index["reviews"] if r["id"] == review_id)
    key = _answer_key_images(review_id)
    provider = get_llm_provider(AgentRole.VISION)
    sem = asyncio.Semaphore(concurrency)

    async def one(i: int) -> None:
        q = entry["questions"][i]
        if q.get("parts"):
            return  # already solved
        name = "the Challenge question" if q["label"] == "Challenge" else f"question {q['label']}"
        prompt = (
            f"This is {name} from Chapter review {entry['chapter']} ({entry['title']}) of the Edexcel IAL "
            f"{entry['book_label']} student book. The FIRST image is the question; the remaining image(s) are "
            f"the book's answers pages for this chapter review. They may also show other exercises' answers: use "
            f"ONLY the answers under the heading 'Chapter review {entry['chapter']}'"
            + (" and the 'Challenge' answers that directly follow them." if q["label"] == "Challenge" else ".")
        )
        question = ImagePayload(base64_data=base64.b64encode((out_dir() / q["image"]).read_bytes()).decode(), media_type="image/png")
        async with sem:
            try:
                for attempt in range(2):
                    raw = await provider.complete_vision(SYSTEM, prompt, [question, *key], max_tokens=16000)
                    try:
                        result = extract_json_object(raw)
                        break
                    except ValueError:
                        if attempt == 1:
                            raise
                parts = result.get("parts", [])
                marks = sum(p.get("marks") or 0 for p in parts) or None
                entry["questions"][i] = {**q, "marks": marks, "parts": parts}
                print(f"  solved {review_id} {q['label']}", flush=True)
            except Exception as exc:  # noqa: BLE001 - keep going, rerun to retry
                print(f"  FAILED {review_id} {q['label']}: {exc}", flush=True)
        index_path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")

    await asyncio.gather(*(one(i) for i in range(len(entry["questions"]))))


# ------------------------------------------------------------------ drawing
# A part that asks the student to sketch / draw / shade gets an accurate
# picture in its model answer. Logic only says WHAT to draw (the notes'
# diagram specs); app/services/note_diagrams.py computes every curve point,
# intersection, frequency density and quartile, and the frontend places the
# labels clear of the lines (same engine as the notes' "Picture it").

DRAW_HINT = re.compile(r"sketch|draw|diagram|graph|plot|shade|region|venn|tree|box plot|histogram|stem", re.I)

DRAW_SYSTEM = """You are Logic, an expert Edexcel International A Level Mathematics teacher. You are given
ONE textbook question (image) and its finished model answer (JSON). Some parts ask the student to
SKETCH, DRAW, PLOT, SHADE or COMPLETE a graph or diagram. Supply the picture a full-marks answer would
contain for EACH such part. The app draws it exactly from your inputs, so give exact inputs.

Respond ONLY with JSON: {"diagrams": [{"part": "(a)", "diagram": {...}}, ...]} — "part" is the model
answer's part label ("" for a question with no parts). Use [] when no part asks for a drawing.
Several separate sketches in one part ("on separate axes sketch i, ii, iii") -> one diagram per sketch,
all with the same "part", each with a "title" naming it (e.g. "(b)(i)  y = f(x + 2)").

Diagram kinds (every diagram also takes a short "title"; may add a one-line "caption"):
* "function_graph": "functions": up to 4 of {"expression", "label", "dashed"} in SymPy syntax, x only
  (x**2 - 3*x, 6/x, (x-2)**3, 2**x; ** for powers, * for multiplication). Set ALL of "x_min", "x_max",
  "y_min", "y_max" to frame every key feature with some margin. Roots, the y-intercept, turning
  points and asymptotes of each curve are found, marked and labelled AUTOMATICALLY with exact values
  ("features": a subset of ["roots","y_intercept","turning_points","asymptotes"] keeps only those;
  [] marks none). "show_intersections": true marks where curves meet. "marked_points":
  [{"x","y","label"}] for any other point the question asks for. "shade": [{"curve","side":
  "above"|"below"|"to_axis"|"between","other_curve","x_from","x_to","label"}] for regions; a boundary
  NOT included is "dashed": true. A straight boundary like x = 3 or y = 1 can be an
  "overlay_lines" entry {"x1","y1","x2","y2","label","dashed"}; a horizontal line y = k is simply the
  function "k".
  IF f(x) IS ONLY GIVEN AS A SKETCH (no formula): build an expression whose graph really has the
  given key points/asymptotes and shape (check it yourself: substitute each point), then draw the
  TRANSFORMED curve with "features": [] and put every required point in "marked_points" with its
  coordinates as label, e.g. "A(3, 8)"; each marked point must lie on the drawn curve. Draw a known
  asymptote as a dashed function (e.g. "2", label "y = 2").
* "number_line": "line_points": [{"value","label","open"}] (exact SymPy values), "intervals":
  [{"start","end","include_start","include_end","label"}] (null = infinite) — solution sets.
* "histogram": "classes": [{"lower","upper","frequency"}] using class BOUNDARIES, no gaps; "x_label".
* "box_plot": "series": [{"label","data":[ALL raw values],"outlier_k": 1.5 if outliers are defined}].
* "stem_and_leaf": "data": [raw values], "stem_unit": 10, "key": "3|5 means 35". For a back-to-back
  diagram use two diagrams.
* "venn": "sets": [2 or 3 names], "regions": {"A": "8", "AB": "4", "B": "6", "none": "12"} (letters
  = the sets in order; "AB" = in A and B only; "ABC"), "shade_regions": [keys].
* "tree": "tree": [{"label","prob","children":[...]}]; sibling probabilities add to 1 (write them
  as in the answer, e.g. "3/7", "0.4"); path products are computed and shown.
* "scatter": "xy": [[x, y], ...], "regression": true, or "connect": true; "x_label", "y_label".
* "geometry": named "points" [{"name","x","y","label"}], "segments" [{"start","end","label",
  "style"}], "polygons" [{"points":[names],"colour"}], "axes": true for a numbered grid.
ALL labels inside a diagram are plain text with Unicode maths, never LaTeX: "y = x² − 4", "(2, −1)",
"x ≤ 3", "√3". Keep labels short. The picture must agree with the model answer's values."""


def _parse_reply(raw: str) -> dict:
    """The JSON reply; deeply nested specs (trees) sometimes come back one
    closing bracket short, so close whatever is still open and retry."""
    try:
        return extract_json_object(raw)
    except ValueError:
        start = raw.find("{")
        if start == -1:
            raise
        text, stack, in_str, escaped = raw[start:].strip().rstrip("`").strip(), [], False, False
        for ch in text:
            if in_str:
                escaped = ch == "\\" and not escaped
                if ch == '"' and not escaped:
                    in_str = False
            elif ch == '"':
                in_str = True
            elif ch in "{[":
                stack.append("}" if ch == "{" else "]")
            elif ch in "}]" and stack:
                stack.pop()
        return json.loads(text + "".join(reversed(stack)))


def _normalise(spec: dict) -> dict:
    """A shade that names a second boundary curve means the region BETWEEN
    the two ("below y = 6 − x, down to y = 3"); "above"/"below" alone would
    run to the edge of the graph and ignore that boundary."""
    for s in spec.get("shade") or []:
        if s.get("other_curve") is not None and s.get("side") in ("above", "below"):
            s["side"] = "between"
    return spec


def _tidy(diagram) -> None:
    """Remove doubled-up labels: a curve through the origin would label
    (0, 0) as both a root and the y-intercept (keep the root), and a dashed
    line y = k drawn for an asymptote the app already draws and labels (or
    y = 0, which is the x-axis) is dropped, so labels don't crowd the curve."""
    for d in [diagram, *diagram.panels]:
        curves = (d.graph or {}).get("curves", [])
        for curve in curves:
            yi = curve.get("y_intercept")
            if yi and abs(yi["y"]) < 1e-9 and any(abs(r["x"]) < 1e-9 for r in curve.get("roots", [])):
                curve["y_intercept"] = None
        if d.shade:  # shading refers to curves by position: leave those alone
            continue
        auto = {round(a["value"], 9) for c in curves for a in c.get("asymptotes", []) if a["kind"] == "horizontal"}
        drop = []
        for i, f in enumerate(d.functions):
            try:
                value = float(f.expression)
            except ValueError:
                continue
            if len(d.functions) > 1 and (value == 0 or round(value, 9) in auto):
                drop.append(i)
        if drop:
            d.functions = [f for i, f in enumerate(d.functions) if i not in drop]
            d.graph["curves"] = [c for i, c in enumerate(curves) if i not in drop]


def _check_points_on_curves(diagram) -> None:
    """Every marked point of a function graph must sit on one of its curves."""
    _tidy(diagram)
    if diagram.kind != "function_graph" or not diagram.marked_points:
        return
    import sympy

    from app.tools.sympy_tools import _safe_parse

    x = sympy.Symbol("x")
    fns = [sympy.lambdify(x, _safe_parse(f.expression), "math") for f in diagram.functions]
    tol = 0.03 * (diagram.graph["y_max"] - diagram.graph["y_min"])
    for p in diagram.marked_points:
        def gap(fn):
            try:
                return abs(fn(p.x) - p.y)
            except Exception:  # noqa: BLE001 - undefined there
                return float("inf")
        if min(gap(fn) for fn in fns) > tol:
            raise DiagramError(f"marked point {p.label or (p.x, p.y)} is not on any drawn curve")


async def draw_review(review_id: str, concurrency: int = 3) -> None:
    index_path = out_dir() / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    entry = next(r for r in index["reviews"] if r["id"] == review_id)
    provider = get_llm_provider(AgentRole.VISION)
    sem = asyncio.Semaphore(concurrency)

    async def one(q: dict) -> None:
        answer = json.dumps(q["parts"], ensure_ascii=False)
        if q.get("drawn") or not q["parts"] or not DRAW_HINT.search(answer):
            return
        question = ImagePayload(base64_data=base64.b64encode((out_dir() / q["image"]).read_bytes()).decode(), media_type="image/png")
        prompt = f"MODEL ANSWER (JSON):\n{answer}"
        async with sem:
            try:
                for attempt in range(3):
                    raw = await provider.complete_vision(DRAW_SYSTEM, prompt, [question], max_tokens=16000)
                    try:
                        items = _parse_reply(raw).get("diagrams", [])
                        built = []
                        for item in items:
                            part = next((p for p in q["parts"] if p["label"] == item.get("part")), None)
                            if part is None:
                                raise DiagramError(f"part {item.get('part')!r} is not a part label of the model answer")
                            diagram = build_note_diagrams([_normalise(item["diagram"])])[0]
                            _check_points_on_curves(diagram)
                            built.append((part, diagram))
                        break
                    except (ValueError, DiagramError) as exc:
                        if attempt == 2:
                            raise
                        prompt = f"MODEL ANSWER (JSON):\n{answer}\n\nYour previous diagrams were rejected: {exc}\nFix this and resend ALL diagrams."
                for part in q["parts"]:
                    part.pop("diagrams", None)
                for part, diagram in built:
                    part.setdefault("diagrams", []).append(diagram.model_dump())
                q["drawn"] = True
                print(f"  drew {review_id} {q['label']}: {len(built)} diagram(s)", flush=True)
            except Exception as exc:  # noqa: BLE001 - keep going, rerun to retry
                print(f"  FAILED drawing {review_id} {q['label']}: {exc}", flush=True)
        index_path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")

    await asyncio.gather(*(one(q) for q in entry["questions"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--crop", action="store_true")
    parser.add_argument("--solve", metavar="REVIEW_ID")
    parser.add_argument("--draw", metavar="REVIEW_ID")
    parser.add_argument("--tidy", action="store_true", help="re-apply _tidy to every stored diagram (no AI)")
    args = parser.parse_args()
    if args.tidy:
        path = out_dir() / "index.json"
        index = json.loads(path.read_text(encoding="utf-8"))
        for r in index["reviews"]:
            for q in r["questions"]:
                for part in q.get("parts", []):
                    if part.get("diagrams"):
                        tidied = [NoteDiagram.model_validate(d) for d in part["diagrams"]]
                        for d in tidied:
                            _tidy(d)
                        part["diagrams"] = [d.model_dump() for d in tidied]
        path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")
    if args.crop:
        crop_all()
    if args.solve:
        asyncio.run(solve_review(args.solve))
    if args.draw:
        asyncio.run(draw_review(args.draw))
