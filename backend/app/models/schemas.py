from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TranscriptBase(BaseModel):
    filename: str
    status: str

class TranscriptCreate(TranscriptBase):
    pass

class TranscriptResponse(TranscriptBase):
    id: int
    full_text: Optional[str] = None
    diarized_text: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class SummaryRequest(BaseModel):
    transcript_id: int
    prompt: Optional[str] = None

class SummaryResponse(BaseModel):
    id: int
    transcript_id: int
    content: str
    created_at: datetime

    class Config:
        from_attributes = True
