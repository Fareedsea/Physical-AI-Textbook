from fastapi import HTTPException, status
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class BaseAppException(Exception):
    """Base application exception"""
    def __init__(self, message: str, error_code: Optional[str] = None):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)

    def __str__(self):
        if self.error_code:
            return f"[{self.error_code}] {self.message}"
        return self.message


class TextbookNotFoundException(BaseAppException):
    """Raised when a textbook is not found"""
    def __init__(self, textbook_id: str):
        super().__init__(
            f"Textbook with ID {textbook_id} not found",
            "TEXTBOOK_NOT_FOUND"
        )


class ChapterNotFoundException(BaseAppException):
    """Raised when a chapter is not found"""
    def __init__(self, chapter_id: str):
        super().__init__(
            f"Chapter with ID {chapter_id} not found",
            "CHAPTER_NOT_FOUND"
        )


class SectionNotFoundException(BaseAppException):
    """Raised when a section is not found"""
    def __init__(self, section_id: str):
        super().__init__(
            f"Section with ID {section_id} not found",
            "SECTION_NOT_FOUND"
        )


class QueryProcessingException(BaseAppException):
    """Raised when query processing fails"""
    def __init__(self, message: str):
        super().__init__(
            f"Query processing failed: {message}",
            "QUERY_PROCESSING_ERROR"
        )


class DatabaseException(BaseAppException):
    """Raised when database operations fail"""
    def __init__(self, message: str):
        super().__init__(
            f"Database operation failed: {message}",
            "DATABASE_ERROR"
        )


class VectorDBException(BaseAppException):
    """Raised when vector database operations fail"""
    def __init__(self, message: str):
        super().__init__(
            f"Vector database operation failed: {message}",
            "VECTOR_DB_ERROR"
        )


class ContentProcessingException(BaseAppException):
    """Raised when content processing fails"""
    def __init__(self, message: str):
        super().__init__(
            f"Content processing failed: {message}",
            "CONTENT_PROCESSING_ERROR"
        )


def handle_app_exception(exc: BaseAppException) -> HTTPException:
    """Convert application exceptions to HTTP exceptions"""
    logger.error(f"Application error: {exc}")

    # Map application exceptions to HTTP status codes
    if isinstance(exc, (TextbookNotFoundException, ChapterNotFoundException, SectionNotFoundException)):
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=exc.message
        )
    elif isinstance(exc, QueryProcessingException):
        return HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=exc.message
        )
    elif isinstance(exc, (DatabaseException, VectorDBException, ContentProcessingException)):
        return HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error occurred"
        )
    else:
        return HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )