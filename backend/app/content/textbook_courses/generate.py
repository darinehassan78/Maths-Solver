"""Has Newton write every page of a textbook course (see COURSES in
__init__.py), grounded on the knowledge store, and saves each one as JSON.
Pages that already exist are skipped unless --force is passed.

    python -m app.content.textbook_courses.generate --course edexcel-ial
    python -m app.content.textbook_courses.generate --course edexcel-ial --only p1-surds --force
    python -m app.content.textbook_courses.generate --course edexcel-ial --diagrams   # backfill diagrams
    python -m app.content.textbook_courses.generate --course edexcel-ial --check      # re-check picture text
    python -m app.content.textbook_courses.generate --course edexcel-ial --rebuild    # recompute diagrams (no LLM)
"""
import argparse
import asyncio
import json

from app.content.textbook_courses import get_course, iter_pages, load_page, page_path
from app.core.curriculum_data import Curriculum
from app.db.session import SessionLocal
from app.schemas.notes import NoteContent, NotesRequest
from app.services.note_diagrams import build_note_diagrams
from app.services.notes_service import add_diagrams, ensure_accurate_picture, generate_verified_notes


def _guidance(book: dict, page: dict) -> str | None:
    """Book-level conventions (e.g. g = 9.8 in Mechanics) plus any page-specific guidance."""
    parts = [g for g in (book.get("guidance"), page.get("guidance")) if g]
    return "\n\n".join(parts) or None


def _book_of(course: dict, slug: str) -> dict:
    return next(book for book, _, page in iter_pages(course) if page["slug"] == slug)


async def _generate_page(course: dict, book: dict, chapter: dict, page: dict, sem: asyncio.Semaphore) -> str:
    async with sem:
        db = SessionLocal()
        try:
            request = NotesRequest(
                topic=page["topic"],
                subtopic=f"{page['subtopic']} ({book['title']}, Chapter {chapter['number']}: {chapter['title']})",
                curriculum=Curriculum(course["curriculum"]),
                level=book["level"],
            )
            note = await generate_verified_notes(request, db, extra_instructions=_guidance(book, page))
        finally:
            db.close()
        note = await ensure_accurate_picture(note, extra_instructions=_guidance(book, page))
    note.applicable_curricula = course["applicable_curricula"]
    _save(course, page, note)
    flag = "" if note.verified else f"  (verifier issues: {len(note.verification_notes)})"
    return f"  wrote {page['slug']}{flag}"


def _save(course: dict, page: dict, note: NoteContent) -> None:
    path = page_path(course["id"], page["slug"])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(note.model_dump(), indent=2, ensure_ascii=False), encoding="utf-8")


async def _diagram_page(course: dict, page: dict, sem: asyncio.Semaphore) -> str:
    async with sem:
        note = await add_diagrams(
            load_page(course["id"], page["slug"]), extra_instructions=_guidance(_book_of(course, page["slug"]), page)
        )
    _save(course, page, note)
    return f"  diagrams added to {page['slug']} ({', '.join(d.kind for d in note.diagrams)})"


async def backfill_diagrams(course: dict, only: list[str] | None, concurrency: int, force: bool = False) -> None:
    todo = []
    for _, _, page in iter_pages(course):
        note = load_page(course["id"], page["slug"])
        if note is not None and (force or not note.diagrams) and (not only or page["slug"] in only):
            todo.append(page)
    print(f"{len(todo)} page(s) need diagrams.")
    sem = asyncio.Semaphore(concurrency)
    for done in asyncio.as_completed([asyncio.create_task(_diagram_page(course, p, sem)) for p in todo]):
        try:
            print(await done, flush=True)
        except Exception as exc:  # noqa: BLE001 - report and carry on
            print(f"  FAILED: {exc}", flush=True)


async def _check_page(course: dict, page: dict, sem: asyncio.Semaphore) -> str:
    async with sem:
        before = load_page(course["id"], page["slug"])
        after = await ensure_accurate_picture(before, extra_instructions=_guidance(_book_of(course, page["slug"]), page))
    if after is before:
        return f"  {page['slug']}: picture text matches the diagrams"
    _save(course, page, after)
    return f"  {page['slug']}: picture section redone ({', '.join(d.kind for d in after.diagrams)})"


async def check_pictures(course: dict, only: list[str] | None, concurrency: int) -> None:
    todo = [
        page for _, _, page in iter_pages(course)
        if (not only or page["slug"] in only) and (n := load_page(course["id"], page["slug"])) is not None and n.diagrams
    ]
    print(f"Checking {len(todo)} page(s).")
    sem = asyncio.Semaphore(concurrency)
    for done in asyncio.as_completed([asyncio.create_task(_check_page(course, p, sem)) for p in todo]):
        try:
            print(await done, flush=True)
        except Exception as exc:  # noqa: BLE001 - report and carry on
            print(f"  FAILED: {exc}", flush=True)


def rebuild_diagrams(course: dict, only: list[str] | None) -> None:
    """Recomputes every diagram from its stored inputs with the current
    builder (e.g. after improving labels) — no LLM call, text unchanged."""
    for _, _, page in iter_pages(course):
        note = load_page(course["id"], page["slug"])
        if note is None or not note.diagrams or (only and page["slug"] not in only):
            continue
        rebuilt = build_note_diagrams([d.model_dump() for d in note.diagrams])
        _save(course, page, note.model_copy(update={"diagrams": rebuilt}))
        print(f"  rebuilt {page['slug']}")


async def main(
    course_id: str, only: list[str] | None, force: bool, concurrency: int, diagrams: bool = False, check: bool = False, rebuild: bool = False
) -> None:
    course = get_course(course_id)
    if course is None:
        raise SystemExit(f"Unknown course {course_id!r}")
    if diagrams:
        await backfill_diagrams(course, only, concurrency, force)
        return
    if check:
        await check_pictures(course, only, concurrency)
        return
    if rebuild:
        rebuild_diagrams(course, only)
        return
    todo = [
        (book, chapter, page)
        for book, chapter, page in iter_pages(course)
        if (not only or page["slug"] in only) and (force or not page_path(course_id, page["slug"]).exists())
    ]
    print(f"{len(todo)} page(s) to generate for {course['title']}.")
    sem = asyncio.Semaphore(concurrency)
    tasks = [asyncio.create_task(_generate_page(course, *t, sem)) for t in todo]
    for done in asyncio.as_completed(tasks):
        try:
            print(await done, flush=True)
        except Exception as exc:  # keep going; report the failure and rerun later
            print(f"  FAILED: {exc}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--course", required=True)
    parser.add_argument("--only", nargs="*", help="slugs to (re)generate")
    parser.add_argument("--force", action="store_true", help="overwrite pages that already exist")
    parser.add_argument("--concurrency", type=int, default=3)
    parser.add_argument("--diagrams", action="store_true", help="add diagrams to existing pages that have none")
    parser.add_argument("--check", action="store_true", help="check each page's picture text against its diagrams")
    parser.add_argument("--rebuild", action="store_true", help="recompute diagrams from stored inputs (no LLM)")
    args = parser.parse_args()
    asyncio.run(main(args.course, args.only, args.force, args.concurrency, args.diagrams, args.check, args.rebuild))
