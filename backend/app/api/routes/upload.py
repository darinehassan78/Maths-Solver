import base64

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.solve import ExtractImageResponse, ImageInput
from app.services.vision_service import extract_problem_from_image

router = APIRouter(prefix="/api", tags=["upload"])

_ALLOWED_CONTENT_TYPES = {"image/png", "image/jpeg", "image/jpg", "image/webp", "image/gif"}
_MAX_BYTES = 10 * 1024 * 1024


@router.post("/upload-image", response_model=ExtractImageResponse)
async def upload_image(file: UploadFile = File(...)):
    """Multipart convenience endpoint: accepts a raw image file (screenshot/
    photo), extracts the structured problem via the vision agent. The
    frontend's own uploader instead base64-encodes client-side and calls
    /api/extract-image or /api/solve directly, but this endpoint exists for
    non-JS clients and simple curl testing.
    """
    if file.content_type not in _ALLOWED_CONTENT_TYPES:
        raise HTTPException(400, f"Unsupported content type: {file.content_type}")
    raw = await file.read()
    if len(raw) > _MAX_BYTES:
        raise HTTPException(400, "Image exceeds 10MB limit.")

    image = ImageInput(base64_data=base64.b64encode(raw).decode("ascii"), media_type=file.content_type)
    return await extract_problem_from_image(image)
