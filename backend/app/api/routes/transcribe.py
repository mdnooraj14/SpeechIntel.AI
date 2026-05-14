from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.services.audio_service import AudioService
from app.services.whisper_service import whisper_service
from app.services.diarization_service import diarization_service
from app.models.db_models import Transcript
from app.models.schemas import TranscriptResponse
import os

router = APIRouter()

@router.post("/transcribe", response_model=TranscriptResponse)
async def transcribe_audio(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    try:
        # Save file
        file_path = await AudioService.save_upload_file(file)
        
        # Create db record
        new_transcript = Transcript(filename=file.filename, status="processing")
        db.add(new_transcript)
        await db.commit()
        await db.refresh(new_transcript)
        
        # Transcribe
        whisper_result = whisper_service.transcribe(file_path)
        transcription_text = whisper_result.get("text", "")
        
        # Diarize (optional, but requested as main flow)
        diarized_text = ""
        try:
            diarization_result = diarization_service.diarize(file_path)
            diarized_text = diarization_service.align_transcription(diarization_result, transcription_text)
        except Exception as e:
            print(f"Diarization failed: {e}")
            diarized_text = f"[Diarization Error] {str(e)}"
            
        # Update db record
        new_transcript.status = "completed"
        new_transcript.full_text = transcription_text
        new_transcript.diarized_text = diarized_text
        
        await db.commit()
        await db.refresh(new_transcript)
        
        return new_transcript
        
    except Exception as e:
        print(f"Error in transcription route: {e}")
        raise HTTPException(status_code=500, detail=str(e))
