from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import get_settings

settings = get_settings()

# Hosted Postgres (Neon / Vercel) hands out "postgres://" URLs, which
# SQLAlchemy 2 no longer accepts — normalise to "postgresql://".
_url = settings.database_url
if _url.startswith("postgres://"):
    _url = "postgresql://" + _url[len("postgres://"):]
_connect_args = {"check_same_thread": False} if _url.startswith("sqlite") else {}
engine = create_engine(_url, pool_pre_ping=True, connect_args=_connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
