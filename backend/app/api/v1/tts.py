from fastapi import APIRouter, File, UploadFile, Depends
from pydantic import BaseModel
from app.services.tts.google_tts import text_to_speech_google
from app.api.deps import get_current_active_user
import os

router = APIRouter(tags=["tts"])

class TTSIn(BaseModel):
    text: str
    lang: str = "en"

@router.post("/tts")
async def tts_endpoint(tts_in: TTSIn, user = Depends(get_current_active_user)):
    os.makedirs("data/tts", exist_ok=True)
    output_file = f"data/tts/{user.id}_output.mp3"
    path = text_to_speech_google(tts_in.text, lang=tts_in.lang, output_file=output_file)
    return {"audio_path": path}
