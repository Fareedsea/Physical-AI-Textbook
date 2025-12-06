"""
Script to initialize the textbook content in the vector database
This would typically be run once to index all textbook content
"""
import asyncio
import os
import sys
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.append(str(Path(__file__).parent))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config.database import Base, get_db
from config.settings import settings
from services.rag_service import RAGService
from services.textbook_service import TextbookService
from models.textbook import TextbookContent, Chapter, Section
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def initialize_textbook_content():
    """
    Initialize the textbook content in the database
    In a real application, this would load from actual textbook files
    """
    engine = create_engine(settings.database_url)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    db = SessionLocal()
    textbook_service = TextbookService()

    try:
        # Create or get the textbook
        textbook = textbook_service.create_textbook(
            db,
            title="Physical AI & Humanoid Robotics -- Essentials",
            version="1.0.0"
        )

        # Add chapters with content (simplified for this example)
        chapters_data = [
            {
                "title": "Introduction to Physical AI",
                "content": "Physical AI represents a paradigm shift in artificial intelligence, where intelligence is not just computational but embodied in physical systems...",
                "order_num": 1
            },
            {
                "title": "Foundations of Robotics",
                "content": "Robotics is the interdisciplinary branch of engineering and science that includes mechanical engineering, electrical engineering, computer science...",
                "order_num": 2
            },
            {
                "title": "Human-Inspired Design Principles",
                "content": "Bio-inspired design, also known as biomimicry, involves drawing inspiration from biological systems to solve engineering challenges...",
                "order_num": 3
            },
            {
                "title": "Perception Systems in Humanoids",
                "content": "Perception is the foundation of intelligent behavior in humanoid robots. Just as humans rely on multiple sensory modalities...",
                "order_num": 4
            },
            {
                "title": "AI, Deep Learning & Control Systems",
                "content": "Artificial Intelligence in robotics encompasses the algorithms and systems that enable robots to perceive, reason, plan, and act intelligently...",
                "order_num": 5
            },
            {
                "title": "Humanoid Locomotion and Manipulation",
                "content": "Humanoid locomotion represents one of the most challenging problems in robotics, requiring the coordination of multiple systems...",
                "order_num": 6
            }
        ]

        for chapter_data in chapters_data:
            chapter = textbook_service.create_chapter(
                db,
                textbook_id=textbook.id,
                title=chapter_data["title"],
                content=chapter_data["content"],
                order_num=chapter_data["order_num"]
            )

            # Add sections to each chapter
            sections_data = [
                {
                    "title": f"Key Concepts - {chapter_data['title']}",
                    "content": f"This section covers the fundamental concepts of {chapter_data['title']}. These concepts are essential for understanding the material.",
                    "order_num": 1
                },
                {
                    "title": f"Applications - {chapter_data['title']}",
                    "content": f"This section discusses practical applications of the concepts in {chapter_data['title']}. Real-world examples help illustrate the principles.",
                    "order_num": 2
                }
            ]

            for section_data in sections_data:
                textbook_service.create_section(
                    db,
                    chapter_id=chapter.id,
                    title=section_data["title"],
                    content=section_data["content"],
                    order_num=section_data["order_num"]
                )

        logger.info("Textbook content initialized successfully")

    except Exception as e:
        logger.error(f"Error initializing textbook content: {str(e)}")
        db.rollback()
    finally:
        db.close()


def index_content_to_vector_db():
    """
    Index the textbook content to the vector database
    """
    engine = create_engine(settings.database_url)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    db = SessionLocal()
    rag_service = RAGService()

    try:
        rag_service.index_textbook_content(db)
        logger.info("Content indexed to vector database successfully")
    except Exception as e:
        logger.error(f"Error indexing content to vector database: {str(e)}")
    finally:
        db.close()


if __name__ == "__main__":
    logger.info("Initializing textbook content...")
    initialize_textbook_content()

    logger.info("Indexing content to vector database...")
    index_content_to_vector_db()

    logger.info("Content initialization complete!")