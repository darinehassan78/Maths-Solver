import logging
import sys
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

logger = logging.getLogger("app")

from app.api.routes import (
    admin,
    assessments,
    auth,
    billing,
    chapter_reviews,
    health,
    meta,
    notes,
    past_papers,
    research,
    settings as settings_routes,
    solve,
    tutor,
    upload,
)
from app.config import get_settings

settings = get_settings()

try:  # create missing tables (e.g. a fresh hosted database) and add new columns
    from app.db.init_db import init_db

    init_db()
except Exception:  # noqa: BLE001 - never block startup on this
    logging.getLogger(__name__).exception("init_db failed")

app = FastAPI(
    title="AI Maths Tutor API",
    description=(
        "Home to two named agents: Logic, who solves, explains, and verifies "
        "secondary-school and IB mathematics questions, and Newton, who generates "
        "verified, visually-designed revision notes. Also hosts Assessments & "
        "Revision, a separate curriculum-aligned question bank and generator, and "
        "Ada, the AI Maths Tutor — a conversational teaching layer built on top of "
        "Logic and Newton's already-verified output."
    ),
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Starlette's own error handling sits OUTSIDE the CORSMiddleware added
    above, so an unhandled exception's default 500 response never gets CORS
    headers — the browser then reports a plain "Failed to fetch" instead of
    a readable error, on any origin, for any endpoint that hits a real bug.
    Registering a handler here runs it through the normal routing/middleware
    stack instead of Starlette's raw crash page — but on Vercel specifically,
    responses with a 5xx status still arrive at the browser missing the CORS
    header even so (observed directly: 200s get it, the exact same request
    made to return a 500 doesn't — a platform/edge quirk, not something
    fixable from the middleware side). So this sets it directly as a
    belt-and-suspenders fix, rather than trusting CORSMiddleware to see this
    response at all. Logs the real exception server-side (Vercel/uvicorn
    logs) but returns a generic message — never leak internals like a DB
    connection string in the body.
    """
    logger.exception("Unhandled exception on %s %s", request.method, request.url.path)
    response = JSONResponse(status_code=500, content={"detail": "Internal server error."})
    origin = request.headers.get("origin")
    if origin and origin in settings.cors_origin_list:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Credentials"] = "true"
        response.headers["Vary"] = "Origin"
    return response


app.include_router(health.router)
app.include_router(meta.router)
app.include_router(auth.router)
app.include_router(billing.router)
app.include_router(admin.router)
app.include_router(settings_routes.router)
app.include_router(solve.router)
app.include_router(upload.router)
app.include_router(research.router)
app.include_router(notes.router)
app.include_router(assessments.router)
app.include_router(tutor.router)
app.include_router(past_papers.router)
app.include_router(chapter_reviews.router)

# Serves the Next.js static export (see frontend/next.config.js `output:
# "export"`) so the whole app — frontend and backend — is one process, which
# is what lets the PyInstaller build (see backend/launcher.py) be a single
# shareable .exe with nothing else to install. Only present when a static
# build has actually been produced (`npm run build` in frontend/) or bundled
# alongside the frozen exe; local `next dev` doesn't need this at all.
_frontend_dir = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent)) / "frontend_out"
if _frontend_dir.is_dir():
    app.mount("/", StaticFiles(directory=_frontend_dir, html=True), name="frontend")
