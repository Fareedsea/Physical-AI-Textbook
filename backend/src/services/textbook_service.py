from sqlalchemy.orm import Session
from typing import List, Optional
from src.models.textbook import TextbookContent, Chapter, Section, TextbookContentResponse, ChapterResponse, SectionResponse
from src.utils.exceptions import TextbookNotFoundException, ChapterNotFoundException, SectionNotFoundException
from src.config.database import TEXTBOOK_CONTENT_COLLECTION
import logging

logger = logging.getLogger(__name__)


class TextbookService:
    def __init__(self):
        pass

    def get_textbook_content(self, db: Session) -> Optional[TextbookContentResponse]:
        """
        Retrieve the complete textbook content
        """
        try:
            # For now, we'll get the first textbook (in a real app, we might have multiple textbooks)
            textbook = db.query(TextbookContent).first()
            if not textbook:
                raise TextbookNotFoundException("default_textbook")

            # Get all chapters for this textbook
            chapters = db.query(Chapter).filter(Chapter.textbook_id == textbook.id).order_by(Chapter.order_num).all()

            chapter_responses = []
            for chapter in chapters:
                # Get all sections for this chapter
                sections = db.query(Section).filter(Section.chapter_id == chapter.id).order_by(Section.order_num).all()

                section_responses = [SectionResponse.from_orm(section) for section in sections]

                chapter_response = ChapterResponse.from_orm(chapter)
                chapter_response.sections = section_responses
                chapter_responses.append(chapter_response)

            textbook_response = TextbookContentResponse.from_orm(textbook)
            textbook_response.chapters = chapter_responses

            return textbook_response
        except TextbookNotFoundException:
            raise
        except Exception as e:
            logger.error(f"Error getting textbook content: {str(e)}")
            raise

    def get_all_chapters(self, db: Session) -> List[ChapterResponse]:
        """
        Retrieve a list of all textbook chapters with basic metadata
        """
        try:
            chapters = db.query(Chapter).order_by(Chapter.order_num).all()
            return [ChapterResponse.from_orm(chapter) for chapter in chapters]
        except Exception as e:
            logger.error(f"Error getting all chapters: {str(e)}")
            raise

    def get_chapter_by_id(self, db: Session, chapter_id: str) -> Optional[ChapterResponse]:
        """
        Retrieve the content of a specific chapter
        """
        try:
            chapter = db.query(Chapter).filter(Chapter.id == chapter_id).first()
            if not chapter:
                raise ChapterNotFoundException(chapter_id)

            # Get all sections for this chapter
            sections = db.query(Section).filter(Section.chapter_id == chapter_id).order_by(Section.order_num).all()

            chapter_response = ChapterResponse.from_orm(chapter)
            chapter_response.sections = [SectionResponse.from_orm(section) for section in sections]

            return chapter_response
        except ChapterNotFoundException:
            raise
        except Exception as e:
            logger.error(f"Error getting chapter {chapter_id}: {str(e)}")
            raise

    def get_section_by_id(self, db: Session, section_id: str) -> Optional[SectionResponse]:
        """
        Retrieve the content of a specific section
        """
        try:
            section = db.query(Section).filter(Section.id == section_id).first()
            if not section:
                raise SectionNotFoundException(section_id)

            return SectionResponse.from_orm(section)
        except SectionNotFoundException:
            raise
        except Exception as e:
            logger.error(f"Error getting section {section_id}: {str(e)}")
            raise

    def create_textbook(self, db: Session, title: str, version: str = "1.0.0") -> TextbookContentResponse:
        """
        Create a new textbook
        """
        try:
            from sqlalchemy.exc import IntegrityError

            textbook = TextbookContent(title=title, version=version)
            db.add(textbook)
            db.commit()
            db.refresh(textbook)

            return TextbookContentResponse.from_orm(textbook)
        except IntegrityError:
            db.rollback()
            raise
        except Exception as e:
            db.rollback()
            logger.error(f"Error creating textbook: {str(e)}")
            raise

    def create_chapter(self, db: Session, textbook_id: str, title: str, content: str, order_num: int) -> ChapterResponse:
        """
        Create a new chapter in a textbook
        """
        try:
            from sqlalchemy.exc import IntegrityError

            chapter = Chapter(
                textbook_id=textbook_id,
                title=title,
                content=content,
                order_num=order_num
            )
            db.add(chapter)
            db.commit()
            db.refresh(chapter)

            return ChapterResponse.from_orm(chapter)
        except IntegrityError:
            db.rollback()
            raise
        except Exception as e:
            db.rollback()
            logger.error(f"Error creating chapter: {str(e)}")
            raise

    def create_section(self, db: Session, chapter_id: str, title: str, content: str, order_num: int) -> SectionResponse:
        """
        Create a new section in a chapter
        """
        try:
            from sqlalchemy.exc import IntegrityError

            section = Section(
                chapter_id=chapter_id,
                title=title,
                content=content,
                order_num=order_num
            )
            db.add(section)
            db.commit()
            db.refresh(section)

            return SectionResponse.from_orm(section)
        except IntegrityError:
            db.rollback()
            raise
        except Exception as e:
            db.rollback()
            logger.error(f"Error creating section: {str(e)}")
            raise