"""Vercel Python Functions entrypoint. Vercel's runtime looks for a
module-level `app` object implementing ASGI in api/*.py and wraps it
automatically — this just re-exports the real FastAPI app (app/main.py) so
there's exactly one app definition, not a second copy to keep in sync.
See backend/vercel.json for the rewrite that sends every path here.
"""
from app.main import app  # noqa: F401
