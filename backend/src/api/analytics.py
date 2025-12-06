from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from src.config.database import get_db
from src.services.interaction_service import InteractionService
from src.models.interaction import InteractionLogCreate, InteractionLogResponse

router = APIRouter()
interaction_service = InteractionService()


class LogInteractionRequest(BaseModel):
    query_id: str
    response_id: str
    duration: float
    feedback: Optional[str] = None
    page_url: Optional[str] = None
    session_id: Optional[str] = None


@router.post("/interaction", response_model=dict)
async def log_interaction(
    request: LogInteractionRequest,
    db: Session = Depends(get_db)
):
    """
    Record user interactions for analytics and improvement
    """
    try:
        interaction_data = {
            "query_id": request.query_id,
            "response_id": request.response_id,
            "duration": request.duration,
            "feedback": request.feedback,
            "page_url": request.page_url,
            "session_id": request.session_id
        }

        log_result = interaction_service.log_interaction(db, interaction_data)
        return {"message": "Interaction logged successfully", "id": log_result.id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error logging interaction: {str(e)}")


@router.get("/stats", response_model=dict)
async def get_interaction_stats(db: Session = Depends(get_db)):
    """
    Get interaction statistics for analytics
    """
    try:
        stats = interaction_service.get_interaction_stats(db)
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting stats: {str(e)}")