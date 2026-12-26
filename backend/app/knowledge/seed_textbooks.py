"""Loads the hand-written textbook seed notes (app/knowledge/seeds/) into the
knowledge store. Dry-run by default; pass --apply to embed and write.

    python -m app.knowledge.seed_textbooks            # preview only
    python -m app.knowledge.seed_textbooks --apply    # write to the DB
    python -m app.knowledge.seed_textbooks --chapters P1:1-4,S1:1-3 --apply
    (book codes: P1-P4, S1, M1-M3, ALG1 = American Algebra 1 units)

Idempotent: a note whose (source_title, subtopic) is already stored is
skipped, so re-running after adding notes only inserts the new ones.
"""
import argparse
import asyncio
import re

from sqlalchemy import select

from app.db.models import KnowledgeChunk
from app.db.session import SessionLocal
from app.knowledge.seeds.american_algebra1 import NOTES as _ALG1_NOTES
from app.knowledge.seeds.edexcel_ial_p1_s1 import NOTES as _P1_S1_NOTES
from app.knowledge.seeds.edexcel_ial_p2_m3 import NOTES as _P2_M3_NOTES
from app.knowledge.vector_store import store_knowledge_note

NOTES = _P1_S1_NOTES + _P2_M3_NOTES + _ALG1_NOTES

_BOOK_CODES = {
    "Pure Mathematics 1": "P1", "Pure Mathematics 2": "P2", "Pure Mathematics 3": "P3", "Pure Mathematics 4": "P4",
    "Statistics 1": "S1", "Mechanics 1": "M1", "Mechanics 2": "M2", "Mechanics 3": "M3",
    "Algebra 1": "ALG1",  # American curriculum (All Things Algebra pack), chapters are its units
}


def _book_and_chapter(note: dict) -> tuple[str, int]:
    book = next(code for name, code in _BOOK_CODES.items() if note["level"].startswith(name))
    # Edexcel notes cite "— Ch 3 ...", American ones "— Unit 4a ..." (4a and 4b both count as unit 4).
    chapter = int(re.search(r"— (?:Ch|Unit) (\d+)", note["source_title"]).group(1))
    return book, chapter


def _parse_chapters(spec: str | None) -> dict[str, set[int]] | None:
    """"P1:1-4,S1:1-3" -> {"P1": {1, 2, 3, 4}, "S1": {1, 2, 3}}; None means every chapter."""
    if not spec:
        return None
    wanted: dict[str, set[int]] = {}
    for part in spec.split(","):
        book, rng = part.strip().split(":")
        lo, _, hi = rng.partition("-")
        wanted.setdefault(book.upper(), set()).update(range(int(lo), int(hi or lo) + 1))
    return wanted


async def main(apply: bool, chapters: str | None) -> None:
    wanted = _parse_chapters(chapters)
    notes = [
        n for n in NOTES
        if wanted is None or _book_and_chapter(n)[1] in wanted.get(_book_and_chapter(n)[0], set())
    ]
    db = SessionLocal()
    try:
        existing = {
            (title, subtopic)
            for title, subtopic in db.execute(select(KnowledgeChunk.source_title, KnowledgeChunk.subtopic))
        }
        todo = [n for n in notes if (n["source_title"], n["subtopic"]) not in existing]
        print(f"{len(notes)} seed notes selected, {len(notes) - len(todo)} already stored, {len(todo)} to add.")
        for note in todo:
            print(f"  [{note['level']}] {note['topic']} / {note['subtopic']}")
        if not apply:
            print("Dry run - nothing written. Re-run with --apply to store these.")
            return
        for i, note in enumerate(todo, 1):
            await store_knowledge_note(db, note)
            print(f"  stored {i}/{len(todo)}")
    finally:
        db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="embed and write the notes to the database")
    parser.add_argument("--chapters", help='limit to chapters, e.g. "P1:1-4,S1:1-3" (default: all)')
    args = parser.parse_args()
    asyncio.run(main(args.apply, args.chapters))
