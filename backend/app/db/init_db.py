"""Run once (or on startup in development) to provision the database:
creates all ORM tables, and — only when running against Postgres — enables
the pgvector extension for forward-compatibility (unused by the current
Python-side similarity search, but harmless to have available).

    python -m app.db.init_db
"""
from sqlalchemy import text

from app.db.models import Base
from app.db.session import engine


def init_db() -> None:
    if engine.dialect.name == "postgresql":
        with engine.begin() as conn:
            conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print(f"Database initialised ({engine.dialect.name}): tables created.")
