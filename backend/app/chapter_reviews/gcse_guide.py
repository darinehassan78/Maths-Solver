"""PRIVATE GCSE "Revision Questions" sets from the CGP (Richard Parsons) GCSE
Maths Edexcel Revision Guide, Higher Level — added to the same private
chapter-review index as the Edexcel IAL reviews (never committed/deployed).

    python -m app.chapter_reviews.gcse_guide --crop           # questions -> images (no AI)
    python -m app.chapter_reviews.gcse_guide --solve gcse-s1  # model answers, one AI call per topic
    python -m app.chapter_reviews.build --draw gcse-s1        # sketches, as for the IAL reviews

This book has a text layer, so questions are found from the words: each
starts with "N)" at the left margin, and each topic heading ("Fractions
(p7-8)") is kept with its questions. The questions are short, so the sets
print several to a page, each with answer lines sized to its model answer.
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
from PIL import Image, ImageDraw
from scipy import ndimage

from app.chapter_reviews.build import out_dir
from app.past_papers.build import _words
from app.providers.base import ImagePayload
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object

PDF = Path(r"C:\Users\Asus\OneDrive\Desktop\Darine 2025-2026\GCSE\Textbooks\Richard Parsons - GCSE Maths Edexcel Revision Guide Higher Level.pdf")
BOOK, BOOK_LABEL = "GCSE", "GCSE Maths Revision Guide (Higher)"
# id, section number, title, question pages, answers pages (PDF page numbers; printed page + 4)
SECTIONS = [
    ("gcse-s1", 1, "Numbers", [26], [123]),
    ("gcse-s2", 2, "Algebra", [51], [124]),
    ("gcse-s3", 3, "Graphs", [64], [125, 126]),
    ("gcse-s4", 4, "Geometry and Measures", [92, 93], [126, 127]),
    ("gcse-s5", 5, "Pythagoras and Trigonometry", [103], [127, 128]),
    ("gcse-s6", 6, "Statistics and Probability", [122], [128, 129]),
]
DPI = 150
SCALE = DPI / 72
TOP, BOTTOM = 125, 800  # pt: below the page title / intro, above the footer
CONT_TOP = 30  # pt: below the page number on a continuation page
NUMBER = re.compile(r"(\d{1,2})\)")


def _lines(words: list[dict]) -> list[list[dict]]:
    rows: dict[int, list[dict]] = {}
    for w in words:
        if w["t"].strip():
            rows.setdefault(round(w["y0"]), []).append(w)
    return [sorted(rows[y], key=lambda w: w["x0"]) for y in sorted(rows)]


def _layout(pages: list[list[dict]], page_nums: list[int]):
    """Question starts (n, page, y) and topic headings (page, y, text), in reading order."""
    starts, headings, want = [], [], 1
    for p in page_nums:
        top = TOP if p == page_nums[0] else CONT_TOP  # a continuation page has no title banner
        for line in _lines(pages[p - 1]):
            first, y = line[0], line[0]["y0"]
            if not top <= y <= BOTTOM or first["x0"] > 60:
                continue
            m = NUMBER.fullmatch(first["t"])
            if m and int(m.group(1)) == want:
                starts.append((want, p, y))
                want += 1
            elif not m and re.search(r"\(p\d", " ".join(w["t"] for w in line)):
                headings.append((p, y, " ".join(w["t"] for w in line).strip()))
    return starts, headings


ABOVE = 7  # pt: a fraction's numerator sits this far above its line's top
# Every diagram, graph and table, as (x0, y0, x1, y1) pt boxes read off the
# pages: {section: {question: [boxes]}}. A box belongs wholly to its question
# (it is included in that question's picture and blanked out of every other
# one), which matters because the guide hangs diagrams beside the next lines.
DIAGRAMS: dict[str, dict[int, list[tuple[float, float, float, float]]]] = {
    "gcse-s3": {2: [(405, 132, 580, 228)], 8: [(400, 250, 565, 338)], 11: [(380, 368, 580, 465)]},
    "gcse-s4": {
        2: [(55, 200, 545, 273)], 6: [(55, 365, 545, 428)], 7: [(250, 440, 380, 540)],
        11: [(345, 665, 440, 747)], 12: [(185, 725, 335, 805), (335, 747, 430, 805)],  # page 92
        14: [(285, 60, 355, 168)], 16: [(356, 140, 560, 222)], 20: [(400, 222, 560, 292)],
        22: [(300, 290, 480, 372)], 26: [(300, 412, 560, 548)],  # page 93
    },
    "gcse-s5": {
        2: [(400, 163, 525, 232)], 5: [(405, 262, 500, 330)], 6: [(320, 295, 405, 352)],
        15: [(410, 573, 545, 628)], 16: [(412, 628, 530, 700)], 18: [(350, 705, 495, 800)],
    },
    "gcse-s6": {
        3: [(430, 178, 508, 209)], 7: [(335, 298, 516, 353)], 8: [(434, 364, 558, 435)],
        11: [(370, 480, 565, 562)],
    },
}


def _strokes(page_index: int, box) -> list[tuple[int, int, int, int]]:
    """Boxes (px) of the PDF's own drawings and pictures whose middle lies in
    a hand-measured diagram box: put back after a neighbour's box was blanked,
    so two overlapping diagram boxes never cut each other's lines."""
    import fitz

    page = fitz.open(PDF)[page_index]
    parts = [d["rect"] for d in page.get_drawings()] + [fitz.Rect(i["bbox"]) for i in page.get_image_info()]
    out = []
    for r in parts:
        if r.width > 400 or r.height > 300 or (9 <= r.width <= 16 and 9 <= r.height <= 16 and r.x0 > 530):
            continue
        inside = box[0] - 15 <= r.x0 and r.x1 <= box[2] + 15 and box[1] - 15 <= r.y0 and r.y1 <= box[3] + 15
        if inside and box[0] <= (r.x0 + r.x1) / 2 <= box[2] and box[1] <= (r.y0 + r.y1) / 2 <= box[3]:
            out.append(_px((r.x0 - 1.5, r.y0 - 1.5, r.x1 + 1.5, r.y1 + 1.5)))
    return out


def _grow(page_index: int, box) -> tuple[float, float, float, float]:
    """A hand-measured diagram box, grown to cover every vector drawing and
    picture of the PDF that overlaps it (so no edge of the diagram is missed)."""
    import fitz

    page = fitz.open(PDF)[page_index]
    parts = [d["rect"] for d in page.get_drawings() if not (9 <= d["rect"].width <= 16 and 9 <= d["rect"].height <= 16)]
    parts += [fitz.Rect(i["bbox"]) for i in page.get_image_info()]
    bx0, by0, bx1, by1 = x0, y0, x1, y1 = box
    for r in parts:  # one pass against the measured box only, so neighbouring diagrams aren't chained in
        if r.width > 400 or r.height > 300 or (r.height < 3 and r.width > 150):
            continue  # page-wide banners/backgrounds, heading underlines
        # only drawings (nearly) inside the measured box: a large clip area
        # reaching far out of it would swallow a neighbouring diagram
        if bx0 - 15 <= r.x0 and r.x1 <= bx1 + 15 and by0 - 15 <= r.y0 and r.y1 <= by1 + 15:
            x0, y0, x1, y1 = min(x0, r.x0), min(y0, r.y0), max(x1, r.x1), max(y1, r.y1)
    return x0 - 1, y0 - 1, x1 + 1, y1 + 1


def _is_symbol(t: str) -> bool:
    """Private-use glyphs: the ticks printed in the tick-off boxes."""
    return all(0xE000 <= ord(c) <= 0xF8FF for c in t.strip())


def _clean(w: dict) -> dict:
    """A word ending in tab characters ("like?\\t\\t\\t") gets a box stretching
    across the page; shrink it to its visible characters."""
    text = w["t"].rstrip("\t ")
    if text == w["t"] or not text:
        return w
    return {**w, "t": text, "x1": min(w["x1"], w["x0"] + 6.5 * len(text))}  # about 6 pt per character


def _px(box) -> tuple[int, int, int, int]:
    return int(box[0] * SCALE), int(box[1] * SCALE), int(box[2] * SCALE) + 1, int(box[3] * SCALE) + 1


def _blank_boxes(page_index: int, im: Image.Image, headings_y: list[float], keep: list) -> list[tuple[int, int, int, int]]:
    """Boxes (px) to blank out: the tick-off squares and each topic heading's
    underline and tick box. PyMuPDF reads most of them from the PDF; squares it
    can't see are found in the pixels (small dark squares at the right edge)."""
    import fitz  # PyMuPDF: only this local build script needs it

    out = []
    for d in fitz.open(PDF)[page_index].get_drawings():
        r = d["rect"]
        px = (int(r.x0 * SCALE) - 3, int(r.y0 * SCALE) - 3, int(r.x1 * SCALE) + 4, int(r.y1 * SCALE) + 4)
        is_box = 9 <= r.width <= 16 and 9 <= r.height <= 16 and any(it[0] in ("re", "qu") for it in d["items"])
        if is_box or (9 <= r.width <= 16 and 9 <= r.height <= 16 and r.x0 > 530):
            out.append(px)  # a tick-off box (a √ sign is a path, not a rectangle)
            continue
        if any(k[0] <= px[0] + 3 and px[2] - 4 <= k[2] and k[1] <= px[1] + 3 and px[3] - 4 <= k[3] for k in keep):
            continue  # part of a diagram
        if any(hy - 9 <= r.y0 and r.y1 <= hy + 20 for hy in headings_y):
            out.append(px)  # a heading's underline / tick box (a small square elsewhere may be a √ sign)
    ink = np.asarray(im.convert("L")) < 200
    labels, _ = ndimage.label(ink)
    for sl in ndimage.find_objects(labels):
        x0, y0, x1, y1 = sl[1].start, sl[0].start, sl[1].stop, sl[0].stop
        w, h = x1 - x0, y1 - y0
        if not (18 <= w <= 40 and 18 <= h <= 40 and 0.8 <= w / h <= 1.25 and x0 > 525 * SCALE):
            continue
        if any(r[0] <= x0 and x1 <= r[2] and r[1] <= y0 and y1 <= r[3] for r in keep):
            continue  # a grid square or cube face inside a diagram
        inner = ink[y0 + h // 4: y1 - h // 4, x0 + w // 4: x1 - w // 4]
        if inner.mean() < 0.1:  # hollow, like a tick box (not a letter)
            out.append((x0 - 3, y0 - 3, x1 + 3, y1 + 3))
    return out


def crop_section(section, pages, images) -> list[dict]:
    """Each question is its own band of lines (from its number down to the
    next question or heading) plus its diagrams' boxes; anything in that
    rectangle belonging to another question, a heading or a tick-off box is
    blanked out, and the result is trimmed to its ink."""
    sid, _, _, page_nums, _ = section
    starts, headings = _layout(pages, page_nums)
    diagrams = DIAGRAMS.get(sid, {})
    target = out_dir() / sid
    target.mkdir(parents=True, exist_ok=True)
    questions = []
    for p in page_nums:
        # private-use glyphs are maths symbols (√) in the text, but the printed ticks in the right margin
        im, words = images[p], [_clean(w) for w in pages[p - 1] if w["t"].strip() and not (_is_symbol(w["t"]) and w["x0"] > 530)]
        bounds = sorted([(y, ("q", n)) for n, pp, y in starts if pp == p] + [(y, ("h", i)) for i, (pp, y, _) in enumerate(headings) if pp == p])
        if not bounds:
            continue
        here = {n for n, pp, _ in starts if pp == p}
        regions = [(n, _px(_grow(p - 1, b))) for n, boxes in diagrams.items() if n in here for b in boxes]
        strokes = {n: [s for b in boxes for s in _strokes(p - 1, b)] for n, boxes in diagrams.items() if n in here}

        # words that continue a line of text (each within a normal word gap of
        # the one before, from the left margin) belong to that line's question,
        # even where they reach into a diagram's box beside it
        in_text = set()
        rows: dict[int, list[dict]] = {}
        for w in words:
            rows.setdefault(round(w["y0"] / 3), []).append(w)
        for row in rows.values():
            row.sort(key=lambda w: w["x0"])
            prev = None
            for w in row:
                if prev is None and w["x0"] > 80:
                    break
                if prev is not None and w["x0"] - prev["x1"] > 18:
                    break
                in_text.add(id(w))
                prev = w

        def owner(w):
            cx, cy = (w["x0"] + w["x1"]) / 2 * SCALE, (w["y0"] + w["y1"]) / 2 * SCALE
            if id(w) not in in_text:
                for n, (x0, y0, x1, y1) in regions:  # a label inside a diagram belongs with it
                    if x0 <= cx <= x1 and y0 <= cy <= y1:
                        return ("q", n)
            found = None
            for y, who in bounds:
                if y - ABOVE <= w["y0"]:
                    found = who
            return found if w["y0"] <= BOTTOM else None

        owned: dict = {}
        for w in words:
            owned.setdefault(owner(w), []).append(_px((w["x0"] - 1, w["y0"] - 1, w["x1"] + 1, w["y1"] + 1)))
        blank = _blank_boxes(p - 1, im, [y for pp, y, _ in headings if pp == p], [b for _, b in regions])
        covered = np.zeros((im.height, im.width), dtype=bool)
        for i, (y, who) in enumerate(bounds):
            if who[0] != "q":
                continue
            n = who[1]
            next_y = bounds[i + 1][0] if i + 1 < len(bounds) else BOTTOM + 2
            mine = owned.get(who, []) + [b for m, b in regions if m == n]
            left = min(b[0] for b in mine) - 8
            right = max(b[2] for b in mine) + 8
            top = min([int((y - ABOVE) * SCALE)] + [b[1] for b in mine]) - 2
            bottom = max([int((next_y - ABOVE) * SCALE)] + [b[3] for b in mine]) + 2
            sheet = im.copy()
            draw = ImageDraw.Draw(sheet)
            for other, boxes in owned.items():
                if other != who:
                    for b in boxes:
                        draw.rectangle(b, fill="white")
            for m, b in regions:
                if m != n:
                    draw.rectangle(b, fill="white")
            for b in owned.get(who, []) + strokes.get(n, []):  # put back our own words and lines a neighbour's box covered
                sheet.paste(im.crop(b), (b[0], b[1]))
            for b in blank:
                draw.rectangle(b, fill="white")
            box = (max(0, left), max(0, top), min(im.width, right), min(im.height, bottom))
            piece = sheet.crop(box)
            kept = np.asarray(piece.convert("L")) < 215
            covered[box[1]:box[3], box[0]:box[2]] |= kept
            ink = Image.eval(piece.convert("L"), lambda v: 255 if v < 215 else 0).getbbox()
            if ink:
                piece = piece.crop((max(0, ink[0] - 6), max(0, ink[1] - 6), min(piece.width, ink[2] + 6), min(piece.height, ink[3] + 6)))
            piece.save(target / f"q{n}.png", optimize=True)
            topic = next((t for hp, hy, t in reversed(headings) if (hp, hy) < (p, y)), "")
            topic = re.sub(r"[-]", "", topic)  # the heading's tick-box glyph
            topic = re.sub(r"(\(p[\d-]+\)).*$", r"\1", topic)  # a diagram label beside the heading ("... (p97-98) T")
            questions.append({"n": n, "label": str(n), "image": f"{sid}/q{n}.png", "topic": re.sub(r"\s+", " ", topic).strip()})
        _report_missing(sid, p, im, covered, blank, owned, bounds)
    questions.sort(key=lambda q: q["n"])
    print(f"{sid}: {len(questions)} questions in {len(headings)} topics")
    return questions


def _report_missing(sid, p, im, covered, blank, owned, bounds) -> None:
    """Check that nothing printed in the questions area was lost: every piece
    of ink there must be in some question's picture, or be a heading, a
    tick-off box or the page furniture. Anything else is printed, and marked
    in red on missing_<section>_<page>.png in the section's folder."""
    ink = np.asarray(im.convert("L")) < 180
    allowed = covered.copy()
    for b in blank:
        allowed[max(0, b[1]):b[3], max(0, b[0]):b[2]] = True
    for who, boxes in owned.items():
        if who is None or who[0] == "h":  # headings and page furniture
            for b in boxes:
                allowed[max(0, b[1] - 3):b[3] + 3, max(0, b[0] - 3):b[2] + 3] = True
    first_y = int((bounds[0][0] - ABOVE) * SCALE)
    area = np.zeros_like(ink)
    area[first_y:int(BOTTOM * SCALE), :] = True
    missing = ink & ~ndimage.binary_dilation(allowed, iterations=2) & area
    labels, _ = ndimage.label(ndimage.binary_dilation(missing, iterations=3))
    found = [s for s in ndimage.find_objects(labels) if missing[s].sum() >= 6]
    out = out_dir() / sid / f"missing_{p}.png"
    if not found:
        out.unlink(missing_ok=True)
        return
    marked = im.copy()
    draw = ImageDraw.Draw(marked)
    for s in found:
        box = (s[1].start, s[0].start, s[1].stop, s[0].stop)
        draw.rectangle(box, outline="red", width=3)
        print(f"  MISSING ink on page {p} at pt {tuple(round(v / SCALE) for v in box)}")
    marked.save(out)


def _render(page_nums) -> dict[int, Image.Image]:
    images = {}
    with tempfile.TemporaryDirectory() as tmp:
        for p in page_nums:
            subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(p), "-l", str(p), "-png", str(PDF), str(Path(tmp) / f"p{p}")], check=True)
            images[p] = Image.open(next(Path(tmp).glob(f"p{p}-*.png"))).convert("RGB")
            images[p].load()
    return images


def crop_all() -> None:
    path = out_dir() / "index.json"
    index = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"reviews": []}
    old = {r["id"]: r for r in index["reviews"]}
    pages = _words(PDF)
    for section in SECTIONS:
        sid, num, title, page_nums, _ = section
        questions = crop_section(section, pages, _render(page_nums))
        solved = {q["n"]: q for q in old.get(sid, {}).get("questions", [])}
        questions = [{**q, **{k: solved[q["n"]][k] for k in ("marks", "parts", "space", "drawn") if k in solved.get(q["n"], {})}} for q in questions]
        entry = {"id": sid, "book": BOOK, "book_label": BOOK_LABEL, "chapter": num, "title": title,
                 "kind": "revision", "questions": questions}
        if sid in old:
            index["reviews"][index["reviews"].index(old[sid])] = entry
        else:
            index["reviews"].append(entry)
    path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")


# ------------------------------------------------------------------ solving

SYSTEM = """You are Logic, an expert GCSE Mathematics (Edexcel 9-1, Higher tier) teacher.
You are given a block of short revision questions from ONE topic of a GCSE revision guide
(one image per question, in order) and the guide's printed answers pages (as images; they list
answers by book page and then "Revision Questions — Section N": use only that Revision
Questions block, matching the question numbers).

For EACH question write a clear MODEL ANSWER a strong student would write: every part, step by
step, method before answers, with final answers that AGREE with the book's answers. Questions
that ask for a rule, definition or method ("What are the three rules for...", "How do you...")
get a short, precise answer in steps (one rule/step per step) and a one-line summary as the
final answer. Some questions ask for a sketch or a diagram: describe it in the steps (the app
draws it separately).

Also estimate "space": how many ruled answer lines (each 8.5 mm) a student needs to write a
full answer to the whole question by hand — e.g. 2-3 for a one-line fact, 4-6 for a short
calculation, 8-12 for multi-step working, 14-18 if it needs a sketch.

Write maths in LaTeX inside $...$. Respond ONLY with JSON:
{"questions": [{"label": "5", "space": 4,
  "parts": [{"label": "(a)", "marks": null, "steps": ["...", "..."], "answer": "final answer"}]}]}
Use "parts" in each question's own order (one entry with label "" if it has no parts; nested
parts get labels like "(b)(i)"). This guide prints no marks: "marks" is always null."""


def _png(im: Image.Image) -> ImagePayload:
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "a.png"
        im.save(f)
        return ImagePayload(base64_data=base64.b64encode(f.read_bytes()).decode(), media_type="image/png")


async def solve_section(sid: str, concurrency: int = 3) -> None:
    section = next(s for s in SECTIONS if s[0] == sid)
    path = out_dir() / "index.json"
    index = json.loads(path.read_text(encoding="utf-8"))
    entry = next(r for r in index["reviews"] if r["id"] == sid)
    answers = [_png(im) for im in _render(section[4]).values()]
    provider = get_llm_provider(AgentRole.VISION)
    sem = asyncio.Semaphore(concurrency)
    blocks: dict[str, list[dict]] = {}
    for q in entry["questions"]:
        blocks.setdefault(q["topic"], []).append(q)

    async def one(topic: str, qs: list[dict]) -> None:
        todo = [q for q in qs if not q.get("parts")]
        if not todo:
            return
        images = [ImagePayload(base64_data=base64.b64encode((out_dir() / q["image"]).read_bytes()).decode(), media_type="image/png") for q in todo]
        prompt = (
            f"Section {section[1]} ({section[2]}) revision questions, topic '{topic}': questions "
            f"{', '.join(q['label'] for q in todo)} (the first {len(todo)} images, in that order). The remaining "
            f"images are the answers pages: use the block 'Revision Questions — Section {section[1]}'."
        )
        async with sem:
            try:
                for attempt in range(2):
                    raw = await provider.complete_vision(SYSTEM, prompt, [*images, *answers], max_tokens=16000)  # the vision call isn't streamed: keep under the SDK's non-streaming limit
                    try:
                        result = {str(r["label"]): r for r in extract_json_object(raw)["questions"]}
                        break
                    except (ValueError, KeyError):
                        if attempt == 1:
                            raise
                for q in todo:
                    r = result.get(q["label"])
                    if r and r.get("parts"):
                        q["parts"] = r["parts"]
                        q["space"] = max(2, min(20, int(r.get("space") or 6)))
                        q["marks"] = None
                print(f"  solved {sid} '{topic}': {sum(1 for q in todo if q.get('parts'))}/{len(todo)}", flush=True)
            except Exception as exc:  # noqa: BLE001 - keep going, rerun to retry
                print(f"  FAILED {sid} '{topic}': {exc}", flush=True)
        path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")

    await asyncio.gather(*(one(t, qs) for t, qs in blocks.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--crop", action="store_true")
    parser.add_argument("--solve", metavar="SECTION_ID")
    args = parser.parse_args()
    if args.crop:
        crop_all()
    if args.solve:
        asyncio.run(solve_section(args.solve))
