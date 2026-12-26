"""Newton "studies" a teaching pack (the user's own All Things Algebra course
bundles for the American curriculum) and writes OWN-WORDS knowledge-store
notes from it, one batch per unit.

    python -m app.knowledge.study_pack --course alg1 --list        # units + selected pages, no AI
    python -m app.knowledge.study_pack --course alg1 --study       # write notes (skips done units)
    python -m app.knowledge.study_pack --course alg1 --study --units 4a,5
    python -m app.knowledge.study_pack --course alg1 --check       # copied-text check on saved notes

Read-only on the user's files: each unit PDF is copied out of the zip into a
work folder under the system temp dir (never inside the project, never
deleted by this script). Only the unit outline and the guided-NOTES pages are
read; homework, quizzes, tests, study guides and activities are skipped. The
packs' licence forbids putting their content online, so the prompt demands
original wording and our own example numbers, and --check flags any 8-word
run copied from the pack.

Notes are saved to app/knowledge/seeds/<seed_file> and loaded into the
database by `python -m app.knowledge.seed_textbooks` (dry run unless --apply).
Runs on the local Claude subscription (claude CLI).
"""
import argparse
import asyncio
import json
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

from app.core.curriculum_data import TOPICS
from app.providers.claude_cli_provider import ClaudeCliProvider
from app.utils.json_utils import extract_json_object

PACK_DIR = Path(r"C:\Users\Asus\OneDrive\Desktop\DARINE\American Curriculum")
SEEDS_DIR = Path(__file__).parent / "seeds"
WORK_DIR = Path(tempfile.gettempdir()) / "newton_study"

COURSES = {
    "alg1": {
        "zip": "Algebra1CurriculumwithActivitiesAllThingsAlgebra-1.zip",
        "unit_pdf": re.compile(r"^(\d+[ab]?) - ([^/]+)/Unit [^/]+\.pdf$"),
        "level": "Algebra 1",
        "book": "All Things Algebra - Algebra 1 Curriculum",
        "source_url": "pack:all-things-algebra/algebra-1",
        "seed_file": "american_algebra1.json",
    },
}
CURRICULUM = "American curriculum"

# A page that starts a new hand-out (it has its own "Name:" line or a title)
# decides the type of itself and of the untitled pages that follow it.
_SKIP_START = re.compile(
    r"homework|quiz\s*\d|unit \d+\w? test|study guide|entrance ticket|exit ticket|partner a|tic-tac-toe|"
    r"scavenger|maze|coloring|color by|riddle|why was|why did|what do you call|task cards|stations|"
    r"i can |directions: with your partner|thank you so much|terms of use|clipart",
    re.I,
)


def _unit_pdfs(course: dict) -> list[tuple[str, str, Path]]:
    """Copies each unit PDF out of the zip (once) and returns (code, title, path)."""
    out_dir = WORK_DIR / course["level"].replace(" ", "_")
    out_dir.mkdir(parents=True, exist_ok=True)
    units = []
    with zipfile.ZipFile(PACK_DIR / course["zip"]) as z:
        for name in z.namelist():
            m = course["unit_pdf"].match(name)
            if not m:
                continue
            code, title = m.group(1), re.sub(r"\s+", " ", m.group(2)).strip()
            pdf = out_dir / f"unit_{code}.pdf"
            if not pdf.exists():
                pdf.write_bytes(z.read(name))
            units.append((code, title, pdf))
    return sorted(units, key=lambda u: (int(re.match(r"\d+", u[0]).group()), u[0]))


def _pages(pdf: Path) -> list[str]:
    txt = pdf.with_suffix(".txt")
    if not txt.exists():
        subprocess.run(["pdftotext", "-layout", str(pdf), str(txt)], check=True, capture_output=True)
    return txt.read_text(encoding="utf-8", errors="replace").split("\f")


def _notes_pages(pages: list[str]) -> list[int]:
    """Indexes of the unit outline + guided-notes pages (and their continuation pages)."""
    keep, kind = [], "skip"
    for i, page in enumerate(pages):
        lines = [l.strip() for l in page.splitlines() if l.strip()]
        if not lines:
            if i > 5:  # the answer keys at the back are images: no text
                break
            continue
        head = " ".join(lines[:4])
        if "Sample Unit Outline" in head:
            keep.append(i)
            kind = "skip"
            continue
        starts = head.lower().startswith("name") or "Name:" in " ".join(lines[:2]) or bool(_SKIP_START.search(head))
        if not starts and re.match(r"^[A-Z0-9 ,&:\-–'()/]{12,}$", lines[0]):
            starts = True  # an all-capitals title, e.g. "LINEAR EQUATIONS WORD PROBLEMS"
        if starts:
            kind = "skip" if _SKIP_START.search(head) else "notes"
        if kind == "notes":
            keep.append(i)
    return keep


def _clean(text: str) -> str:
    text = re.sub(r"_{3,}", " ___ ", text)
    text = re.sub(r"[ \t]{2,}", "  ", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


SYSTEM = f"""You are Newton, an expert mathematics teacher building a private knowledge store for
an American-curriculum maths app. You are given the lesson outline and the guided-notes hand-outs of one
unit of a commercial teaching pack (many fill-in blanks are empty). Use them ONLY to learn which lessons,
methods, vocabulary and conventions this course teaches; supply the mathematics yourself.

Write knowledge notes, roughly one per lesson/method (usually 6-12 for the unit, fewer for a short unit).

STRICT originality rules (the pack is copyrighted and must never be reproduced):
- Write everything in your OWN words. Never copy a sentence, definition wording, example, word problem,
  table or layout from the hand-outs. Use your OWN example numbers and contexts, different from theirs.
- Do not mention the pack, its author, page numbers or "the hand-out".

Content of each note:
- "rule_or_method": the rules/formulae/definitions and the step-by-step method, using standard US
  Algebra 1 vocabulary (e.g. slope-intercept form, point-slope form, standard form, x-/y-intercept,
  domain and range, function notation).
- "worked_explanation": one short worked example with your own numbers, then the common mistakes
  students make, then any exam/test habit (e.g. "show all work", checking a solution).
- All maths in $...$ (LaTeX), every backslash written as a JSON escape. Bold a few key words with **...**
  but never put ** inside $...$.
- "topic": exactly one of: {", ".join(t for t in TOPICS if t != "Other / Auto-detect")}.
- "subtopic": a short specific title (e.g. "Slope from two points").

JSON safety: never put a double-quote character inside a string value (quote words with single
quotes 'like this'); write every backslash doubled as JSON requires (e.g. "$\\\\frac{{1}}{{2}}$").

Respond ONLY with JSON: {{"notes": [{{"topic": str, "subtopic": str, "rule_or_method": str,
"worked_explanation": str}}]}}"""


def _source_title(course: dict, code: str, title: str) -> str:
    return f"{course['book']} — Unit {code} {title}"


def _seed_path(course: dict) -> Path:
    return SEEDS_DIR / course["seed_file"]


def _load_saved(course: dict) -> dict:
    path = _seed_path(course)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"units": {}}


async def study(course: dict, only: set[str] | None) -> None:
    provider = ClaudeCliProvider(model="sonnet")
    saved = _load_saved(course)
    for code, title, pdf in _unit_pdfs(course):
        if only and code not in only:
            continue
        if code in saved["units"]:
            print(f"Unit {code}: already studied, skipping", flush=True)
            continue
        pages = _pages(pdf)
        idx = _notes_pages(pages)
        text = "\n\n=== next page ===\n\n".join(_clean(pages[i]) for i in idx)
        print(f"Unit {code} {title}: {len(idx)} notes pages, {len(text) // 1000}k chars -> Newton...", flush=True)
        notes = None
        for attempt in (1, 2):
            raw = await provider.complete(SYSTEM, f"Unit {code}: {title}\n\n{text}")
            try:
                notes = extract_json_object(raw)["notes"]
                break
            except (ValueError, KeyError) as exc:
                raw_path = WORK_DIR / f"{course['level'].replace(' ', '_')}_unit_{code}_raw_{attempt}.txt"
                raw_path.write_text(raw, encoding="utf-8")
                print(f"  reply {attempt} was not valid JSON ({exc}); saved to {raw_path}", flush=True)
        if notes is None:
            print(f"  Unit {code} skipped this run; rerun to retry", flush=True)
            continue
        good = []
        for n in notes:
            if n.get("topic") not in TOPICS:
                n["topic"] = "Algebra"
            good.append({
                "topic": n["topic"],
                "subtopic": n["subtopic"].strip(),
                "curriculum": CURRICULUM,
                "level": course["level"],
                "rule_or_method": n["rule_or_method"].strip(),
                "worked_explanation": n["worked_explanation"].strip(),
                "source_url": course["source_url"],
                "source_title": _source_title(course, code, title),
                "confidence": 0.9,
            })
        saved["units"][code] = good
        _seed_path(course).write_text(json.dumps(saved, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"  saved {len(good)} notes", flush=True)


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def check(course: dict) -> int:
    """Flags any 8-word run in a saved note that also appears in that unit's notes pages."""
    saved = _load_saved(course)
    units = {code: pdf for code, _, pdf in _unit_pdfs(course)}
    flagged = 0
    for code, notes in saved["units"].items():
        pages = _pages(units[code])
        src = _words(" ".join(pages))
        grams = {" ".join(src[i:i + 8]) for i in range(len(src) - 7)}
        for n in notes:
            w = _words(n["rule_or_method"] + " " + n["worked_explanation"])
            hits = {" ".join(w[i:i + 8]) for i in range(len(w) - 7)} & grams
            if hits:
                flagged += 1
                print(f"Unit {code} / {n['subtopic']}: {len(hits)} copied run(s), e.g. '{sorted(hits)[0]}'")
    total = sum(len(v) for v in saved["units"].values())
    print(f"{total} notes checked, {flagged} with copied text.")
    return flagged


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--course", required=True, choices=sorted(COURSES))
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--study", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--units", help="comma-separated unit codes, e.g. 4a,5")
    args = parser.parse_args()
    course = COURSES[args.course]
    only = set(args.units.split(",")) if args.units else None
    if args.list:
        for code, title, pdf in _unit_pdfs(course):
            pages = _pages(pdf)
            idx = _notes_pages(pages)
            print(f"Unit {code:3} {title:45} {len(pages):4} pages, notes pages: {[i + 1 for i in idx]}")
    if args.study:
        asyncio.run(study(course, only))
    if args.check:
        check(course)


if __name__ == "__main__":
    main()
