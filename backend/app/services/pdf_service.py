import asyncio
import base64
import logging
from io import BytesIO

import pypdf
import pypdfium2 as pdfium

from app.agents.prompts import PDF_PAGE_VISION_PROMPT, PDF_SPLIT_SYSTEM_PROMPT
from app.providers.base import ImagePayload
from app.providers.factory import AgentRole, get_llm_provider
from app.schemas.solve import PdfInput
from app.utils.json_utils import extract_json_object

logger = logging.getLogger(__name__)

# Worksheets can run long; cap both the text sent to the splitting LLM call
# (prompt-size/cost) and the number of questions solved per upload (each one
# is a full solve pipeline run — several sequential LLM calls against a
# free-tier quota, see project memory on the Gemini flash-lite rate limit).
_MAX_CHARS = 40_000
MAX_QUESTIONS_PER_PDF = 15
MAX_PAGES = 20

# Below this many alphanumeric characters, treat a page's extracted text as
# unusable rather than "the page happens to be short" — real worksheet pages
# carry far more than this. Seen in practice: PDFs put through a third-party
# "compress" tool that strips/corrupts the font's ToUnicode map render fine
# visually (and OCR/vision reads them fine) but yield only a few whitespace
# characters from pypdf — not an edge case, a common real-world PDF shape.
_MIN_ALNUM_CHARS_PER_PAGE = 25

# Pages needing OCR (and, separately, questions being solved) run concurrently
# up to this many at once rather than one-at-a-time — a 15-20 page/question
# PDF running fully sequential is what made a batch take 10+ minutes. Bounded
# rather than unbounded so one upload doesn't burst the whole free-tier
# quota; still a large win since each of these calls is dominated by network
# latency, not local CPU.
_VISION_CONCURRENCY = 5


def _needs_vision_fallback(page_text: str) -> bool:
    return sum(1 for ch in page_text if ch.isalnum()) < _MIN_ALNUM_CHARS_PER_PAGE


async def _transcribe_page_via_vision(pdf_bytes: bytes, page_index: int) -> str:
    doc = pdfium.PdfDocument(pdf_bytes)
    try:
        page = doc[page_index]
        bitmap = page.render(scale=2.0)
        image = bitmap.to_pil()
    finally:
        doc.close()

    buf = BytesIO()
    image.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")

    provider = get_llm_provider(AgentRole.VISION)
    text = await provider.complete_vision(
        system=PDF_PAGE_VISION_PROMPT,
        user_prompt=f"Transcribe page {page_index + 1} of this document.",
        images=[ImagePayload(base64_data=b64, media_type="image/png")],
        max_tokens=2048,
    )
    return text.strip()


async def extract_text_from_pdf(pdf: PdfInput) -> str:
    """Pulls text out of every page, preferring pypdf's cheap embedded-text
    extraction and only falling back to rendering + vision transcription for
    pages where that yields effectively nothing (see `_needs_vision_fallback`
    docstring) — most born-digital worksheet PDFs never touch the vision
    path at all.
    """
    raw = base64.b64decode(pdf.base64_data)
    reader = pypdf.PdfReader(BytesIO(raw))
    if reader.is_encrypted:
        try:
            reader.decrypt("")
        except Exception as exc:
            raise ValueError("This PDF is password-protected — please upload an unlocked copy.") from exc

    if len(reader.pages) > MAX_PAGES:
        raise ValueError(f"That PDF has {len(reader.pages)} pages — please upload {MAX_PAGES} pages or fewer at a time.")

    page_texts = [page.extract_text() or "" for page in reader.pages]

    fallback_indices = [i for i, t in enumerate(page_texts) if _needs_vision_fallback(t)]
    if fallback_indices:
        semaphore = asyncio.Semaphore(_VISION_CONCURRENCY)

        async def _transcribe_bounded(i: int) -> tuple[int, str]:
            async with semaphore:
                try:
                    return i, await _transcribe_page_via_vision(raw, i)
                except Exception as exc:  # noqa: BLE001 - one page's failure (quota, transient
                    # network error) shouldn't sink the whole upload when other pages may still
                    # have usable text; mirrors research_agent's "degrade, don't propagate" pattern.
                    logger.warning("Vision transcription failed for page %d (%s): %s", i + 1, type(exc).__name__, exc)
                    return i, ""

        for i, text in await asyncio.gather(*(_transcribe_bounded(i) for i in fallback_indices)):
            page_texts[i] = text

    text = "\n\n".join(t for t in page_texts if t.strip()).strip()
    if not text:
        raise ValueError(
            "Couldn't find any readable content in that PDF — if it's a scanned worksheet, "
            "try uploading a photo/screenshot of each question instead."
        )
    return text[:_MAX_CHARS]


async def split_into_questions(pdf_text: str) -> tuple[list[str], int]:
    """Returns (questions, total_found_before_cap) — callers that only show
    the capped list should still surface the true total, or a worksheet with
    more maths questions than the cap silently drops the tail with no
    indication anything was skipped.
    """
    provider = get_llm_provider(AgentRole.SOLVER)
    # A worksheet can legitimately contain dozens of questions (some with
    # markdown tables) that all have to fit in one JSON response — 4096
    # tokens (fine for every other single-answer JSON call in this codebase)
    # truncated mid-string on a 34-question real-world document, producing
    # an "Unterminated string" parse failure. This is the one call whose
    # output size scales with document length rather than being ~fixed.
    try:
        raw = await provider.complete(system=PDF_SPLIT_SYSTEM_PROMPT, user_prompt=pdf_text, max_tokens=8192)
        data = extract_json_object(raw)
    except ValueError:
        raise
    except Exception as exc:  # noqa: BLE001 - a raw provider/network exception (quota,
        # transient error) here would otherwise 500 the whole batch instead of surfacing a
        # clean, actionable message — same "degrade to a clear error" approach used for the
        # per-page vision fallback above.
        logger.warning("PDF question-splitting call failed (%s): %s", type(exc).__name__, exc)
        raise ValueError(
            "The AI provider is temporarily unavailable or rate-limited — please wait a moment and try again."
        ) from exc
    questions = [q.strip() for q in data.get("questions", []) if q and q.strip()]
    if not questions:
        raise ValueError("No maths questions were found in that PDF.")
    return questions[:MAX_QUESTIONS_PER_PDF], len(questions)
