import datetime
import uuid

from sqlalchemy import JSON, DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


def _uuid() -> str:
    return str(uuid.uuid4())


class KnowledgeChunk(Base):
    """A single stored, structured note produced by the research agent.
    Schema mirrors spec section 5: every fact carries its provenance and a
    confidence rating so retrieval can be filtered and explanations can cite
    sources.
    """

    __tablename__ = "knowledge_chunks"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    topic: Mapped[str] = mapped_column(String, index=True)
    subtopic: Mapped[str] = mapped_column(String, default="")
    curriculum: Mapped[str] = mapped_column(String, index=True)
    level: Mapped[str] = mapped_column(String, default="")
    rule_or_method: Mapped[str] = mapped_column(Text)
    worked_explanation: Mapped[str] = mapped_column(Text)
    source_url: Mapped[str] = mapped_column(String)
    source_title: Mapped[str] = mapped_column(String)
    date_accessed: Mapped[datetime.date] = mapped_column(DateTime, default=datetime.datetime.utcnow)
    confidence: Mapped[float] = mapped_column(Float, default=0.7)
    # Stored as JSON (portable across SQLite and Postgres, no extension
    # required) rather than a native vector column; similarity search is
    # done in Python in app/knowledge/vector_store.py. Fine at the scale of
    # a curated tutoring knowledge base (hundreds-to-low-thousands of
    # notes) — swap for pgvector + a SQL-side ORDER BY distance if this
    # ever needs to scale past that.
    embedding: Mapped[list[float]] = mapped_column(JSON)

    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)


class Question(Base):
    __tablename__ = "questions"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    student_id: Mapped[str] = mapped_column(String, nullable=True)
    raw_text: Mapped[str] = mapped_column(Text)
    curriculum: Mapped[str] = mapped_column(String)
    level: Mapped[str] = mapped_column(String, default="")
    topic: Mapped[str] = mapped_column(String, default="")
    teaching_mode: Mapped[str] = mapped_column(String)
    source: Mapped[str] = mapped_column(String, default="text")  # text | image
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    solutions: Mapped[list["Solution"]] = relationship(back_populates="question")


class Solution(Base):
    __tablename__ = "solutions"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    question_id: Mapped[str] = mapped_column(ForeignKey("questions.id"))
    solution_json: Mapped[str] = mapped_column(Text)  # serialized SolveResponse
    was_revised: Mapped[bool] = mapped_column(default=False)
    verification_json: Mapped[str] = mapped_column(Text, default="{}")
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)

    question: Mapped["Question"] = relationship(back_populates="solutions")
