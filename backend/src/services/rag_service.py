import asyncio
import logging
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from src.models.query import UserQuery, AIResponse
from src.models.textbook import Section
from src.utils.chunking import content_processor
from src.utils.exceptions import QueryProcessingException, VectorDBException
from src.config.database import get_qdrant_client, TEXTBOOK_CONTENT_COLLECTION
from src.config.settings import settings
from qdrant_client.http import models
import uuid
import json

logger = logging.getLogger(__name__)


class RAGService:
    def __init__(self):
        self.qdrant_client = get_qdrant_client()
        self._ensure_collection_exists()

    def _ensure_collection_exists(self):
        """
        Ensure the Qdrant collection for textbook content exists
        """
        try:
            # Check if collection exists
            collections = self.qdrant_client.get_collections()
            collection_names = [collection.name for collection in collections.collections]

            if TEXTBOOK_CONTENT_COLLECTION not in collection_names:
                # Create collection with appropriate vector size
                self.qdrant_client.create_collection(
                    collection_name=TEXTBOOK_CONTENT_COLLECTION,
                    vectors_config=models.VectorParams(
                        size=settings.embedding_dimension,
                        distance=models.Distance.COSINE
                    )
                )
                logger.info(f"Created Qdrant collection: {TEXTBOOK_CONTENT_COLLECTION}")
            else:
                logger.info(f"Qdrant collection {TEXTBOOK_CONTENT_COLLECTION} already exists")
        except Exception as e:
            logger.error(f"Error ensuring collection exists: {str(e)}")
            raise VectorDBException(f"Failed to initialize vector database: {str(e)}")

    async def process_query(
        self,
        db: Session,
        query_text: str,
        context: Optional[str] = None,
        chapter_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Process a user query using RAG approach with support for contextual queries
        """
        try:
            # Validate query length
            if len(query_text) > settings.max_query_length:
                raise QueryProcessingException("Query too long")

            # Generate embedding for the query
            query_embedding = content_processor.generate_embedding(query_text)

            # Search for relevant content in the vector database
            search_results = self.qdrant_client.search(
                collection_name=TEXTBOOK_CONTENT_COLLECTION,
                query_vector=query_embedding,
                limit=settings.rag_top_k,
                score_threshold=settings.rag_min_similarity
            )

            # If contextual information is provided (e.g., from text selection),
            # we can use it to refine our search or response
            if context:
                # Incorporate the context into our search approach
                # For now, we'll use it as additional context in the response generation
                refined_search_results = self._refine_search_with_context(
                    search_results, context
                )
            else:
                refined_search_results = search_results

            # Extract content and source IDs from search results
            relevant_contents = []
            source_ids = []
            for result in refined_search_results:
                if result.score >= settings.rag_min_similarity:
                    payload = result.payload
                    relevant_contents.append(payload.get("content", ""))
                    source_ids.append(payload.get("id", ""))

            # If no relevant content found, return appropriate response
            if not relevant_contents:
                return {
                    "id": str(uuid.uuid4()),
                    "query": query_text,
                    "response": "I couldn't find relevant information in the textbook to answer your question.",
                    "sources": [],
                    "confidence": 0.0
                }

            # Combine the relevant content
            context_text = " ".join(relevant_contents)

            # Generate response based on the query, context, and retrieved content
            # In a real implementation, this would call a lightweight LLM
            # For now, we'll return a simple response based on the found content
            response_text = self._generate_response(query_text, context_text, context)

            # Calculate confidence based on number of sources and their scores
            avg_score = sum([r.score for r in refined_search_results if r.score >= settings.rag_min_similarity]) / len([r for r in refined_search_results if r.score >= settings.rag_min_similarity]) if len([r for r in refined_search_results if r.score >= settings.rag_min_similarity]) > 0 else 0
            confidence = min(1.0, avg_score * 2)  # Scale score to 0-1 range

            # Create user query record
            user_query = UserQuery(
                content=query_text,
                context=context,
                chapter_id=chapter_id,
                source="rag_interface"
            )
            db.add(user_query)
            db.commit()
            db.refresh(user_query)

            # Create AI response record
            ai_response = AIResponse(
                query_id=user_query.id,
                content=response_text,
                sources=json.dumps(source_ids),
                confidence=int(confidence * 100),
                tokens_used=len(response_text.split())
            )
            db.add(ai_response)
            db.commit()

            return {
                "id": ai_response.id,
                "query": query_text,
                "response": response_text,
                "sources": source_ids,
                "confidence": confidence
            }

        except Exception as e:
            logger.error(f"Error processing query: {str(e)}")
            raise QueryProcessingException(f"Failed to process query: {str(e)}")

    def _refine_search_with_context(self, search_results, context: str):
        """
        Refine search results based on provided context (e.g., from text selection)
        """
        # If context is provided, we could potentially re-rank results
        # or use the context to focus on more relevant sections
        # For now, we'll just return the original results
        # In a more advanced implementation, we might:
        # 1. Re-rank results based on similarity to context
        # 2. Filter results that are more topically related to the context
        # 3. Boost scores of results that match the context

        # Generate embedding for context
        if context:
            try:
                context_embedding = content_processor.generate_embedding(context)

                # Re-rank results based on similarity to context
                for result in search_results:
                    if 'content' in result.payload:
                        content_embedding = content_processor.generate_embedding(result.payload['content'])
                        context_similarity = content_processor.calculate_similarity(
                            context_embedding, content_embedding
                        )
                        # Adjust the score based on context similarity
                        result.score = (result.score + context_similarity) / 2

                # Sort results by the adjusted score
                search_results.sort(key=lambda x: x.score, reverse=True)
            except Exception as e:
                logger.warning(f"Error refining search with context: {str(e)}")
                # If refinement fails, return original results

        return search_results

    def _generate_response(self, query: str, context: str, selection_context: Optional[str] = None) -> str:
        """
        Generate a response based on the query and context
        In a real implementation, this would call a lightweight LLM
        For now, we'll return a response based on the context
        """
        # Simple response generation - in a real implementation, this would be more sophisticated
        if len(context) > 0:
            # If we have specific selection context, reference it in the response
            if selection_context:
                return f"Based on the textbook content related to '{selection_context[:50]}...': {context[:settings.max_response_tokens]}"
            else:
                # Create a response that references the context
                return f"Based on the textbook content: {context[:settings.max_response_tokens]}"
        else:
            return "I couldn't find relevant information in the textbook to answer your question."

    async def validate_query(
        self,
        db: Session,
        query: str
    ) -> Dict[str, Any]:
        """
        Validate if a query can be answered from textbook content
        """
        try:
            # Generate embedding for the query
            query_embedding = content_processor.generate_embedding(query)

            # Search for relevant content
            search_results = self.qdrant_client.search(
                collection_name=TEXTBOOK_CONTENT_COLLECTION,
                query_vector=query_embedding,
                limit=1,
                score_threshold=settings.rag_min_similarity
            )

            # Check if any results meet the threshold
            can_answer = len(search_results) > 0 and search_results[0].score >= settings.rag_min_similarity

            return {
                "can_answer": can_answer,
                "relevance_score": search_results[0].score if can_answer else 0.0,
                "message": "Query is relevant to textbook content" if can_answer else "Query is not relevant to textbook content"
            }
        except Exception as e:
            logger.error(f"Error validating query: {str(e)}")
            raise QueryProcessingException(f"Failed to validate query: {str(e)}")

    def index_textbook_content(self, db: Session):
        """
        Index all textbook content in the vector database
        This should be called when content is added/updated
        """
        try:
            # Get all sections from the database
            sections = db.query(Section).all()

            # Prepare points for Qdrant
            points = []
            for section in sections:
                embedding = content_processor.generate_embedding(section.content)

                point = models.PointStruct(
                    id=section.id,
                    vector=embedding,
                    payload={
                        "id": section.id,
                        "content": section.content,
                        "title": section.title,
                        "chapter_id": section.chapter_id,
                        "textbook_section": True
                    }
                )
                points.append(point)

            # Upload to Qdrant
            if points:
                self.qdrant_client.upsert(
                    collection_name=TEXTBOOK_CONTENT_COLLECTION,
                    points=points
                )
                logger.info(f"Indexed {len(points)} sections in vector database")

        except Exception as e:
            logger.error(f"Error indexing content: {str(e)}")
            raise VectorDBException(f"Failed to index content: {str(e)}")