from fastapi import APIRouter, File, UploadFile
from backend.drowsiness.eye_tracker import detect_drowsiness

router = APIRouter()

@router.post("/driver/check")
async def check_drowsiness(image: UploadFile = File(...)):
    image_bytes = await image.read()

    if not image_bytes:
        return {"drowsiness": "no_image_received"}

    status = detect_drowsiness(image_bytes)
    return {"drowsiness": status}
