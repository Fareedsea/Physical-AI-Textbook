from sqlalchemy import Column, Integer, String, Text, DateTime, Float
from sqlalchemy.sql import func
from src.config.database import Base
from pydantic import BaseModel
import uuid
from datetime import datetime
from typing import Optional


class InteractionLog(Base):
    __tablename__ = "interaction_logs"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, default="anonymous")  # Anonymous for now
    query_id = Column(String, index=True)  # Reference to user query
    response_id = Column(String, index=True)  # Reference to AI response
    timestamp = Column(DateTime, default=func.now())
    duration = Column(Float)  # Time taken to process the query in seconds
    feedback = Column(String)  # User feedback: positive/negative/null
    page_url = Column(String)  # URL where interaction occurred
    session_id = Column(String, index=True)  # To group related interactions


# Pydantic models for API
class InteractionLogBase(BaseModel):
    query_id: str
    response_id: str
    duration: float
    page_url: Optional[str] = None
    session_id: Optional[str] = None


class InteractionLogCreate(InteractionLogBase):
    feedback: Optional[str] = None


class InteractionLogUpdate(BaseModel):
    feedback: Optional[str] = None


class InteractionLogResponse(InteractionLogBase):
    id: str
    user_id: str
    timestamp: datetime
    feedback: Optional[str] = None

    class Config:
        from_attributes = True