"""Per-installation user settings (currently just the LLM API key), stored
outside the app folder so they survive PyInstaller's one-file extraction
(which unpacks bundled files to a throwaway temp dir every launch) and don't
require editing `.env` by hand when this app is shared as a standalone .exe.

Kept deliberately tiny: one JSON file in the OS user-data directory. Not used
in place of `.env` for developers running from source — `.env` still wins
there unless the user explicitly saves a key through the Settings UI.
"""
import json
import os
from pathlib import Path
from threading import Lock

_LOCK = Lock()


def _config_dir() -> Path:
    base = os.environ.get("APPDATA") or os.environ.get("LOCALAPPDATA") or str(Path.home())
    path = Path(base) / "AIMathsTutor"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _config_path() -> Path:
    return _config_dir() / "user_settings.json"


def _read() -> dict:
    path = _config_path()
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}


def get_user_gemini_api_key() -> str:
    return _read().get("gemini_api_key", "")


def set_user_gemini_api_key(api_key: str) -> None:
    with _LOCK:
        data = _read()
        data["gemini_api_key"] = api_key.strip()
        _config_path().write_text(json.dumps(data), encoding="utf-8")
