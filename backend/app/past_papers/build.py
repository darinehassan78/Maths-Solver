"""Builds the PRIVATE, admin-only IB past-paper sets (see .gitignore:
backend/private_content/ is never committed or deployed).

    python -m app.past_papers.build --crop    # questions -> images (no AI)
    python -m app.past_papers.build --solve   # topic + model answer per question (1 AI call each)

Each question is cropped straight from the paper PDF as an image (exact,
diagrams included, no retyping), with the empty answer lines and "do not
write on this page" pages cut out. Logic then reads the question image with
that question's markscheme pages and writes a step-by-step model answer whose
final answers agree with the markscheme, and tags the IB topic.
"""
import argparse
import asyncio
import base64
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

from app.config import get_settings
from app.providers.base import ImagePayload
from app.providers.factory import AgentRole, get_llm_provider
from app.utils.json_utils import extract_json_object

SOURCE = Path(r"C:\Users\Asus\OneDrive\Desktop\Darine 2025-2026\IB Curriculum\AA SL\Past Papers")
# More AA SL papers live in an older Grade 10 folder
_G10 = Path(r"C:\Users\Asus\OneDrive\Desktop\DARINE\IB Curriculum\Grade 10\Past Papers")
G10_AA, G10_M24 = _G10 / "Analysis and Approach SL", _G10 / "May 2024"
_AA = "Mathematics_analysis_and_approaches_paper_"
PAPERS = [
    {
        "id": "2023-may-tz1-p2", "label": "May 2023 TZ1 Paper 2", "paper": 2,
        "pdf": SOURCE / "May2023" / "May2023-Mathematics_analysis_and_approaches_paper_2__TZ1_SL.pdf",
        "ms": SOURCE / "May2023" / "May2023-Mathematics_analysis_and_approaches_paper_2__TZ1_SL_markscheme.pdf",
    },
    {
        "id": "2023-may-tz2-p2", "label": "May 2023 TZ2 Paper 2", "paper": 2,
        "pdf": SOURCE / "May2023" / "May2023-Mathematics_analysis_and_approaches_paper_2__TZ2_SL.pdf",
        "ms": SOURCE / "May2023" / "May2023-Mathematics_analysis_and_approaches_paper_2__TZ2_SL_markscheme.pdf",
    },
    {"id": "2021-may-tz1-p2", "label": "May 2021 TZ1 Paper 2", "paper": 2,
     "pdf": SOURCE / "2021May" / "2021May_TZ1_P2.pdf", "ms": SOURCE / "2021May" / "2021May_TZ1_P2_MS.pdf"},
    {"id": "2021-may-tz2-p2", "label": "May 2021 TZ2 Paper 2", "paper": 2,
     "pdf": SOURCE / "2021May" / "2021May_TZ2_P2.pdf", "ms": SOURCE / "2021May" / "2021May_TZ2_P2_MS.pdf"},
    {"id": "2022-nov-p2", "label": "Nov 2022 Paper 2", "paper": 2,
     "pdf": SOURCE / "2022May" / "2022Nov_P2.pdf", "ms": SOURCE / "2022May" / "2022Nov_P2_MS.pdf"},
    {"id": "2023-nov-tz1-p2", "label": "Nov 2023 TZ1 Paper 2", "paper": 2,
     "pdf": SOURCE / "Nov2023" / "October2023-Mathematics_analysis_and_approaches_paper_2__TZ1_SL (1).pdf",
     "ms": SOURCE / "Nov2023" / "November2023-Mathematics_analysis_and_approaches_paper_2__TZ1_SL_markscheme.pdf"},
    {"id": "2023-nov-tz2-p2", "label": "Nov 2023 TZ2 Paper 2", "paper": 2,
     "pdf": SOURCE / "Nov2023" / "October2023-Mathematics_analysis_and_approaches_paper_2__TZ2_SL.pdf",
     "ms": SOURCE / "Nov2023" / "November2023-Mathematics_analysis_and_approaches_paper_2__TZ2_SL_markscheme.pdf"},
    # the file named 2024May_TZ1_P2_MS.pdf is an exact copy of the question paper: no markscheme
    {"id": "2024-may-tz1-p2", "label": "May 2024 TZ1 Paper 2", "paper": 2,
     "pdf": SOURCE / "May2024" / "2024May_TZ1_P2.pdf", "ms": None},
    {"id": "2024-nov-tz1-p2", "label": "Nov 2024 TZ1 Paper 2", "paper": 2,
     "pdf": SOURCE / "2024Nov" / "2024Nov_TZ1_P2.pdf", "ms": SOURCE / "2024Nov" / "2024Nov_TZ1_P2_MS.pdf"},
    {"id": "2024-nov-tz2-p2", "label": "Nov 2024 TZ2 Paper 2", "paper": 2,
     "pdf": SOURCE / "2024Nov" / "2024Nov_TZ2_P2.pdf", "ms": SOURCE / "2024Nov" / "2024Nov_TZ2_P2_MS.pdf"},
    # Paper 1 (no calculator), added 2026-11-12. Cover codes checked: 7109 = TZ1,
    # 7114 = TZ2; "2225" = May 2025, although its folder is called "May 2026".
    # May2023/2023May_TZ1_P1.pdf is a byte-identical copy of the long-named TZ1 file.
    {"id": "2021-may-tz1-p1", "label": "May 2021 TZ1 Paper 1", "paper": 1,
     "pdf": SOURCE / "2021May" / "2021May_TZ1_P1.pdf", "ms": SOURCE / "2021May" / "2021May_TZ1_P1_MS.pdf"},
    {"id": "2021-may-tz2-p1", "label": "May 2021 TZ2 Paper 1", "paper": 1,
     "pdf": SOURCE / "2021May" / "2021May_TZ2_P1.pdf", "ms": SOURCE / "2021May" / "2021May_TZ2_P1_MS.pdf"},
    {"id": "2022-may-tz2-p1", "label": "May 2022 TZ2 Paper 1", "paper": 1,
     "pdf": SOURCE / "2022May" / "2022May_TZ2_P1.pdf", "ms": SOURCE / "2022May" / "2022May_TZ2_P1_MS.pdf"},
    {"id": "2023-may-tz1-p1", "label": "May 2023 TZ1 Paper 1", "paper": 1,
     "pdf": SOURCE / "May2023" / "May2023-Mathematics_analysis_and_approaches_paper_1__TZ1_SL.pdf",
     "ms": SOURCE / "May2023" / "May2023-Mathematics_analysis_and_approaches_paper_1__TZ1_SL_markscheme.pdf"},
    {"id": "2023-may-tz2-p1", "label": "May 2023 TZ2 Paper 1", "paper": 1,
     "pdf": SOURCE / "May2023" / "May2023-Mathematics_analysis_and_approaches_paper_1__TZ2_SL.pdf",
     "ms": SOURCE / "May2023" / "May2023-Mathematics_analysis_and_approaches_paper_1__TZ2_SL_markscheme.pdf"},
    {"id": "2023-nov-tz1-p1", "label": "Nov 2023 TZ1 Paper 1", "paper": 1,
     "pdf": SOURCE / "Nov2023" / "October2023-Mathematics_analysis_and_approaches_paper_1__TZ1_SL.pdf",
     "ms": SOURCE / "Nov2023" / "November2023-Mathematics_analysis_and_approaches_paper_1__TZ1_SL_markscheme.pdf"},
    {"id": "2023-nov-tz2-p1", "label": "Nov 2023 TZ2 Paper 1", "paper": 1,
     "pdf": SOURCE / "Nov2023" / "October2023-Mathematics_analysis_and_approaches_paper_1__TZ2_SL.pdf",
     "ms": SOURCE / "Nov2023" / "October2023-Mathematics_analysis_and_approaches_paper_1__TZ2_SL_markscheme.pdf"},
    {"id": "2025-may-tz2-p1", "label": "May 2025 TZ2 Paper 1", "paper": 1,
     "pdf": SOURCE / "May 2026" / "M25-Maths-AA-SL-TZ2-P1-May 2026.pdf", "ms": SOURCE / "May 2026" / "M25-Maths-AA-SL-TZ2-P1-MS.pdf"},
    # Added 2026-12-20 from the Grade 10 folder. Cover codes checked: N21 8821-7104/7105;
    # M24 2224-7104 (P1 TZ1), 2224-7109 (P1 TZ2), 2224-7110 (P2 TZ2).
    {"id": "2021-nov-p1", "label": "Nov 2021 Paper 1", "paper": 1,
     "pdf": G10_AA / "Nov 2021" / f"{_AA}1__SL.pdf", "ms": G10_AA / "Nov 2021" / f"{_AA}1__SL_markscheme.pdf"},
    # its inner pages are 637x884 pt (about 21 pt of extra margin each side), so the layout shifts
    {"id": "2021-nov-p2", "label": "Nov 2021 Paper 2", "paper": 2,
     "pdf": G10_AA / "Nov 2021" / f"{_AA}2__SL.pdf", "ms": G10_AA / "Nov 2021" / f"{_AA}2__SL_markscheme.pdf",
     "geo": {"left": 71, "header": 77, "footer": 793, "x0": 49, "x1": 588}},
    {"id": "2024-may-tz1-p1", "label": "May 2024 TZ1 Paper 1", "paper": 1,
     "pdf": G10_M24 / f"{_AA}1__TZ1_SL.pdf", "ms": G10_M24 / f"{_AA}1__TZ1_SL_markscheme.pdf"},
    {"id": "2024-may-tz2-p1", "label": "May 2024 TZ2 Paper 1", "paper": 1,
     "pdf": G10_M24 / f"{_AA}1__TZ2_SL.pdf", "ms": G10_M24 / f"{_AA}1__TZ2_SL_markscheme.pdf"},
    {"id": "2024-may-tz2-p2", "label": "May 2024 TZ2 Paper 2", "paper": 2,
     "pdf": G10_M24 / f"{_AA}2__TZ2_SL.pdf", "ms": G10_M24 / f"{_AA}2__TZ2_SL_markscheme.pdf"},
    # Downloaded by the user 2026-12-20 (ib-math-aa-sl-<year>-may-paper-<p>-tz<z>_qp/_ms.pdf).
    # Cover codes checked: M22 7109/7110/7115; M25 7109/7110/7115/7119/7120.
    *[
        {"id": f"{y}-may-tz{z}-p{p}", "label": f"May {y} TZ{z} Paper {p}", "paper": p,
         "pdf": SOURCE / f"ib-math-aa-sl-{y}-may-paper-{p}-tz{z}_qp.pdf",
         "ms": SOURCE / f"ib-math-aa-sl-{y}-may-paper-{p}-tz{z}_ms.pdf"}
        for y, p, z in [(2022, 1, 1), (2022, 2, 1), (2022, 2, 2),
                        (2025, 1, 1), (2025, 2, 1), (2025, 2, 2), (2025, 1, 3), (2025, 2, 3)]
    ],
    # Second batch of downloads, 2026-12-20. Codes checked: N22 8822-7104; N24 8824-7104/7109;
    # N25 8825-7109/7110/7119/7120; M26 2226-5018/5019 (TZ1), 5023/5024 (TZ2), 5028/5029 (TZ3).
    {"id": "2022-nov-p1", "label": "Nov 2022 Paper 1", "paper": 1,
     "pdf": SOURCE / "ib-math-aa-sl-2022-november-paper-1_qp.pdf", "ms": SOURCE / "ib-math-aa-sl-2022-november-paper-1_ms.pdf"},
    *[
        {"id": f"{y}-{s[:3]}-tz{z}-p{p}", "label": f"{s[:3].title()} {y} TZ{z} Paper {p}", "paper": p,
         "pdf": SOURCE / f"ib-math-aa-sl-{y}-{s}-paper-{p}-tz{z}_qp.pdf",
         "ms": SOURCE / f"ib-math-aa-sl-{y}-{s}-paper-{p}-tz{z}_ms.pdf"}
        for y, s, p, z in [(2024, "november", 1, 1), (2024, "november", 1, 2),
                           (2025, "november", 1, 1), (2025, "november", 1, 3),
                           (2025, "november", 2, 1), (2025, "november", 2, 3),
                           *[(2026, "may", p, z) for p in (1, 2) for z in (1, 2, 3)]]
    ],
]

# IB Mathematics: Applications and Interpretation SL. The folder's file names
# are unreliable (May 2025 copies sit in "Nov 2025", Nov papers in "Oct 20xx"
# folders), so every pairing below was checked by the cover page and by the
# question content/marks matching the markscheme.
AI_SOURCE = Path(r"C:\Users\Asus\OneDrive\Desktop\Darine 2025-2026\IB Curriculum\AI SL\Past Papers")
_AI = "Mathematics_applications_and_interpretation_paper_"


def _ai(pid: str, label: str, paper: int, pdf: str, ms: str | None) -> dict:
    return {"id": pid, "label": label, "paper": paper, "pdf": AI_SOURCE / pdf, "ms": AI_SOURCE / ms if ms else None}


AI_PAPERS = [
    _ai("2021-may-tz1-p1", "May 2021 TZ1 Paper 1", 1, f"May 2021/{_AI}1__TZ1_SL.pdf", f"May 2021/{_AI}1__TZ1_SL_markscheme (1).pdf"),
    _ai("2021-may-tz2-p1", "May 2021 TZ2 Paper 1", 1, f"May 2021/{_AI}1__TZ2_SL.pdf", f"May 2021/{_AI}1__TZ2_SL_markscheme.pdf"),
    _ai("2021-may-tz1-p2", "May 2021 TZ1 Paper 2", 2, f"May 2021/{_AI}2__TZ1_SL.pdf", f"May 2021/{_AI}2__TZ1_SL_markscheme.pdf"),
    _ai("2021-may-tz2-p2", "May 2021 TZ2 Paper 2", 2, f"May 2021/{_AI}2__TZ2_SL.pdf", f"May 2021/{_AI}2__TZ2_SL_markscheme.pdf"),
    _ai("2021-nov-p1", "Nov 2021 Paper 1", 1, f"Nov 2021/{_AI}1__SL.pdf", f"Nov 2021/{_AI}1__SL_markscheme.pdf"),
    _ai("2021-nov-p2", "Nov 2021 Paper 2", 2, f"Nov 2021/{_AI}2__SL.pdf", f"Nov 2021/{_AI}2__SL_markscheme.pdf"),
    *[
        _ai(f"{y}-may-tz{z}-p{p}", f"May {y} TZ{z} Paper {p}", p, f"May {y}/{_AI}{p}__TZ{z}_SL.pdf", f"May {y}/{_AI}{p}__TZ{z}_SL_markscheme.pdf")
        for y in (2022, 2023, 2024) for p in (1, 2) for z in (1, 2)
    ],
    _ai("2022-nov-p1", "Nov 2022 Paper 1", 1, f"Oct 2022/{_AI}1__SL.pdf", f"Nov 2022/{_AI}1__SL_markscheme (1).pdf"),
    _ai("2022-nov-p2", "Nov 2022 Paper 2", 2, f"Nov 2022/{_AI}2__SL.pdf", f"Nov 2022/{_AI}2__SL_markscheme.pdf"),
    _ai("2023-nov-tz1-p1", "Nov 2023 TZ1 Paper 1", 1, f"October 2023/{_AI}1__TZ1_SL.pdf", f"Nov 2023/{_AI}1__TZ1_SL_markscheme.pdf"),
    _ai("2023-nov-tz1-p2", "Nov 2023 TZ1 Paper 2", 2, f"October 2023/{_AI}2__TZ1_SL.pdf", f"Nov 2023/{_AI}2__TZ1_SL_markscheme.pdf"),
    _ai("2023-nov-tz2-p2", "Nov 2023 TZ2 Paper 2", 2, f"October 2023/{_AI}2__TZ2_SL.pdf", f"Nov 2023/{_AI}2__TZ2_SL_markscheme.pdf"),
    *[
        _ai(f"2024-nov-tz{z}-p{p}", f"Nov 2024 TZ{z} Paper {p}", p, f"Oct 2024/{_AI}{p}__TZ{z}_SL.pdf", f"Nov 2024/{_AI}{p}__TZ{z}_SL_markscheme.pdf")
        for p in (1, 2) for z in (1, 2)
    ],
    _ai("2025-may-tz1-p1", "May 2025 TZ1 Paper 1", 1, f"May 2025/{_AI}1_TZ1_SL (1).pdf", f"May 2025/{_AI}1_TZ1_SL_markscheme (1).pdf"),
    _ai("2025-may-tz2-p1", "May 2025 TZ2 Paper 1", 1, f"May 2025/{_AI}1_TZ2_SL.pdf", f"May 2025/{_AI}1_TZ2_SL_markscheme.pdf"),
    _ai("2025-may-tz3-p1", "May 2025 TZ3 Paper 1", 1, f"May 2025/{_AI}1_TZ3_SL (1).pdf", f"May 2025/{_AI}1_TZ3_SL_markscheme (1).pdf"),
    _ai("2025-may-tz1-p2", "May 2025 TZ1 Paper 2", 2, f"Nov 2025/{_AI}2_TZ1_SL (1).pdf", f"Nov 2025/{_AI}2_TZ1_SL_markscheme (1).pdf"),
    _ai("2025-may-tz2-p2", "May 2025 TZ2 Paper 2", 2, f"Nov 2025/{_AI}2_TZ2_SL.pdf", f"Nov 2025/{_AI}2_TZ2_SL_markscheme.pdf"),
    _ai("2025-may-tz3-p2", "May 2025 TZ3 Paper 2", 2, f"Nov 2025/{_AI}2_TZ3_SL (1).pdf", f"Nov 2025/{_AI}2_TZ3_SL_markscheme (1).pdf"),
    *[
        _ai(f"2025-nov-tz{z}-p{p}", f"Nov 2025 TZ{z} Paper {p}", p, f"Nov 2025/{_AI}{p}_TZ{z}_SL.pdf", f"Nov 2025/{_AI}{p}_TZ{z}_SL_markscheme.pdf")
        for p in (1, 2) for z in (1, 3)
    ],
    # scanned papers (no text layer, no markscheme): questions located by OCR
    {**_ai("2026-may-tzc-p1", "May 2026 TZC Paper 1", 1, "May 2026/Math AISL Paper 1 TZC May 2026.pdf", None), "scan": True},
    {**_ai("2026-may-tzc-p2", "May 2026 TZC Paper 2", 2, "May 2026/Math AISL Paper 2 TZC May 2026.pdf", None), "scan": True},
]

# IB Mathematics: Applications and Interpretation HL (Papers 1, 2 and 3).
# Every file's cover code was checked against its markscheme (2026-11-10);
# the names in this folder are reliable.
AI_HL_SOURCE = Path(r"C:\Users\Asus\OneDrive\Desktop\Darine 2025-2026\IB Curriculum\AI HL\Isabella\Past Papers")


def _hl(stem: str, label: str, paper: int, pdf: str | None = None, ms: bool = True, scan: bool = False) -> dict:
    pid = stem.lower().replace("_", "-").replace("may", "-may").replace("nov", "-nov") + f"-p{paper}"
    entry = {
        "id": pid, "label": f"{label} Paper {paper}", "paper": paper,
        "pdf": AI_HL_SOURCE / (pdf or f"{stem}_P{paper}.pdf"),
        "ms": AI_HL_SOURCE / f"{stem}_P{paper}_MS.pdf" if ms else None,
    }
    return {**entry, "scan": True} if scan else entry


AI_HL_PAPERS = [
    *[_hl(f"2023May_TZ{z}", f"May 2023 TZ{z}", p) for z in (1, 2) for p in (1, 2, 3)],
    _hl("2023Nov", "Nov 2023", 1, ms=False),
    _hl("2024May_TZ1", "May 2024 TZ1", 2, ms=False, scan=True),
    *[_hl(f"2025May_TZ{z}", f"May 2025 TZ{z}", p, pdf="2025May_TZ3_P2 (1).pdf" if (z, p) == (3, 2) else None) for z in (1, 2, 3) for p in (1, 2, 3)],
    # "2026May_TZ1_P2.pdf" is really Paper 1 (cover: "Paper 1", 110 marks, one
    # paper for all zones); "2026May_TZ1_P1.pdf" is a worse, incomplete photo
    # copy of the same Paper 1, so it isn't used. There is no May 2026 Paper 2.
    # this scan sits larger on the page than the AI SL ones: marks reach ~565 pt,
    # the barcode starts ~775 pt, and the answer-box frame is a faint grey
    {**_hl("2026May", "May 2026", 1, pdf="2026May_TZ1_P2.pdf", ms=False, scan=True), "id": "2026-may-p1",
     "geo": {"x1": 580, "footer": 0.905, "box": (0.7, 225, 6)}},
]

# Edexcel International A Level Pure Mathematics P1 (WMA11). Files are named
# "<year>-pure1-<year>-<mm>-WMA11-01[R|A]-qp.pdf" with a matching "-ms.pdf".
# "OCT 2022 P1 QP/MS.pdf" are byte-identical copies of 2022-10 (not used);
# Oct 2020 has only a markscheme (no paper), so it can't be included.
IAL_SOURCE = Path(r"C:\Users\Asus\OneDrive\Desktop\Darine 2025-2026\A-LEVEL\Past Papers")
_MONTHS = {"01": ("jan", "January"), "06": ("jun", "June"), "10": ("oct", "October")}


def _ial_papers() -> list[dict]:
    out = []
    if not IAL_SOURCE.exists():
        return out
    for qp in sorted(IAL_SOURCE.glob("*-pure1-*-WMA11-01*-qp.pdf")):
        m = re.match(r"\d{4}-pure1-(\d{4})-(\d\d)-WMA11-01([A-Z]?)-qp\.pdf", qp.name)
        if not m:
            continue
        year, mm, variant = m.groups()
        short, month = _MONTHS[mm]
        ms = qp.with_name(qp.name.replace("-qp.pdf", "-ms.pdf"))
        out.append({
            "id": f"{year}-{short}" + (f"-{variant.lower()}" if variant else ""),
            "label": f"{month} {year}" + (f" ({variant})" if variant else ""),
            "paper": 1, "pdf": qp, "ms": ms if ms.exists() else None, "edexcel": True,
        })
    return out


IAL_P1_PAPERS = _ial_papers()

COURSES = {
    "aa-sl": {"name": "IB Mathematics: Analysis and Approaches SL", "short": "AA SL", "papers": PAPERS, "subdir": ""},
    "ai-sl": {"name": "IB Mathematics: Applications and Interpretation SL", "short": "AI SL", "papers": AI_PAPERS, "subdir": "ai-sl"},
    "ai-hl": {"name": "IB Mathematics: Applications and Interpretation HL", "short": "AI HL", "papers": AI_HL_PAPERS, "subdir": "ai-hl"},
    "ial-p1": {"name": "Edexcel International A Level Pure Mathematics 1 (WMA11)", "short": "IAL P1", "papers": IAL_P1_PAPERS, "subdir": "ial-p1",
               # the chapters of the Pearson Edexcel IAL Pure Mathematics 1 textbook
               "topics": {1: "Algebraic expressions", 2: "Quadratics", 3: "Equations and inequalities", 4: "Graphs and transformations",
                          5: "Straight line graphs", 6: "Trigonometric ratios", 7: "Radians", 8: "Differentiation", 9: "Integration"}},
}
# Same five syllabus topics in all the IB courses.
TOPICS = {1: "Number and Algebra", 2: "Functions", 3: "Geometry and Trigonometry", 4: "Statistics and Probability", 5: "Calculus"}


def course_topics(course: str) -> dict[int, str]:
    return COURSES[course].get("topics", TOPICS)

DPI = 150
SCALE = DPI / 72
HEADER_BOTTOM = 56  # pt: page header (paper code, page number) sits above this
FOOTER_TOP = 772  # pt: "Turn over" / page codes sit below this


def out_dir(course: str = "aa-sl") -> Path:
    """AA SL keeps its original location (past_papers/); other courses get a subfolder."""
    d = Path(get_settings().private_content_dir) / "past_papers" / COURSES[course]["subdir"]
    d.mkdir(parents=True, exist_ok=True)
    return d


# ------------------------------------------------------------------ layout


def _words(pdf: Path) -> list[list[dict]]:
    """Per page: words with positions (pt) from pdftotext -bbox."""
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "bbox.html"
        subprocess.run(["pdftotext", "-bbox", str(pdf), str(target)], check=True)
        text = target.read_text(encoding="utf-8")
    pages = []
    for chunk in text.split("<page ")[1:]:
        words = [
            {"x0": float(a), "y0": float(b), "x1": float(c), "y1": float(d), "t": html.unescape(t)}
            for a, b, c, d, t in re.findall(
                r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', chunk
            )
        ]
        pages.append(words)
    return pages


def _is_box_glyph(t: str) -> bool:
    """Private-use glyphs (some maths symbols and answer-line fills)."""
    return bool(t) and all(0xE000 <= ord(c) <= 0xF8FF for c in t)


def _answer_box_top(piece: Image.Image, start: int = 8, frac: float = 0.9, ink: int = 140, band: int = 1) -> int | None:
    """Row where the empty answer box starts: the first solid line running
    across almost the whole width (tables and diagrams are narrower), at or
    below `start` (callers pass the last row of question text, so a frame
    drawn around a table the student fills in isn't taken for the box).
    `band` > 1 lets a slightly tilted scanned line count across a few rows."""
    grey = piece.convert("L")
    w, h = grey.size
    data = grey.load()
    for y in range(max(8, start), h - band + 1):
        dark = sum(1 for x in range(0, w, 2) if any(data[x, y + k] < ink for k in range(band)))
        if dark * 2 > frac * w:
            return max(0, y - 4)
    return None


def _is_text(t: str) -> bool:
    """A real printed word, not answer-line dots or private-use glyphs."""
    # dotted answer lines come out as "\x08" + U+FFFD runs: no letter or digit
    return not _is_box_glyph(t) and any(c.isalnum() and c != "�" for c in t)


def _question_starts(pages: list[list[dict]], left: float = 50, fmt: str = "{}.") -> list[tuple[int, int, float]]:
    """(question number, page index, y) for each 'N.' (or `fmt`, e.g. 'Q{}.')
    at the left margin, in order 1, 2, 3, ..."""
    starts, want = [], 1
    for p, words in enumerate(pages):
        for w in sorted(words, key=lambda w: w["y0"]):
            label = fmt.format(want)
            # "Q6" for "Q6." happens in markschemes; a bare "6" never counts
            t = w["t"].strip()  # Edexcel PDFs append tab characters to some numbers ("2.\t\t")
            if w["x0"] < left and (t == label or (label.startswith("Q") and t == label.rstrip("."))):
                starts.append((want, p, w["y0"]))
                want += 1
    return starts


def _scan_starts(pages: list[list[dict]], left: float) -> list[tuple[int, int, float]]:
    """Scans: OCR can miss or misread a question number ("1." as "I." or
    nothing), so also try the "[Maximum mark" line every question opens with,
    numbered in page order, and keep whichever finds more questions."""
    by_number = _question_starts(pages, left)
    by_marks, want = [], 1
    for p, words in enumerate(pages):
        for w in sorted(words, key=lambda w: w["y0"]):
            # "[Maximum" with its bracket: the cover's "The maximum mark for this
            # paper" and question text like "The maximum number of ..." don't count
            if w["x0"] < left + 60 and w["t"][:1] in "[(" and w["t"][1:].lower().startswith("max"):
                if not by_marks or (p, w["y0"]) > (by_marks[-1][1], by_marks[-1][2] + 30):
                    by_marks.append((want, p, w["y0"]))
                    want += 1
    return by_marks if len(by_marks) > len(by_number) else by_number


def _page_text_between(words: list[dict], top: float, bottom: float) -> str:
    return " ".join(w["t"] for w in words if top <= w["y0"] <= bottom and not _is_box_glyph(w["t"]))


# Page geometry in pt on an A4-width (595 pt) page: question numbers sit left
# of `left`; the header is above `header`, the footer below `footer`; the crop
# keeps x0..x1 (drops the margins).
TEXT_GEO = {"left": 50, "header": HEADER_BOTTOM, "footer": FOOTER_TOP, "x0": 28, "x1": 567}
# Scans: a hatched binding strip down the left edge, codes printed sideways on
# the right, a barcode at the bottom, and everything a little further in.
# Scanned box edges are fainter and not perfectly level: lower thresholds.
SCAN_GEO = {"left": 80, "header": 56, "footer": 0.925, "x0": 48, "x1": 560, "box": (0.75, 180, 6)}


def _render(pdf: Path, tmp: Path) -> list[Path]:
    subprocess.run(["pdftoppm", "-r", str(DPI), "-png", str(pdf), str(tmp / "pg")], check=True)
    return sorted(tmp.glob("pg-*.png"), key=lambda f: int(f.stem.split("-")[1]))


def _scan_layout(pdf: Path, tmp: Path, override: dict | None = None) -> tuple[list[list[dict]], list[Path], dict]:
    """Scanned paper: each page is rescaled to A4 width at DPI and read with
    Windows' built-in OCR; word boxes are converted to pt like pdftotext's."""
    images = _render(pdf, tmp)
    width = round(595 * SCALE)
    for f in images:
        im = Image.open(f).convert("RGB")
        im.resize((width, round(im.height * width / im.width)), Image.LANCZOS).save(f)
    out = subprocess.run(
        ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(Path(__file__).with_name("ocr.ps1")), "-Dir", str(tmp)],
        check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout
    by_name: dict[str, list[dict]] = {f.name: [] for f in images}
    for line in out.splitlines():
        parts = line.split("\t")
        if len(parts) == 6 and parts[0] in by_name:
            x, y, w, h = (float(v) / SCALE for v in parts[1:5])
            t = parts[5]
            if x < SCAN_GEO["left"] and re.fullmatch(r"[0-9IlOoS]{1,2}\.", t):
                t = t.translate(str.maketrans("IlOoS", "11005"))  # OCR reads "1." as "I.", etc.
            by_name[parts[0]].append({"x0": x, "y0": y, "x1": x + w, "y1": y + h, "t": t})
    page_h = Image.open(images[0]).height / SCALE
    geo = {**SCAN_GEO, **(override or {})}
    return [by_name[f.name] for f in images], images, {**geo, "footer": geo["footer"] * page_h}


# Edexcel papers: question numbers at x ~70-90 pt; "DO NOT WRITE IN THIS AREA"
# runs sideways in both margins, "Leave blank"/"Q1" boxes sit right of 548 pt,
# and the page code (*P12345A0328*) and "Turn over" are below ~815 pt. The
# answer space is ruled lines (underscore "words"), followed by "(Total for
# Question N is X marks)", so a question's crop stops at its last real text.
EDX_GEO = {"left": 95, "header": 30, "footer": 815, "x0": 62, "x1": 548}
_EDX_SKIP = re.compile(r"continued|\(Total|TOTAL FOR PAPER|Leave blank|Turn over|^\s*END\s*$|\*P\d{4,}", re.I)
# older papers (2019) have a "Leave blank" column in the right margin with "Q1", "Q2" ... in it
_EDX_MARGIN = re.compile(r"^\s*(Leave|blank|Leave blank|Q\d{1,2})\s*$")
# a question ends at its own total line: on some papers the next question (or the
# attached answer book's cover) follows on the same page
_EDX_END = re.compile(r"\(Total for Question \d+|TOTAL FOR PAPER", re.I)


def _edx_left(pages: list[list[dict]]) -> float:
    """The crop's left edge for one paper: EDX_GEO's, or further left when the paper's
    text starts further left (2019 Jun/Oct question numbers, the 2025-26 "A" papers).
    Text left of x = 40 is the "DO NOT WRITE IN THIS AREA" margin."""
    g = EDX_GEO
    lefts = [w["x0"] for pg in pages[1:] for w in pg if 60 < w["y0"] < 800 and 40 < w["x0"] < g["x0"] and _is_text(w["t"])]
    return min([g["x0"]] + [x - 4 for x in lefts])


def _edx_lines(words: list[dict], top: float, bottom: float, x0: float | None = None) -> list[tuple[float, float, str]]:
    """(y0, y1, text) per printed line between top and bottom, inside the crop."""
    g = EDX_GEO
    x0 = g["x0"] if x0 is None else x0
    rows: list[list[dict]] = []
    for w in sorted((w for w in words if top <= w["y0"] <= bottom and x0 <= w["x0"] <= g["x1"] and _is_text(w["t"])), key=lambda w: (w["y0"], w["x0"])):
        if rows and abs(rows[-1][0]["y0"] - w["y0"]) < 3:
            rows[-1].append(w)
        else:
            rows.append([w])
    return [(min(w["y0"] for w in r), max(w["y1"] for w in r), " ".join(w["t"] for w in r)) for r in rows]


def crop_edexcel(paper: dict, course: str) -> list[dict]:
    target = out_dir(course) / paper["id"]
    target.mkdir(exist_ok=True)
    g = EDX_GEO
    with tempfile.TemporaryDirectory() as tmp:
        pages, images = _words(paper["pdf"]), _render(paper["pdf"], Path(tmp))
        starts = _question_starts(pages, g["left"])
        x0 = _edx_left(pages)
        questions = []
        for i, (n, p0, y0) in enumerate(starts):
            p_end, y_end = (starts[i + 1][1], starts[i + 1][2]) if i + 1 < len(starts) else (len(pages) - 1, g["footer"])
            pieces, all_text = [], []
            for p in range(p0, p_end + 1):
                top = y0 - 16 if p == p0 else g["header"]  # room for a tall fraction on the first line
                bottom = y_end - 6 if p == p_end else g["footer"]
                lines = _edx_lines(pages[p], top, bottom, x0)
                all_text += [t for _, _, t in lines]
                end = next((ln for ln in lines if _EDX_END.search(ln[2])), None)
                if end:
                    bottom = end[0] - 2
                    lines = [ln for ln in lines if ln[1] <= bottom + 2]
                keep = [ln for ln in lines if not _EDX_SKIP.search(ln[2]) and not _EDX_MARGIN.match(ln[2])]
                # a lone page number at the top or bottom of a page is not content
                keep = [ln for ln in keep if not re.fullmatch(r"\d{1,2}", ln[2].strip())]
                if not keep:
                    if end:
                        break
                    continue
                bottom = min(bottom, max(y1 for _, y1, _ in keep) + 10)
                if p != p0:
                    top = max(top, min(y0_ for y0_, _, _ in keep) - 14)
                im = Image.open(images[p]).convert("RGB")
                # paint out "Question N continued", total lines and margin labels that
                # still fall inside the crop (e.g. a diagram right under the header)
                skip_rows = [y0_ for y0_, _, t in lines if _EDX_SKIP.search(t) or _EDX_MARGIN.match(t)]
                draw = ImageDraw.Draw(im)
                for w in pages[p]:
                    if top - 4 <= w["y0"] <= bottom and (any(abs(w["y0"] - r) < 3 for r in skip_rows)
                                                         or (w["x0"] > 500 and _EDX_MARGIN.match(w["t"]))
                                                         or w["x0"] < x0 < w["x1"] or w["x0"] < g["x1"] < w["x1"]):  # margin text across an edge
                        draw.rectangle([int((w["x0"] - 2) * SCALE), int((w["y0"] - 2) * SCALE),
                                        int((w["x1"] + 2) * SCALE), int((w["y1"] + 2) * SCALE)], fill="white")
                piece = im.crop((int(x0 * SCALE), int(top * SCALE), int(g["x1"] * SCALE), int(bottom * SCALE)))
                ink = ImageOps.invert(piece.convert("L")).point(lambda v: 255 if v > 40 else 0).getbbox()
                if ink is not None:
                    pieces.append(piece.crop((0, max(0, ink[1] - 8), piece.width, min(piece.height, ink[3] + 8))))
                if end:
                    break
            if not pieces:
                continue
            width = max(pc.width for pc in pieces)
            sheet = Image.new("RGB", (width, sum(pc.height for pc in pieces) + 12 * (len(pieces) - 1)), "white")
            y = 0
            for pc in pieces:
                sheet.paste(pc, (0, y))
                y += pc.height + 12
            name = f"q{n}.png"
            sheet.save(target / name, optimize=True)
            joined = " ".join(all_text)
            m = re.search(r"\(Total(?: for Question \d+ is)? (\d+) marks?\)", joined)
            questions.append({"n": n, "image": f"{paper['id']}/{name}", "marks": int(m.group(1)) if m else None})
    print(f"{paper['label']}: {len(questions)} questions cropped")
    return questions


def crop_paper(paper: dict, course: str = "aa-sl") -> list[dict]:
    if paper.get("edexcel"):
        return crop_edexcel(paper, course)
    target = out_dir(course) / paper["id"]
    target.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        if paper.get("scan"):
            pages, images, geo = _scan_layout(paper["pdf"], Path(tmp), paper.get("geo"))
        else:
            pages, images, geo = _words(paper["pdf"]), _render(paper["pdf"], Path(tmp)), {**TEXT_GEO, **paper.get("geo", {})}
        starts = _scan_starts(pages, geo["left"]) if paper.get("scan") else _question_starts(pages, geo["left"])
        questions = []
        for i, (n, p0, y0) in enumerate(starts):
            p_end, y_end = (starts[i + 1][1], starts[i + 1][2]) if i + 1 < len(starts) else (len(pages) - 1, geo["footer"])
            pieces = []
            for p in range(p0, p_end + 1):
                words = pages[p]
                top = y0 - 8 if p == p0 else geo["header"]
                bottom = y_end - 8 if p == p_end else geo["footer"]
                # "Do not write (solutions) on this page" banners: crop them off;
                # a page with nothing else on it is skipped below (no ink left)
                for w in words:
                    if w["t"] == "Do" and top - 2 <= w["y0"] <= top + 40:
                        line = " ".join(v["t"] for v in words if abs(v["y0"] - w["y0"]) < 2)
                        if "not write" in line.lower():
                            top = w["y1"] + 6
                content = [w for w in words if top <= w["y0"] <= bottom and "write" not in w["t"].lower()]
                if p != p0 and not content:
                    continue
                refs = [w["y0"] for w in words if w["t"].startswith(("References", "Disclaimer")) and top < w["y0"] < bottom]
                refs += [  # the "Section B" banner between Section A and B
                    w["y0"] - 6 for w in words
                    if w["t"] == "Section" and top - 2 < w["y0"] < bottom
                    and " ".join(v["t"] for v in words if abs(v["y0"] - w["y0"]) < 2).strip() in ("Section A", "Section B")
                ]
                refs += [  # the "Please do not write on this page" notice box
                    w["y0"] - 8 for w in words
                    if w["t"] == "Please" and top < w["y0"] < bottom
                    and "write" in " ".join(v["t"] for v in words if abs(v["y0"] - w["y0"]) < 2)
                ]
                if refs:
                    bottom = min(refs) - 6  # copyright/references footer on the last page
                if bottom - top < 12:
                    continue
                im = Image.open(images[p]).convert("RGB")
                piece = im.crop((int(geo["x0"] * SCALE), int(top * SCALE), int(geo["x1"] * SCALE), int(bottom * SCALE)))
                # the empty answer box can only start below the last printed text
                # (ignoring the "(This question continues on the following page)" line)
                text_ys = [
                    w["y1"] for w in words
                    if top <= w["y0"] <= bottom and _is_text(w["t"]) and geo["x0"] + 4 <= w["x0"] <= geo["x1"] - 12
                    and "continues" not in " ".join(v["t"] for v in words if abs(v["y0"] - w["y0"]) < 2)
                ]
                # pdftotext's word boxes reach a few pt below the ink (descenders,
                # fraction denominators), sometimes past the box's top edge, so
                # the search starts a little above the last text's reported bottom
                start = max(8, int((max(text_ys) - top) * SCALE) - 10) if text_ys else 8
                box_top = _answer_box_top(piece, start, *geo.get("box", ()))
                region = [w for w in words if top <= w["y0"] <= bottom and _is_text(w["t"]) and geo["x0"] + 4 <= w["x0"] <= geo["x1"] - 12]
                # (on scans the faint box may be missed, but OCR finds no words on its dotted lines)
                if p != p0 and (box_top is not None or paper.get("scan")) and region and max(w["y0"] for w in region) - min(w["y0"] for w in region) < 4 \
                        and "continued" in " ".join(w["t"] for w in region).lower():
                    continue  # just "(Question N continued)" over an empty answer box
                region_text = " ".join(w["t"] for w in words if top <= w["y0"] <= bottom).lower()
                keeps_grid = "following axes" in region_text or "following grid" in region_text
                if box_top is not None and not keeps_grid:  # sketch questions keep their printed grid
                    piece = piece.crop((0, 0, piece.width, box_top))  # stop above the empty answer box
                # trim blank space by INK, not by text, so diagrams are kept
                ink = ImageOps.invert(piece.convert("L")).point(lambda v: 255 if v > 40 else 0).getbbox()
                if ink is None:
                    continue
                pieces.append(piece.crop((0, max(0, ink[1] - 8), piece.width, min(piece.height, ink[3] + 8))))
            width = max(pc.width for pc in pieces)
            height = sum(pc.height for pc in pieces) + 12 * (len(pieces) - 1)
            sheet = Image.new("RGB", (width, height), "white")
            y = 0
            for pc in pieces:
                sheet.paste(pc, (0, y))
                y += pc.height + 12
            name = f"q{n}.png"
            sheet.save(target / name, optimize=True)
            # tolerant of OCR on scans: "mark 51" for "mark: 5]", "I" for 1, ...
            head = _page_text_between(pages[p0], y0 - 2, y0 + 20).replace(" ]", "]")
            marks = re.search(r"Maximum\s*marks?\s*[:;.,]?\s*([0-9OoIlS]{1,2})", head)
            value = None
            if marks:
                value = int(marks.group(1).translate(str.maketrans("OoIlS", "00115")))
                if paper["paper"] == 1 and value >= 10 and value % 10 == 1:
                    value //= 10  # Paper 1 questions are worth < 10: OCR read "5]" as "51"
            questions.append({"n": n, "image": f"{paper['id']}/{name}", "marks": value})
    print(f"{paper['label']}: {len(questions)} questions cropped")
    return questions


def _ms_starts(pages: list[list[dict]], left: float, fmt: str) -> list[tuple[int, int, float]]:
    # the marking instructions at the front also number points 1., 2., ...:
    # the questions start at the LAST page with a "1." at the margin
    ones = [p for p, words in enumerate(pages) for w in words if w["x0"] < left and w["t"] == fmt.format(1)]
    if not ones:
        return []
    first = max(ones)
    return [(n, p + first, y) for n, p, y in _question_starts(pages[first:], left, fmt)]


def markscheme_text(paper: dict, expected: int | None = None) -> dict[int, str]:
    """Question number -> its markscheme text (the pages it spans).
    Markschemes number questions differently ("1." at the margin, "1." set in
    a little, or "Q1."): the first layout that finds `expected` questions
    (else the one finding the most) is used."""
    if paper["ms"] is None:
        return {}
    pages = _words(paper["ms"])
    if paper.get("edexcel"):
        return _edexcel_ms(paper, pages, expected)
    tries = [_ms_starts(pages, left, fmt) for left, fmt in ((55, "{}."), (80, "{}."), (80, "Q{}."))]
    starts = next((s for s in tries if expected and len(s) == expected), max(tries, key=len))
    out = {}
    for i, (n, p0, _) in enumerate(starts):
        p1 = starts[i + 1][1] if i + 1 < len(starts) else len(pages) - 1
        text = subprocess.run(
            ["pdftotext", "-layout", "-f", str(p0 + 1), "-l", str(p1 + 1), str(paper["ms"]), "-"],
            check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
        ).stdout
        out[n] = re.sub(r"[\uE000-\uF8FF]+", "", text)
    return out


def _edexcel_ms(paper: dict, pages: list[list[dict]], expected: int | None = None) -> dict[int, str]:
    """Edexcel markschemes are tables: the question label ("1", "1.", "3.(a)",
    "2(i)(a)") is the first word of a row in the left-hand column. The general
    marking guidance at the front numbers its points "1.", "2." too, so the
    search starts at the first page whose header row says Question/Scheme/Marks.
    Each question gets its pages up to and including the next question's first page."""
    first = next((p for p, ws in enumerate(pages)
                  if {"Question", "Scheme", "Marks"} <= {w["t"].strip(":") for w in ws if w["y0"] < 160}), 0)
    expected = expected or 12
    # clear labels ("3.", "3(a)", "3.(i)") in the left column, in order
    found: dict[int, int] = {}
    p_from = first
    for n in range(1, expected + 1):
        for p in range(p_from, len(pages)):
            if any(w["x0"] < 84 and re.fullmatch(rf"{n}(\.|\.?\(\w+\).*|[a-e]i{{0,3}}v?|i{{1,3}}v?)", w["t"].strip()) for w in pages[p]):
                found[n] = p_from = p
                break
    # second pass for questions labelled with a bare number ("3"): the first
    # row whose LEFTMOST word is that number, between the neighbouring labels
    for n in range(1, expected + 1):
        if n in found:
            continue
        lo = max((found[k] for k in found if k < n), default=first)
        hi = min((found[k] for k in found if k > n), default=len(pages) - 1)
        for p in range(lo + (1 if n - 1 in found else 0), hi + 1):
            rows = {}
            for w in pages[p]:
                rows.setdefault(round(w["y0"] / 3), []).append(w)
            if any(min(r, key=lambda v: v["x0"])["t"].strip() == str(n) and min(v["x0"] for v in r) < 84 and len(r) > 1 for r in rows.values()):
                found[n] = p
                break
    # a bare "8" is ambiguous (working numbers sit in that column too): a
    # question with no clear label gets the pages between its neighbours
    out = {}
    for n in range(1, expected + 1):
        prev = max((found[k] for k in found if k < n), default=first)
        p0 = found.get(n, prev)
        p1 = min((found[k] for k in found if k > n), default=len(pages) - 1)
        text = subprocess.run(
            ["pdftotext", "-layout", "-f", str(p0 + 1), "-l", str(p1 + 1), str(paper["ms"]), "-"],
            check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
        ).stdout
        out[n] = re.sub(r"[-]+", "", text)
    return out


# ------------------------------------------------------------------ solving

_SYSTEM = """You are Logic, an expert {name} examiner and tutor.
You are given ONE past-paper question (as an image) and the official markscheme pages that contain
its marking (they may also show neighbouring questions: use only the requested question number).

Write a clear MODEL ANSWER a strong student would write in the exam: every part, step by step,
with the method and working the markscheme rewards (method before answers), GDC steps stated in
words where the markscheme expects technology ({gdc}), and final answers EXACTLY
consistent with the markscheme (same values; 3 significant figures unless exact or otherwise stated).
Keep each step short: one line of working or one short sentence, no padding.
Also classify the question by {short} {topic_kind}: {topic_list} (the one it mainly tests).

Write maths in LaTeX inside $...$. Respond ONLY with one JSON object:
{{"topic": {topic_range}, "subtopic": "short name, e.g. 'Binomial distribution'",
 "parts": [{{"label": "(a)", "marks": 2, "steps": ["...", "..."], "answer": "final answer"}}]}}
Use "parts" in the question's own order (a single entry with label "" if it has no parts; nested
parts like (b)(i) get labels "(b)(i)")."""


def system_prompt(course: str, paper_no: int = 2) -> str:
    c = COURSES[course]
    topics = course_topics(course)
    fmt = {
        "name": c["name"], "short": c["short"],
        "topic_kind": "textbook chapter" if "topics" in c else "syllabus topic",
        "topic_list": ", ".join(f"{k} {v}" for k, v in topics.items()),
        "topic_range": f"{min(topics)}-{max(topics)}",
    }
    if course == "aa-sl" and paper_no == 1:
        # AA SL Paper 1 is non-calculator: every step must be done by hand.
        gdc = (
            "AA SL Paper 1 does NOT allow a calculator: never use or mention a GDC, do all arithmetic, "
            "exact values and algebra by hand, and leave answers exact unless the question says otherwise"
        )
        return _SYSTEM.format(gdc=gdc, **fmt)
    gdc = {
        "aa-sl": "Paper 2 allows a GDC",
        "ai-sl": "both AI SL papers allow a GDC",
        "ai-hl": "all three AI HL papers allow a GDC; Paper 3 is two long extended investigations, "
        "so answer every part in order and carry earlier results forward as the markscheme does",
        "ial-p1": "a scientific calculator is allowed, but where the question says 'solutions relying on calculator "
        "technology are not acceptable' or 'show all stages of your working', show every algebraic step by hand. "
        "Use the Edexcel markscheme's method marks (M1, A1, B1, dM1) as your guide to which steps to show, and keep "
        "exact forms (surds, fractions, multiples of pi) where the markscheme does",
    }[course]
    return _SYSTEM.format(gdc=gdc, **fmt)


async def _cli_complete(system: str, prompt: str, image: Path) -> str:
    """One call through the Claude Code CLI (`claude -p`), so it runs on the
    user's Claude subscription instead of the API key. ANTHROPIC_API_KEY is
    dropped from its environment, otherwise the CLI would bill that key."""
    exe = shutil.which("claude")
    if not exe:
        raise RuntimeError("Claude Code CLI ('claude') not found on PATH")
    env = {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN")}
    text = (
        f"{system}\n\n---\n\nFirst use the Read tool on the question image: {image.name}\n"
        "Do not use any other tool. Then reply with the JSON object only.\n\n" + prompt
    )
    proc = await asyncio.create_subprocess_exec(
        exe, "-p", "--model", "sonnet", "--output-format", "json", "--allowedTools", "Read",
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        cwd=str(image.parent), env=env,
    )
    out, err = await asyncio.wait_for(proc.communicate(text.encode("utf-8")), timeout=900)
    try:
        reply = json.loads(out.decode("utf-8", "replace"))
    except ValueError:
        raise RuntimeError(f"claude CLI: {(err or out).decode('utf-8', 'replace')[:300]}") from None
    if reply.get("is_error"):
        raise RuntimeError(f"claude CLI: {str(reply.get('result'))[:300]}")
    return reply.get("result", "")


async def solve_question(paper: dict, q: dict, ms: str, course: str = "aa-sl", cli: bool = False) -> dict:
    provider = None if cli else get_llm_provider(AgentRole.VISION)
    data = base64.b64encode((out_dir(course) / q["image"]).read_bytes()).decode()
    prompt = f"Question {q['n']} of {paper['label']} ({COURSES[course]['name']}).\n\n"
    if ms:
        # a Paper 3 question's markscheme runs to ~13k characters: keep all of it
        prompt += f"MARKSCHEME PAGES (use only question {q['n']}):\n{ms[-30000:] if paper.get('edexcel') else ms[:12000 if paper['paper'] < 3 else 30000]}"
    else:
        prompt += (
            "NO MARKSCHEME is available for this paper. Solve it yourself, carefully, the way the official "
            "markscheme would,and check every numerical answer by an independent method before giving it."
        )
    for attempt in range(2):
        if cli:
            raw = await _cli_complete(system_prompt(course, paper["paper"]), prompt, out_dir(course) / q["image"])
        else:
                raw = await provider.complete_vision(system_prompt(course, paper["paper"]), prompt, [ImagePayload(base64_data=data, media_type="image/png")], max_tokens=16000)
        try:
            result = extract_json_object(raw)
            break
        except ValueError:
            if attempt == 1:
                raise
    topic = int(result.get("topic") or 0)
    q = {k: v for k, v in q.items() if k != "topic_guess"}
    return {**q, "topic": topic if topic in course_topics(course) else None, "subtopic": result.get("subtopic", ""), "parts": result.get("parts", [])}


async def solve_all(course: str = "aa-sl", concurrency: int = 3, only: str | None = None, limit: int | None = None, cli: bool = False, first_topic: int | None = None, keys: set[str] | None = None) -> None:
    """Solves every unsolved question (already-solved ones are skipped, so a
    rerun only pays for what failed). `only` restricts to one paper id,
    `keys` to a chosen set of "<paper id>/<n>" questions, and `limit` caps
    how many calls this run makes (for a cheap trial)."""
    index_path = out_dir(course) / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    sem = asyncio.Semaphore(concurrency)

    async def one(paper: dict, entry: dict, i: int, ms: dict[int, str]) -> None:
        q = entry["questions"][i]
        async with sem:
            try:
                entry["questions"][i] = await solve_question(paper, q, ms.get(q["n"], ""), course, cli)
                print(f"  solved {entry['label']} Q{q['n']} -> topic {entry['questions'][i]['topic']}", flush=True)
            except Exception as exc:  # noqa: BLE001 - keep going, rerun to retry
                print(f"  FAILED {entry['label']} Q{q['n']}: {exc}", flush=True)
        index_path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")

    tasks = []
    for paper in COURSES[course]["papers"]:
        if only and paper["id"] != only:
            continue
        entry = next(e for e in index["papers"] if e["id"] == paper["id"])
        todo = [
            i for i, q in enumerate(entry["questions"])
            if not q.get("parts") and (keys is None or f"{paper['id']}/{q['n']}" in keys)
        ]
        if limit is not None:
            todo = todo[: max(0, limit - len(tasks))]
        if not todo:
            continue
        ms = markscheme_text(paper, len(entry["questions"]))
        tasks += [(entry["questions"][i].get("topic") != first_topic, len(tasks) + k, one(paper, entry, i, ms)) for k, i in enumerate(todo)]
    # `first_topic`: those questions (by their current tag) go first; the semaphore
    # is taken in the order the tasks start
    tasks.sort(key=lambda t: t[:2])
    print(f"{len(tasks)} questions to solve" + (f", topic {first_topic} first ({sum(not t[0] for t in tasks)})" if first_topic else ""), flush=True)
    await asyncio.gather(*(t[2] for t in tasks))


def crop_all(course: str = "aa-sl") -> None:
    """Re-crops the images; answers already written (topic/parts) are kept,
    so re-cropping never costs another AI call."""
    path = out_dir(course) / "index.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"papers": []}
    solved = {
        (p["id"], q["n"]): {k: q[k] for k in ("topic", "subtopic", "parts") if k in q}
        for p in old["papers"] for q in p["questions"]
    }
    index = {"papers": []}
    for paper in COURSES[course]["papers"]:
        questions = [{**q, **solved.get((paper["id"], q["n"]), {})} for q in crop_paper(paper, course)]
        index["papers"].append({"id": paper["id"], "label": paper["label"], "paper": paper["paper"], "questions": questions})
    path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")


# Free (no AI) topic tagging by keywords, so the topic sets work before the
# model answers are written. Logic's own tag replaces it when it solves.
_TOPIC_WORDS = {
    1: r"standard form|a ?[x×] ?10|arithmetic sequence|geometric sequence|common (difference|ratio)|\bu_?n\b|\bsum of the first|compound|interest|annual|loan|invest|depreciat|inflation|repay|instal?ments|\bTVM\b|logarithm|\blog\b|percentage error|approximat|significant figures|decimal places|simultaneous|\bterm\b|\$|euro|price|\bcost",
    2: r"\bmodel\b|function|domain|range|inverse|asymptote|exponential|quadratic|cubic|sinusoidal|amplitude|period|vertex|axis of symmetry|intercept|equation of the (straight )?line|perpendicular|gradient of (the )?line|\bf ?\(x\)|composite|piecewise|varies|y ?= ?m ?x",
    3: r"sine rule|cosine rule|bearing|elevation|depression|triangle|angle|\bcone\b|sphere|cylinder|prism|pyramid|hemisphere|volume|surface area|voronoi|perpendicular bisector|\barc\b|sector|radian|circle|radius|diameter|distance between|midpoint|coordinates|cuboid|\b(sin|cos|tan)\b|\btan ?θ|triangular|polygon|shortest path|graph theory",
    4: r"\bmean\b|median|quartile|box ?(and whisker|plot)|histogram|standard deviation|variance|correlation|regression|spearman|pearson|probabilit|venn|tree diagram|binomial|normal(ly)? distribut|chi|χ|expected (value|frequenc)|hypothesis|\bH_?0\b|p-value|significance level|t-test|\bsample|frequenc|outlier|at random|surveyed|cumulative|\bP ?\(|independent events|\bmode\b|\bIQR\b|lower quartile|upper quartile|grouped data",
    5: r"derivative|differentiat|d ?y ?/ ?d ?x|f ?['′] ?\(x\)|integra|∫|trapez|area under|tangent|normal to|stationary|maximum|minimum|increasing|decreasing|rate of change|optimi[sz]",
}


def _question_texts(paper: dict) -> dict[int, str]:
    with tempfile.TemporaryDirectory() as tmp:
        if paper.get("scan"):
            pages, _, geo = _scan_layout(paper["pdf"], Path(tmp), paper.get("geo"))
        else:
            pages, geo = _words(paper["pdf"]), {**TEXT_GEO, **paper.get("geo", {})}
    starts = _scan_starts(pages, geo["left"]) if paper.get("scan") else _question_starts(pages, geo["left"])
    texts = {}
    for i, (n, p0, y0) in enumerate(starts):
        p_end, y_end = (starts[i + 1][1], starts[i + 1][2]) if i + 1 < len(starts) else (len(pages) - 1, geo["footer"])
        texts[n] = " ".join(
            _page_text_between(pages[p], y0 if p == p0 else geo["header"], y_end - 1 if p == p_end else geo["footer"])
            for p in range(p0, p_end + 1)
        )
    return texts


def guess_topic(question: str, markscheme: str = "") -> int:
    question = re.sub(r"Maximum\s*mark", "", question, flags=re.I)
    score = {t: 2 * len(re.findall(rx, question, re.I)) + len(re.findall(rx, markscheme, re.I)) for t, rx in _TOPIC_WORDS.items()}
    return max(score, key=lambda t: (score[t], -t))


def tag_topics(course: str = "aa-sl") -> None:
    """Fills `topic` (with "topic_guess": true) on questions with no topic from
    Logic; earlier guesses are redone."""
    path = out_dir(course) / "index.json"
    index = json.loads(path.read_text(encoding="utf-8"))
    for paper in COURSES[course]["papers"]:
        entry = next(e for e in index["papers"] if e["id"] == paper["id"])
        todo = [q for q in entry["questions"] if not q.get("topic") or q.get("topic_guess")]
        if not todo:
            continue
        texts = _question_texts(paper)
        ms = markscheme_text(paper, len(entry["questions"])) if paper["ms"] else {}
        for q in todo:
            q["topic"], q["topic_guess"] = guess_topic(texts.get(q["n"], ""), ms.get(q["n"], "")), True
        print(f"  {entry['label']}: " + " ".join(f"Q{q['n']}={q['topic']}" for q in todo), flush=True)
    path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--course", default="aa-sl", choices=list(COURSES))
    parser.add_argument("--crop", action="store_true")
    parser.add_argument("--solve", action="store_true")
    parser.add_argument("--cli", action="store_true", help="solve through the Claude Code CLI (your subscription) instead of the API key")
    parser.add_argument("--first-topic", type=int, help="solve this topic's questions first")
    parser.add_argument("--tag", action="store_true", help="free keyword topic tags for untagged questions")
    parser.add_argument("--only", help="solve just this paper id")
    parser.add_argument("--limit", type=int, help="solve at most this many questions this run")
    parser.add_argument("--keys", help='solve only these questions: a JSON file listing "<paper id>/<n>" keys')
    args = parser.parse_args()
    if args.crop:
        crop_all(args.course)
    if args.tag:
        tag_topics(args.course)
    if args.solve:
        keys = set(json.loads(Path(args.keys).read_text(encoding="utf-8-sig"))) if args.keys else None
        asyncio.run(solve_all(args.course, only=args.only, limit=args.limit, cli=args.cli, first_topic=args.first_topic, keys=keys))
