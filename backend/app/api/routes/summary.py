from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.core.database import get_db
from app.services.llm_service import llm_service
from app.models.db_models import Transcript, Summary
from app.models.schemas import SummaryRequest, SummaryResponse

router = APIRouter()

@router.post("/generate", response_model=SummaryResponse)
async def generate_summary(
    request: SummaryRequest,
    db: AsyncSession = Depends(get_db)
):
    # Fetch transcript
    result = await db.execute(select(Transcript).filter(Transcript.id == request.transcript_id))
    transcript = result.scalar_one_or_none()
    
    if not transcript:
        raise HTTPException(status_code=404, detail="Transcript not found")
        
    # Use diarized text if available, else fallback to full text
    source_text = transcript.diarized_text or transcript.full_text
    
    if not source_text:
        raise HTTPException(status_code=400, detail="Transcript is empty")
        
    # Generate Summary via LLM
    llm_output = llm_service.generate_summary(source_text, custom_prompt=request.prompt)
    
    # Save to db
    new_summary = Summary(transcript_id=transcript.id, content=llm_output)
    db.add(new_summary)
    await db.commit()
    await db.refresh(new_summary)
    
    return new_summary
