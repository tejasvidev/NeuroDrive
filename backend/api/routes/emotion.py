from fastapi import APIRouter, UploadFile, File, Form
from backend.ml.face_model import predict_face_emotion
from backend.ml.voice_model import predict_voice_emotion
from backend.ml.text_model import predict_text_emotion
from backend.ml.fusion import fuse_emotions

router = APIRouter()

@router.post("/predict")
async def emotion_predict(
    image: UploadFile = File(None),
    audio: UploadFile = File(None),
    text: str = Form(None)
):
    face = voice = text_em = None

    if image:
        face = predict_face_emotion(await image.read())

    if audio:
        voice = predict_voice_emotion(await audio.read())

    if text:
        text_em = predict_text_emotion(text)

    final_emotion = fuse_emotions(face, voice, text_em)

    return {
        "face": face,
        "voice": voice,
        "text": text_em,
        "final_emotion": final_emotion
    }
