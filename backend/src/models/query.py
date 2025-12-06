from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from src.config.database import Base
from typing import List, Optional
from pydantic import BaseModel
import uuid
from datetime import datetime


class UserQuery(Base):
    __tablename__ = "user_queries"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    content = Column(Text, nullable=False)  # The actual question text
    context = Column(Text)  # Additional context (e.g., selected text)
    user_id = Column(String, default="anonymous")  # For now, anonymous users
    chapter_id = Column(String, ForeignKey("chapters.id"))  # Optional chapter reference
    timestamp = Column(DateTime, default=func.now())
    source = Column(String)  # How the query was submitted (direct, text selection, etc.)

    # Relationship to responses
    responses = relationship("AIResponse", back_populates="query")


class AIResponse(Base):
    __tablename__ = "ai_responses"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    query_id = Column(String, ForeignKey("user_queries.id"), nullable=False)
    content = Column(Text, nullable=False)  # The AI-generated response
    sources = Column(String)  # JSON string of content IDs that informed the response
    confidence = Column(Integer)  # Confidence score (0-100)
    tokens_used = Column(Integer)  # Number of tokens in the response
    timestamp = Column(DateTime, default=func.now())

    # Relationship to query
    query = relationship("UserQuery", back_populates="responses")


# Pydantic models for API
class UserQueryBase(BaseModel):
    content: str
    context: Optional[str] = None
    chapter_id: Optional[str] = None
    source: Optional[str] = "direct"


class UserQueryCreate(UserQueryBase):
    pass


class UserQueryResponse(UserQueryBase):
    id: str
    user_id: str
    timestamp: datetime

    class Config:
        from_attributes = True


class AIResponseBase(BaseModel):
    content: str
    confidence: Optional[int] = 0
    tokens_used: Optional[int] = 0


class AIResponseCreate(AIResponseBase):
    query_id: str
    sources: Optional[str] = "[]"  # JSON string of source IDs


class AIResponseResponse(AIResponseBase):
    id: str
    query_id: str
    sources: str  # JSON string of source IDs
    timestamp: datetime

    class Config:
        from_attributes = True