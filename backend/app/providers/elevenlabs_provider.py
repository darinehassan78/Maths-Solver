"""Ada's voice. A dedicated REST call via httpx (already a dependency)
rather than the `elevenlabs` SDK — one endpoint, no new heavy dependency.
Deliberately NOT part of the LLMProvider interface in providers/base.py:
text-to-speech is a different shape (text in, audio bytes out) from chat
completion, and this is the only agent/feature in the app that needs it.
"""
import httpx

from app.config import get_settings

_BASE_URL = "https://api.elevenlabs.io/v1"


async def synthesize_speech(text: str) -> bytes:
    """Raises on any failure (missing key, network error, bad voice id, rate
    limit) — callers (app/api/routes/tutor.py) turn that into a 503 so the
    frontend's fallback to the browser's built-in voice (lib/speech.ts) can
    kick in. Voice quality degrading is fine; a hard crash is not.
    """
    settings = get_settings()
    if not settings.elevenlabs_api_key:
        raise RuntimeError("ELEVENLABS_API_KEY is not configured.")

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            f"{_BASE_URL}/text-to-speech/{settings.elevenlabs_voice_id}",
            headers={
                "xi-api-key": settings.elevenlabs_api_key,
                "Content-Type": "application/json",
                "Accept": "audio/mpeg",
            },
            json={
                "text": text,
                "model_id": settings.elevenlabs_model,
                "voice_settings": {
                    "stability": 0.45,
                    "similarity_boost": 0.8,
                    "style": 0.35,
                    "use_speaker_boost": True,
                },
            },
        )
        response.raise_for_status()
        return response.content


async def find_voice_id_by_name(name: str) -> str | None:
    """One-off lookup helper (not called by the running app) for turning a
    voice's display name in the user's ElevenLabs library into the voice_id
    app/config.py's ELEVENLABS_VOICE_ID needs — see scripts that use this.
    """
    settings = get_settings()
    if not settings.elevenlabs_api_key:
        raise RuntimeError("ELEVENLABS_API_KEY is not configured.")

    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(
            f"{_BASE_URL}/voices", headers={"xi-api-key": settings.elevenlabs_api_key}
        )
        response.raise_for_status()
        for voice in response.json().get("voices", []):
            if voice.get("name", "").strip().lower() == name.strip().lower():
                return voice.get("voice_id")
    return None
