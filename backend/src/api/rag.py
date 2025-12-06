from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from src.config.database import get_db
from src.services.rag_service import RAGService
from src.models.query import UserQueryCreate, AIResponseResponse

router = APIRouter()
rag_service = RAGService()


class QueryRequest(BaseModel):
    query: str
    context: Optional[str] = None
    chapter_id: Optional[str] = None


class QueryResponse(BaseModel):
    id: str
    query: str
    response: str
    sources: List[str]
    confidence: float


@router.post("/query", response_model=QueryResponse)
async def submit_query(request: QueryRequest, db: Session = Depends(get_db)):
    """
    Submit a question about the textbook content and receive an AI-generated response
    """
    try:
        result = await rag_service.process_query(
            db=db,
            query_text=request.query,
            context=request.context,
            chapter_id=request.chapter_id
        )
        return QueryResponse(
            id=result.get("id", ""),
            query=request.query,
            response=result.get("response", ""),
            sources=result.get("sources", []),
            confidence=result.get("confidence", 0.0)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")


@router.post("/validate", response_model=dict)
async def validate_query(query: str, db: Session = Depends(get_db)):
    """
    Validate if a query can be answered from textbook content
    """
    try:
        validation_result = await rag_service.validate_query(db, query)
        return validation_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error validating query: {str(e)}")