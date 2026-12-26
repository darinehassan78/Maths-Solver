"""Run once (or on startup in development) to provision the database:
creates all ORM tables, and — only when running against Postgres — enables
the pgvector extension for forward-compatibility (unused by the current
Python-side similarity search, but harmless to have available).

    python -m app.db.init_db
"""
from sqlalchemy import inspect, text

from app.db.models import Base
from app.db.session import engine


def init_db() -> None:
    if engine.dialect.name == "postgresql":
        with engine.begin() as conn:
            conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.create_all(bind=engine)
    ensure_columns()


# Columns added after a table already existed in production: create_all never
# alters existing tables, so add them here (safe to run on every start).
_ADDED_COLUMNS = {"users": {"solves_used": "INTEGER DEFAULT 0"}}


def ensure_columns() -> None:
    insp = inspect(engine)
    tables = set(insp.get_table_names())
    with engine.begin() as conn:
        for table, cols in _ADDED_COLUMNS.items():
            if table not in tables:
                continue
            have = {c["name"] for c in insp.get_columns(table)}
            for name, ddl in cols.items():
                if name not in have:
                    conn.execute(text(f"ALTER TABLE {table} ADD COLUMN {name} {ddl}"))


if __name__ == "__main__":
    init_db()
    print(f"Database initialised ({engine.dialect.name}): tables created.")
