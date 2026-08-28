from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import health, meta, notes, research, solve, upload
from app.config import get_settings

settings = get_settings()

app = FastAPI(
    title="AI Maths Tutor API",
    description=(
        "Solves, explains, and verifies secondary-school and IB mathematics questions "
        "(Maths Tutor), and generates verified revision notes (Maths Notes Creator)."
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
app.include_router(solve.router)
app.include_router(upload.router)
app.include_router(research.router)
app.include_router(notes.router)
