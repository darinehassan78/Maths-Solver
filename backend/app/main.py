import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.routes import (
    assessments,
    auth,
    billing,
    health,
    meta,
    notes,
    research,
    settings as settings_routes,
    solve,
    tutor,
    upload,
)
from app.config import get_settings

settings = get_settings()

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

app.include_router(health.router)
app.include_router(meta.router)
app.include_router(auth.router)
app.include_router(billing.router)
app.include_router(settings_routes.router)
app.include_router(solve.router)
app.include_router(upload.router)
app.include_router(research.router)
app.include_router(notes.router)
app.include_router(assessments.router)
app.include_router(tutor.router)

# Serves the Next.js static export (see frontend/next.config.js `output:
# "export"`) so the whole app — frontend and backend — is one process, which
# is what lets the PyInstaller build (see backend/launcher.py) be a single
# shareable .exe with nothing else to install. Only present when a static
# build has actually been produced (`npm run build` in frontend/) or bundled
# alongside the frozen exe; local `next dev` doesn't need this at all.
_frontend_dir = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent)) / "frontend_out"
if _frontend_dir.is_dir():
    app.mount("/", StaticFiles(directory=_frontend_dir, html=True), name="frontend")
