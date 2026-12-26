"""PRIVATE, admin-only IB SL past papers (built by app/past_papers/build.py
into private_content/, which is never committed or deployed). Every route
needs an ADMIN_EMAILS account, or PAST_PAPERS_OPEN=true on this machine;
otherwise 404.

`course` picks the course (aa-sl, the default, or ai-sl); `paper_no` (1 or 2)
narrows the listing and topic sets to one paper.

A course may also have `revision_units.json` beside its index: a hand-made
map of questions onto a teacher's unit list (AI HL has one), which adds
"Revision by unit" sets."""
import json
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException

from app.auth.dependencies import get_current_user_optional, get_private_viewer
from app.billing.access import LOCKED, access_level
from app.content_images import image_src, lock_answers
from app.config import get_settings
from app.past_papers.build import COURSES, course_topics

router = APIRouter(prefix="/api/past-papers", tags=["past-papers"], dependencies=[Depends(get_private_viewer)])


def _root(course: str) -> Path:
    if course not in COURSES:
        raise HTTPException(404, "Not found")
    return Path(get_settings().private_content_dir) / "past_papers" / COURSES[course]["subdir"]


_MONTHS = {"may": 5, "nov": 11}


def _chronological(paper: dict) -> tuple:
    """Sort key from ids like '2023-may-tz1-p2': year, May before November, TZ1 before TZ2."""
    parts = paper["id"].split("-") + ["", ""]
    year = int(parts[0]) if parts[0].isdigit() else 0
    tz = next((p for p in parts if p.startswith("tz")), "tz0")
    return year, _MONTHS.get(parts[1], 0), tz, paper.get("paper", 0)


def _index(course: str) -> dict:
    path = _root(course) / "index.json"
    if not path.exists():
        raise HTTPException(404, "Not found")
    index = json.loads(path.read_text(encoding="utf-8"))
    index["papers"].sort(key=_chronological)  # every listing and set runs oldest to newest
    return index


def _units(course: str) -> dict | None:
    """The course's revision-unit map, or None when it has none."""
    path = _root(course) / "revision_units.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _letters(entry: dict, unit: str) -> list[str]:
    """A map entry's subtopic letters within one unit ("12c" -> "c")."""
    return [c[len(unit):] for c in entry.get("codes", []) if c[:len(unit)] == unit and c[len(unit):].isalpha()]


def _unit_entries(course: str, units: dict, paper_no: int | None, unit: str) -> list[tuple]:
    """Every (paper, question, entry, letters, other course or None) in one unit.
    Map keys are "<paper id>/<n>" for this course's papers, or
    "<course>:<paper id>/<n>" for another course's (AI HL tops up thin units
    with AI SL questions); `paper_no` applies to both."""
    out = []
    for c in [course] + sorted({k.split(":")[0] for k in units["questions"] if ":" in k} - {course}):
        prefix = "" if c == course else f"{c}:"
        for p in _papers(c, paper_no):
            for q in p["questions"]:
                entry = units["questions"].get(f"{prefix}{p['id']}/{q['n']}")
                if entry and (letters := _letters(entry, unit)):
                    out.append((p, q, entry, letters, None if c == course else c))
    return out


def _papers(course: str, paper_no: int | None) -> list[dict]:
    return [p for p in _index(course)["papers"] if paper_no is None or p["paper"] == paper_no]


@router.get("")
def list_past_papers(course: str = "aa-sl", paper_no: int | None = None):
    """Papers and topics with question counts (no images), plus which courses
    and paper numbers exist so the page can offer switches."""
    all_papers = _index(course)["papers"]
    papers = [p for p in all_papers if paper_no is None or p["paper"] == paper_no]
    topics = [
        {
            "number": n,
            "title": t,
            "count": sum(1 for p in papers for q in p["questions"] if q.get("topic") == n),
        }
        for n, t in course_topics(course).items()
    ]
    return {
        "course": {"id": course, "name": COURSES[course]["name"], "short": COURSES[course]["short"]},
        "courses": [
            {"id": c, "short": v["short"]} for c, v in COURSES.items()
            if (Path(get_settings().private_content_dir) / "past_papers" / v["subdir"] / "index.json").exists()
        ],
        "paper_numbers": sorted({p["paper"] for p in all_papers}),
        "papers": [
            {
                "id": p["id"], "label": p["label"], "paper": p["paper"], "count": len(p["questions"]),
                "solved": sum(1 for q in p["questions"] if q.get("parts")),
            }
            for p in papers
        ],
        "topics": topics,
        "units": [
            {
                "number": int(u),
                "title": spec["title"],
                "count": len(_unit_entries(course, units, paper_no, u)),
            }
            for u, spec in units["units"].items()
        ] if (units := _units(course)) else [],
        "unsolved": sum(1 for p in papers for q in p["questions"] if not q.get("parts")),
    }


@router.get("/questions")
def get_questions(paper: str | None = None, topic: int | None = None, course: str = "aa-sl", paper_no: int | None = None, unit: int | None = None, user=Depends(get_current_user_optional)):
    result = _get_questions(paper, topic, course, paper_no, unit)
    if access_level(user) == LOCKED:  # previews: the questions, not the model answers
        result = {**result, "answers_locked": True, "questions": [lock_answers(q) for q in result["questions"]]}
    return result


def _get_questions(paper, topic, course, paper_no, unit):
    """One printable set: a whole paper (in order), one topic across papers, or
    one revision unit (grouped by its subtopics) — of one paper number when
    `paper_no` is given."""
    if sum(x is not None for x in (paper, topic, unit)) != 1:
        raise HTTPException(400, "Give exactly one of paper, topic or unit.")
    if unit is not None:
        return _unit_set(course, paper_no, str(unit))
    if topic is not None and topic not in course_topics(course):
        raise HTTPException(404, "Not found")
    root = _root(course)
    papers = _papers(course, paper_no)
    out = []
    for p in papers:
        if paper is not None and p["id"] != paper:
            continue
        for q in p["questions"]:
            if topic is not None and q.get("topic") != topic:
                continue
            # not yet solved -> no "parts" key: send [] (the page shows the question only)
            out.append({"parts": [], **q, "paper_label": p["label"], "image": image_src(root / q["image"])})
    if not out:
        raise HTTPException(404, "Not found")
    if paper:
        title = next(p["label"] for p in papers if p["id"] == paper)
    else:
        # one-paper courses (Edexcel P1) don't need "(Paper 1)" in the title
        title = f"Topic {topic}: {course_topics(course)[topic]}" + (f" (Paper {paper_no})" if paper_no and "topics" not in COURSES[course] else "")
    return {"title": title, "questions": out}


def _unit_set(course: str, paper_no: int | None, unit: str) -> dict:
    """A revision unit's questions, under their subtopic headings in the unit's
    order, oldest paper first within each subtopic (another course's
    questions are labelled with that course, e.g. "AI SL · May 2021 ...")."""
    units = _units(course)
    if not units or unit not in units["units"]:
        raise HTTPException(404, "Not found")
    spec = units["units"][unit]
    order = list(spec["subtopics"])
    found = []
    for p, q, entry, letters, other in _unit_entries(course, units, paper_no, unit):
        group = spec["subtopics"][letters[0]]
        label = f"{COURSES[other]['short']} · {p['label']}" if other else p["label"]
        found.append(((order.index(letters[0]), _chronological(p), q["n"], bool(other)), {
            "parts": [], **q, "subtopic": group, "group": group, "note": entry.get("note", ""),
            "paper_label": label, "image": image_src(_root(other or course) / q["image"]),
        }))
    if not found:
        raise HTTPException(404, "Not found")
    found.sort(key=lambda t: t[0])
    title = f"Unit {unit}: {spec['title']}" + (f" (Paper {paper_no})" if paper_no else "")
    return {"title": title, "questions": [t[1] for t in found]}
