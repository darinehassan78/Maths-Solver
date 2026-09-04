"""Entry point for the standalone .exe build (see build_exe.py / SETUP_GUIDE.md).

Not used for local development — `uvicorn app.main:app --reload` is still the
normal dev workflow. This script exists only so PyInstaller has a single
script to freeze: it points the database at a writable, persistent folder
(PyInstaller's --onefile mode unpacks bundled files to a throwaway temp
directory every launch, so the SQLite file can't live next to the code),
starts the server on localhost, and opens the user's browser to it.
"""
import os
import sys
import threading
import webbrowser
from pathlib import Path

# Data that must survive between launches (SQLite DB) goes in the OS
# per-user app-data folder, never inside sys._MEIPASS (PyInstaller's
# one-file temp extraction dir, wiped after the process exits). This must
# happen before `app.config` is imported anywhere, since Settings reads
# DATABASE_URL once at import time.
_data_dir = Path(os.environ.get("APPDATA") or os.environ.get("LOCALAPPDATA") or Path.home()) / "AIMathsTutor"
_data_dir.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("DATABASE_URL", f"sqlite:///{(_data_dir / 'maths_tutor.db').as_posix()}")

sys.path.insert(0, str(Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))))

HOST = "127.0.0.1"
PORT = 8000


def _open_browser():
    webbrowser.open(f"http://{HOST}:{PORT}")


def main():
    import uvicorn

    from app.db.init_db import init_db
    from app.main import app

    init_db()
    threading.Timer(1.5, _open_browser).start()
    uvicorn.run(app, host=HOST, port=PORT, log_level="info")


if __name__ == "__main__":
    main()
