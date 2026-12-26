"""Isolated lip-sync microservice for Ada, the AI Maths Tutor.

Deliberately its OWN process, OWN venv, OWN dependency set (torch/opencv/
librosa — nothing here touches the main backend's requirements.txt or
venv). This is exactly the isolation spec section 15 asks for: "do not
introduce unstable dependencies" into the rest of the app, and "the maths
tutoring system must continue working even if the avatar/voice service is
unavailable." If this process is slow, crashes, or was never started, the
main backend's /api/tutor/talking-video call just fails and the frontend
falls back to the (already working) static photo + audio-only voice.

Wraps the vendored Wav2Lip repo's own inference.py CLI via subprocess
rather than importing its code — that script is written as a standalone
tool (module-level argument parsing, globals), not a library, so shelling
out is both simpler and keeps this service's code independent of Wav2Lip's
internal structure.
"""
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, Response

BASE_DIR = Path(__file__).resolve().parent
WAV2LIP_DIR = BASE_DIR / "Wav2Lip"
CHECKPOINT = WAV2LIP_DIR / "checkpoints" / "wav2lip_gan.pth"
AVATAR_IMAGE = BASE_DIR.parent.parent / "frontend" / "public" / "tutor" / "ada-avatar.png"
PYTHON = sys.executable  # this service's own venv interpreter

app = FastAPI(title="Ada lip-sync service (isolated)")


@app.get("/health")
def health():
    return {
        "status": "ok",
        "checkpoint_present": CHECKPOINT.is_file(),
        "avatar_present": AVATAR_IMAGE.is_file(),
    }


@app.post("/lipsync")
async def synthesize_video(request: Request):
    if not CHECKPOINT.is_file():
        raise HTTPException(500, f"Missing checkpoint at {CHECKPOINT}")
    if not AVATAR_IMAGE.is_file():
        raise HTTPException(500, f"Missing avatar image at {AVATAR_IMAGE}")

    audio_bytes = await request.body()
    if not audio_bytes:
        raise HTTPException(400, "Request body must be raw audio bytes (audio/mpeg).")

    run_id = uuid.uuid4().hex
    with tempfile.TemporaryDirectory(prefix=f"wav2lip_{run_id}_") as tmp:
        tmp_path = Path(tmp)
        audio_path = tmp_path / "speech.mp3"
        out_path = tmp_path / "talking.mp4"
        audio_path.write_bytes(audio_bytes)
        # Wav2Lip treats --face as a picture only if the text after the FIRST
        # dot in the whole path is png/jpg, so a dot anywhere in a folder name
        # sends it down the video branch (fps 0, then a MemoryError). A copy in
        # the temp folder keeps the path dot-free apart from the extension.
        face_path = tmp_path / "face.png"
        shutil.copyfile(AVATAR_IMAGE, face_path)

        cmd = [
            PYTHON,
            str(WAV2LIP_DIR / "inference.py"),
            "--checkpoint_path", str(CHECKPOINT),
            "--face", str(face_path),
            "--audio", str(audio_path),
            "--outfile", str(out_path),
            "--static", "True",
        ]
        result = subprocess.run(
            cmd, cwd=str(WAV2LIP_DIR), capture_output=True, text=True, timeout=600
        )
        if result.returncode != 0 or not out_path.is_file():
            tail = (result.stderr or result.stdout or "")[-4000:]
            raise HTTPException(500, f"Wav2Lip inference failed:\n{tail}")

        return Response(content=out_path.read_bytes(), media_type="video/mp4")
