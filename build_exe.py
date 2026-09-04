"""Builds the standalone, shareable AIMathsTutor.exe.

Two stages, both orchestrated here so there's one command to run:
  1. `npm run build:exe` in frontend/ — a static export of the Next.js app
     (see frontend/next.config.js's BUILD_TARGET=exe branch), built to call
     the API with relative URLs instead of http://localhost:8000, so it
     works when served from whatever port the packaged backend picks.
  2. PyInstaller freezes backend/launcher.py (+ the static export copied
     alongside it) into one .exe.

Run from the project's PowerShell venv:
    backend\\.venv\\Scripts\\python.exe build_exe.py

Output: dist/AIMathsTutor.exe — copy that one file anywhere and double-click
it. No Python, Node, or install step needed on the machine that runs it.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FRONTEND = ROOT / "frontend"
BACKEND = ROOT / "backend"
FRONTEND_OUT_COPY = BACKEND / "frontend_out"


def run(cmd: list[str], cwd: Path, env: dict | None = None) -> None:
    print(f"\n$ {' '.join(cmd)}  (in {cwd})")
    subprocess.run(cmd, cwd=cwd, env=env, check=True, shell=(os.name == "nt"))


def build_frontend() -> None:
    env = {**os.environ, "BUILD_TARGET": "exe", "NEXT_PUBLIC_API_BASE_URL": ""}
    run(["npm", "run", "build:exe"], cwd=FRONTEND, env=env)

    out_dir = FRONTEND / "out"
    if not out_dir.is_dir():
        raise SystemExit(f"Expected static export at {out_dir}, but it wasn't produced.")

    if FRONTEND_OUT_COPY.exists():
        shutil.rmtree(FRONTEND_OUT_COPY)
    shutil.copytree(out_dir, FRONTEND_OUT_COPY)
    print(f"Copied static export to {FRONTEND_OUT_COPY}")


def build_exe() -> None:
    python = BACKEND / ".venv" / "Scripts" / "python.exe"
    if not python.exists():
        python = Path(sys.executable)

    collect_all = ["google.genai", "anthropic", "openai", "voyageai", "tiktoken", "sympy"]
    cmd = [
        str(python),
        "-m",
        "PyInstaller",
        "--onefile",
        "--name",
        "AIMathsTutor",
        "--add-data",
        f"frontend_out{os.pathsep}frontend_out",
        "--hidden-import",
        "uvicorn.logging",
        "--hidden-import",
        "uvicorn.loops.auto",
        "--hidden-import",
        "uvicorn.protocols.http.auto",
        "--hidden-import",
        "uvicorn.protocols.websockets.auto",
        "--hidden-import",
        "uvicorn.lifespan.on",
        "--noconfirm",
    ]
    for pkg in collect_all:
        cmd += ["--collect-all", pkg]
    cmd.append("launcher.py")

    run(cmd, cwd=BACKEND)

    built = BACKEND / "dist" / "AIMathsTutor.exe"
    dest = ROOT / "dist"
    dest.mkdir(exist_ok=True)
    shutil.copy2(built, dest / "AIMathsTutor.exe")
    print(f"\nDone: {dest / 'AIMathsTutor.exe'}")


if __name__ == "__main__":
    build_frontend()
    build_exe()
