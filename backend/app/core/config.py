from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Speech Intelligence Platform"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Optional Database URL (defaults to sqlite)
    DATABASE_URL: str = "sqlite+aiosqlite:///./sql_app.db"
    
    # API Keys
    GEMINI_API_KEY: Optional[str] = None
    HF_TOKEN: Optional[str] = None
    
    # Uploads
    UPLOAD_DIR: str = "uploads"
    
    # Model Configuration
    WHISPER_MODEL: str = "base" # tiny, base, small, medium, large

    class Config:
        env_file = ".env"

settings = Settings()
