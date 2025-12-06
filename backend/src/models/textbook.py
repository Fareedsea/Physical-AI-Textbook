from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from src.config.database import Base
from typing import List, Optional
from pydantic import BaseModel
import uuid
from datetime import datetime


class TextbookContent(Base):
    __tablename__ = "textbook_content"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, index=True)
    version = Column(String, default="1.0.0")
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    # Relationship to chapters
    chapters = relationship("Chapter", back_populates="textbook", cascade="all, delete-orphan")


class Chapter(Base):
    __tablename__ = "chapters"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    textbook_id = Column(String, ForeignKey("textbook_content.id"), nullable=False)
    title = Column(String, index=True)
    content = Column(Text)
    order_num = Column(Integer)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    # Relationship to textbook and sections
    textbook = relationship("TextbookContent", back_populates="chapters")
    sections = relationship("Section", back_populates="chapter", cascade="all, delete-orphan")


class Section(Base):
    __tablename__ = "sections"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    chapter_id = Column(String, ForeignKey("chapters.id"), nullable=False)
    title = Column(String, index=True)
    content = Column(Text)
    order_num = Column(Integer)
    embedding_vector = Column(String)  # Store as JSON string for now
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    # Relationship to chapter
    chapter = relationship("Chapter", back_populates="sections")


# Pydantic models for API
class TextbookContentBase(BaseModel):
    title: str
    version: Optional[str] = "1.0.0"


class TextbookContentCreate(TextbookContentBase):
    pass


class TextbookContentUpdate(TextbookContentBase):
    title: Optional[str] = None


class TextbookContentResponse(TextbookContentBase):
    id: str
    created_at: datetime
    updated_at: datetime
    chapters: List['ChapterResponse'] = []

    class Config:
        from_attributes = True


class ChapterBase(BaseModel):
    title: str
    content: str
    order_num: int


class ChapterCreate(ChapterBase):
    textbook_id: str


class ChapterUpdate(ChapterBase):
    title: Optional[str] = None
    content: Optional[str] = None
    order_num: Optional[int] = None


class ChapterResponse(ChapterBase):
    id: str
    textbook_id: str
    created_at: datetime
    updated_at: datetime
    sections: List['SectionResponse'] = []

    class Config:
        from_attributes = True


class SectionBase(BaseModel):
    title: str
    content: str
    order_num: int


class SectionCreate(SectionBase):
    chapter_id: str


class SectionUpdate(SectionBase):
    title: Optional[str] = None
    content: Optional[str] = None
    order_num: Optional[int] = None


class SectionResponse(SectionBase):
    id: str
    chapter_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Update forward references
ChapterResponse.update_forward_refs()