from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.models.user import User
from app.services.voice_service import VoiceService
from app.services.translation_service import TranslationService
import tempfile
import os

router = APIRouter()

@router.post("/speech-to-text")
async def speech_to_text(
    audio: UploadFile = File(...),
    language_code: str = "en-US",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Convert uploaded audio file to text"""
    voice_service = VoiceService()
    
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as tmp_file:
        content = await audio.read()
        tmp_file.write(content)
        tmp_path = tmp_file.name
    
    try:
        text = voice_service.speech_to_text(tmp_path, language_code)
        if text:
            return {"text": text}
        else:
            raise HTTPException(status_code=400, detail="Could not transcribe audio")
    finally:
        # Clean up temp file
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)

@router.post("/text-to-speech")
async def text_to_speech(
    text: str,
    language_code: str = "en-US",
    current_user: User = Depends(get_current_user)
):
    """Convert text to speech audio"""
    voice_service = VoiceService()
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
        output_path = tmp_file.name
    
    try:
        audio_path = voice_service.text_to_speech(text, language_code, output_path)
        if audio_path and os.path.exists(audio_path):
            # In production, upload to S3/Cloudinary and return URL
            # For now, return a placeholder
            return {"message": "Audio generated", "audio_url": f"/audio/{os.path.basename(audio_path)}"}
        else:
            raise HTTPException(status_code=400, detail="Could not generate audio")
    finally:
        # Clean up temp file
        if os.path.exists(output_path):
            os.unlink(output_path)

