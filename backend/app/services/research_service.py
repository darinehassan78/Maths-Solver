from sqlalchemy.orm import Session

from app.agents.research_agent import research_topic
from app.config import get_settings
from app.knowledge.vector_store import retrieve_relevant_knowledge, store_knowledge_note


async def get_knowledge_context(
    db: Session,
    question_text: str,
    curriculum: str,
    topic: str | None,
) -> list[dict]:
    """Retrieves relevant stored knowledge for a question. If retrieval comes
    up empty/thin (below similarity threshold), triggers the research agent
    to fill the gap live, stores what it finds, then retrieves again — this
    is the "retrieve -> research on demand -> retrieve" loop from spec
    section 11.
    """
    settings = get_settings()
    results = await retrieve_relevant_knowledge(
        db,
        question_text,
        curriculum=curriculum,
        topic=topic,
        top_k=settings.knowledge_retrieval_top_k,
        min_similarity=settings.knowledge_min_similarity,
    )
    if results:
        return results

    accepted_notes, _rejected = await research_topic(question_text, curriculum, topic)
    for note in accepted_notes:
        await store_knowledge_note(db, note)

    if not accepted_notes:
        return []

    return await retrieve_relevant_knowledge(
        db,
        question_text,
        curriculum=curriculum,
        topic=topic,
        top_k=settings.knowledge_retrieval_top_k,
        min_similarity=0.0,  # freshly-ingested notes: accept even a modest match
    )
