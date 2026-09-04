from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # LLM providers — default is Gemini: Google AI Studio issues a free API
    # key with no card required, and it covers text, vision, and (partially)
    # grounded search, so a zero-cost setup needs only ONE key.
    llm_provider: str = "gemini"

    # NOTE: flagship "-flash" models (e.g. gemini-3.6-flash) carry a very
    # low free-tier daily cap (observed: 20 requests/day) — one "Solve"
    # click alone costs ~4 calls (classify, solve, verify-extraction,
    # verify), so that cap exhausts almost immediately. The "-flash-lite"
    # tier has a much more usable free daily quota, at some cost to raw
    # reasoning strength (offset here by the verification pipeline). Swap
    # to a flagship model if you add billing.
    gemini_api_key: str = ""
    gemini_solver_model: str = "gemini-flash-lite-latest"
    gemini_verifier_model: str = "gemini-flash-lite-latest"
    gemini_vision_model: str = "gemini-flash-lite-latest"
    gemini_research_model: str = "gemini-flash-lite-latest"
    # Maths Notes Creator agent (see app/agents/notes_agent.py) — separate
    # role/model slot so it can be tuned independently of the solver, e.g.
    # a stronger model for content quality once billing is added, without
    # touching the Maths Tutor's own configuration.
    gemini_notes_model: str = "gemini-flash-lite-latest"
    # Ada, the AI Maths Tutor (see app/agents/tutor_agent.py) — its own role/
    # model slot for the same reason as NOTES above: tunable independently
    # without touching Logic or Newton's configuration.
    gemini_tutor_model: str = "gemini-flash-lite-latest"

    anthropic_api_key: str = ""
    anthropic_solver_model: str = "claude-sonnet-5"
    anthropic_verifier_model: str = "claude-sonnet-5"
    anthropic_vision_model: str = "claude-sonnet-5"
    anthropic_research_model: str = "claude-sonnet-5"
    anthropic_notes_model: str = "claude-sonnet-5"
    anthropic_tutor_model: str = "claude-sonnet-5"

    openai_api_key: str = ""
    openai_solver_model: str = "gpt-4o"
    openai_vision_model: str = "gpt-4o"
    openai_notes_model: str = "gpt-4o"
    openai_tutor_model: str = "gpt-4o"

    # Embeddings — default matches llm_provider so one free Gemini key
    # covers the whole stack. gemini-embedding-001 natively outputs 3072-dim
    # vectors but is requested truncated to EMBEDDING_DIM (see
    # GeminiEmbeddingProvider); if you switch to openai/voyage, update
    # EMBEDDING_DIM to match (1536 for OpenAI text-embedding-3-small) and
    # re-run app.db.init_db.
    embeddings_provider: str = "gemini"
    gemini_embeddings_model: str = "models/gemini-embedding-001"
    openai_embeddings_model: str = "text-embedding-3-small"
    voyage_api_key: str = ""
    voyage_embeddings_model: str = "voyage-3"
    embedding_dim: int = 768

    # Database — defaults to a local SQLite file so the app runs with zero
    # external services. Point this at Postgres (e.g. a Supabase connection
    # string) for production/multi-instance use; nothing else in the code
    # needs to change (see app/db/session.py, app/db/init_db.py).
    database_url: str = "sqlite:///./maths_tutor.db"

    # Ada's voice (app/providers/elevenlabs_provider.py) — a dedicated TTS
    # service, not one of the LLMProvider text/vision providers above.
    # Browser SpeechSynthesis (frontend/src/lib/speech.ts) is the automatic
    # fallback whenever this isn't configured or a request fails, so voice
    # quality degrades gracefully instead of breaking the tutor.
    elevenlabs_api_key: str = ""
    elevenlabs_voice_id: str = "WjrwlXNGb3bgzMj6GAMH"  # the user's own cloned voice, created in their ElevenLabs account
    elevenlabs_model: str = "eleven_multilingual_v2"

    # Ada's optional talking-head video (backend/lipsync/service.py) — a
    # totally separate FastAPI process/venv (own torch/opencv/librosa, see
    # that service's own docstring for why). Off by default: CPU-only
    # Wav2Lip inference is slow (see the timing note in lib/tutorApi.ts's
    # fetchTalkingVideo), so this is opt-in per session from the avatar
    # panel, never called automatically. Any failure (service not running,
    # timeout, missing checkpoint) must degrade to the existing audio-only
    # avatar — never break the tutor itself.
    lipsync_service_url: str = "http://127.0.0.1:8100"
    lipsync_timeout_seconds: float = 120.0

    # App behaviour
    environment: str = "development"
    cors_origins: str = "http://localhost:3000"
    max_verification_revisions: int = 2
    knowledge_retrieval_top_k: int = 5
    knowledge_min_similarity: float = 0.72
    research_max_sources: int = 4

    # Accounts (app/auth/*) — JWT bearer tokens, not cookies, since the
    # frontend and backend run on different ports/origins in dev and the
    # .exe build. CHANGE jwt_secret_key for any real deployment: the
    # placeholder default is fine for local dev only (tokens signed with it
    # are forgeable by anyone who reads this file).
    jwt_secret_key: str = "dev-only-insecure-secret-change-me"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 24 * 14  # 14 days

    # Stripe billing (app/billing/*) — premium subscription unlocks features
    # like Ada's talking-video avatar. Students still bring their own Gemini
    # key for solving/notes/tutoring either way (see app/auth/dependencies.py
    # + app/providers/factory.py) — this subscription is not about covering
    # anyone's AI usage costs, only about premium extras.
    stripe_secret_key: str = ""
    stripe_publishable_key: str = ""
    # Set from the Stripe Dashboard (or `stripe listen --print-secret`)
    # webhook endpoint for POST /api/billing/webhook — without this,
    # incoming webhook events are rejected rather than trusted unverified.
    stripe_webhook_secret: str = ""
    stripe_price_lookup_key: str = "premium_monthly"
    stripe_price_amount_cents: int = 3000
    # Where Stripe Checkout/Portal send the browser back to after
    # payment/management — the Next.js dev server or the exe's own origin.
    frontend_url: str = "http://localhost:3000"

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
