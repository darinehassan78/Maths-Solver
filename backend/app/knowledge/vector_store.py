import datetime
import math

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import KnowledgeChunk
from app.providers.embeddings import get_embedding_provider


async def store_knowledge_note(db: Session, note: dict) -> KnowledgeChunk:
    """`note` must contain: topic, subtopic, curriculum, level, rule_or_method,
    worked_explanation, source_url, source_title, confidence.
    """
    embedder = get_embedding_provider()
    [embedding] = await embedder.embed([f"{note['rule_or_method']}\n{note['worked_explanation']}"])

    chunk = KnowledgeChunk(
        topic=note["topic"],
        subtopic=note.get("subtopic", ""),
        curriculum=note.get("curriculum", ""),
        level=note.get("level", ""),
        rule_or_method=note["rule_or_method"],
        worked_explanation=note["worked_explanation"],
        source_url=note["source_url"],
        source_title=note["source_title"],
        date_accessed=datetime.datetime.utcnow(),
        confidence=note.get("confidence", 0.7),
        embedding=list(embedding),
    )
    db.add(chunk)
    db.commit()
    db.refresh(chunk)
    return chunk


def _cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


async def retrieve_relevant_knowledge(
    db: Session,
    query: str,
    *,
    curriculum: str | None = None,
    topic: str | None = None,
    top_k: int = 5,
    min_similarity: float = 0.72,
) -> list[dict]:
    """Similarity search over stored knowledge notes, optionally filtered by
    curriculum/topic. Computed in Python (see KnowledgeChunk.embedding
    docstring for why) rather than a SQL vector operator — fine at this
    scale, and keeps the app runnable with zero extra database extensions.
    Returns plain dicts with a `similarity` score in [0, 1].
    """
    embedder = get_embedding_provider()
    [query_embedding] = await embedder.embed([query])

    stmt = select(KnowledgeChunk)
    if curriculum:
        stmt = stmt.where(KnowledgeChunk.curriculum == curriculum)
    if topic:
        stmt = stmt.where(KnowledgeChunk.topic == topic)

    chunks = db.execute(stmt).scalars().all()

    scored = [
        {
            "id": chunk.id,
            "topic": chunk.topic,
            "subtopic": chunk.subtopic,
            "curriculum": chunk.curriculum,
            "level": chunk.level,
            "rule_or_method": chunk.rule_or_method,
            "worked_explanation": chunk.worked_explanation,
            "source_url": chunk.source_url,
            "source_title": chunk.source_title,
            "confidence": chunk.confidence,
            "similarity": _cosine_similarity(query_embedding, chunk.embedding),
        }
        for chunk in chunks
    ]
    scored = [s for s in scored if s["similarity"] >= min_similarity]
    scored.sort(key=lambda s: s["similarity"], reverse=True)
    return scored[:top_k]
