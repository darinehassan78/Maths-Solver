from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.agents.research_agent import research_topic
from app.db.session import get_db
from app.knowledge.vector_store import retrieve_relevant_knowledge, store_knowledge_note
from app.schemas.knowledge import IngestedNote, KnowledgeSearchResult, ResearchIngestRequest, ResearchIngestResponse

router = APIRouter(prefix="/api/research", tags=["research"])


@router.post("/ingest", response_model=ResearchIngestResponse)
async def ingest(request: ResearchIngestRequest, db: Session = Depends(get_db)):
    """Manually trigger the research agent for a topic (e.g. to pre-populate
    the knowledge base) rather than waiting for a student question to
    trigger it on demand.
    """
    accepted, rejected = await research_topic(request.query, request.curriculum, request.topic)
    stored = []
    for note in accepted:
        chunk = await store_knowledge_note(db, note)
        stored.append(
            IngestedNote(
                topic=chunk.topic,
                subtopic=chunk.subtopic,
                curriculum=chunk.curriculum,
                level=chunk.level,
                rule_or_method=chunk.rule_or_method,
                worked_explanation=chunk.worked_explanation,
                source_url=chunk.source_url,
                source_title=chunk.source_title,
                confidence=chunk.confidence,
            )
        )
    return ResearchIngestResponse(notes_ingested=stored, notes_rejected=rejected)


@router.get("/knowledge", response_model=list[KnowledgeSearchResult])
async def search_knowledge(
    query: str = Query(...),
    curriculum: str | None = None,
    topic: str | None = None,
    top_k: int = 10,
    db: Session = Depends(get_db),
):
    results = await retrieve_relevant_knowledge(
        db, query, curriculum=curriculum, topic=topic, top_k=top_k, min_similarity=0.0
    )
    return [KnowledgeSearchResult(**r) for r in results]
