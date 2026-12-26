"""Knowledge-store notes for the American curriculum, Algebra 1.

Written by Newton (app/knowledge/study_pack.py --course alg1) from the
lesson outlines and guided-notes pages of the user's own All Things Algebra
Algebra 1 Curriculum pack. Everything is ORIGINAL wording with Newton's own
example numbers: the pack's licence forbids putting its content online, so
nothing is reproduced, and study_pack --check looks for copied runs of text.
Each note cites the pack and unit so it can be traced or removed later.

The notes themselves live in american_algebra1.json (one list per unit).
"""
import json
from pathlib import Path

_DATA = Path(__file__).with_suffix(".json")

NOTES: list[dict] = (
    [n for unit in json.loads(_DATA.read_text(encoding="utf-8"))["units"].values() for n in unit]
    if _DATA.exists()
    else []
)
