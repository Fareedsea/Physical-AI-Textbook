from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.config.database import get_db
from src.models.textbook import (
    TextbookContentResponse,
    ChapterResponse,
    SectionResponse
)
from src.services.textbook_service import TextbookService

router = APIRouter()
textbook_service = TextbookService()


@router.get("/chapters", response_model=list[ChapterResponse])
async def get_all_chapters(db: Session = Depends(get_db)):
    """
    Retrieve a list of all textbook chapters with basic metadata
    """
    try:
        chapters = textbook_service.get_all_chapters(db)
        return chapters
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/chapters/{chapter_id}", response_model=ChapterResponse)
async def get_chapter_content(chapter_id: str, db: Session = Depends(get_db)):
    """
    Retrieve the content of a specific chapter
    """
    try:
        chapter = textbook_service.get_chapter_by_id(db, chapter_id)
        if not chapter:
            raise HTTPException(status_code=404, detail="Chapter not found")
        return chapter
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/sections/{section_id}", response_model=SectionResponse)
async def get_section_content(section_id: str, db: Session = Depends(get_db)):
    """
    Retrieve the content of a specific section
    """
    try:
        section = textbook_service.get_section_by_id(db, section_id)
        if not section:
            raise HTTPException(status_code=404, detail="Section not found")
        return section
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=TextbookContentResponse)
async def get_textbook_content(db: Session = Depends(get_db)):
    """
    Retrieve the complete textbook content
    """
    try:
        textbook = textbook_service.get_textbook_content(db)
        if not textbook:
            raise HTTPException(status_code=404, detail="Textbook not found")
        return textbook
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))