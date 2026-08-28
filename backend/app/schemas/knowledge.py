from pydantic import BaseModel


class ResearchIngestRequest(BaseModel):
    query: str
    curriculum: str | None = None
    topic: str | None = None


class IngestedNote(BaseModel):
    topic: str
    subtopic: str = ""
    curriculum: str = ""
    level: str = ""
    rule_or_method: str
    worked_explanation: str
    source_url: str
    source_title: str
    confidence: float = 0.7


class ResearchIngestResponse(BaseModel):
    notes_ingested: list[IngestedNote]
    notes_rejected: list[dict] = []


class KnowledgeSearchResult(BaseModel):
    topic: str
    subtopic: str
    curriculum: str
    level: str
    rule_or_method: str
    worked_explanation: str
    source_url: str
    source_title: str
    confidence: float
    similarity: float
