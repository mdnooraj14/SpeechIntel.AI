import whisper
import os
from typing import Dict, Any
from app.core.config import settings

class WhisperService:
    def __init__(self):
        # Model is loaded lazily or could be pre-loaded at startup.
        # For a production setup with GPU, you'd load this once.
        print(f"Loading Whisper model: {settings.WHISPER_MODEL}...")
        self.model = whisper.load_model(settings.WHISPER_MODEL)
        print("Whisper model loaded.")

    def transcribe(self, file_path: str) -> Dict[str, Any]:
        """
        Transcribes the audio file using local Whisper.
        Returns a dictionary containing 'text' and 'segments'.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Audio file not found: {file_path}")
            
        print(f"Transcribing {file_path}...")
        result = self.model.transcribe(file_path)
        return result

# Singleton instance for the application to reuse
whisper_service = WhisperService()
