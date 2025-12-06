import re
from typing import List, Dict, Tuple
from sentence_transformers import SentenceTransformer
import torch
import logging
from pydantic import BaseModel
from .exceptions import ContentProcessingException
from ..config.settings import settings

logger = logging.getLogger(__name__)


class ContentChunk(BaseModel):
    id: str
    text: str
    metadata: Dict
    embedding: List[float] = []


class ContentProcessor:
    def __init__(self):
        # Initialize the sentence transformer model for lightweight embeddings
        # Using CPU only to comply with free-tier/no GPU dependency requirement
        self.model = SentenceTransformer(settings.embedding_model)
        self.model.to(torch.device('cpu'))  # Ensure CPU usage only
        logger.info(f"Initialized embedding model: {settings.embedding_model}")

    def chunk_text(self, text: str, chunk_size: int = 512, overlap: float = 0.25) -> List[ContentChunk]:
        """
        Split text into overlapping chunks of specified size
        """
        try:
            # Split text into sentences to maintain semantic boundaries
            sentences = re.split(r'[.!?]+\s+', text)
            chunks = []
            current_chunk = ""
            chunk_id = 0

            for sentence in sentences:
                # Check if adding this sentence would exceed chunk size
                if len(current_chunk) + len(sentence) <= chunk_size:
                    current_chunk += sentence + ". "
                else:
                    # If current chunk is not empty, save it
                    if current_chunk.strip():
                        chunk_text = current_chunk.strip()
                        embedding = self.generate_embedding(chunk_text)
                        chunks.append(ContentChunk(
                            id=f"chunk_{chunk_id}",
                            text=chunk_text,
                            metadata={"chunk_order": chunk_id},
                            embedding=embedding
                        ))
                        chunk_id += 1

                    # Start a new chunk with some overlap if possible
                    overlap_size = int(len(current_chunk) * overlap)
                    if overlap_size > 0:
                        # Get the end portion of the previous chunk for overlap
                        overlap_text = self._get_overlap_text(current_chunk, overlap_size)
                        current_chunk = overlap_text + sentence + ". "
                    else:
                        current_chunk = sentence + ". "

            # Add the last chunk if it has content
            if current_chunk.strip():
                embedding = self.generate_embedding(current_chunk.strip())
                chunks.append(ContentChunk(
                    id=f"chunk_{chunk_id}",
                    text=current_chunk.strip(),
                    metadata={"chunk_order": chunk_id},
                    embedding=embedding
                ))

            logger.info(f"Text chunked into {len(chunks)} chunks")
            return chunks

        except Exception as e:
            logger.error(f"Error chunking text: {str(e)}")
            raise ContentProcessingException(f"Failed to chunk text: {str(e)}")

    def _get_overlap_text(self, text: str, overlap_size: int) -> str:
        """
        Get the last overlap_size characters from text, breaking at word boundaries
        """
        if len(text) <= overlap_size:
            return text

        # Find the last space within the overlap region
        overlap_region = text[-overlap_size:]
        last_space = overlap_region.rfind(' ')

        if last_space != -1:
            return overlap_region[last_space + 1:]
        else:
            return overlap_region

    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for the given text using the sentence transformer model
        """
        try:
            # Generate embedding using CPU only (no GPU dependency)
            embedding = self.model.encode([text], convert_to_numpy=True, show_progress_bar=False)
            # Convert to list for JSON serialization
            embedding_list = embedding[0].tolist()
            return embedding_list
        except Exception as e:
            logger.error(f"Error generating embedding: {str(e)}")
            raise ContentProcessingException(f"Failed to generate embedding: {str(e)}")

    def calculate_similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """
        Calculate cosine similarity between two embeddings
        """
        try:
            import numpy as np
            v1 = np.array(embedding1)
            v2 = np.array(embedding2)

            # Calculate cosine similarity
            dot_product = np.dot(v1, v2)
            norm_v1 = np.linalg.norm(v1)
            norm_v2 = np.linalg.norm(v2)

            if norm_v1 == 0 or norm_v2 == 0:
                return 0.0

            similarity = dot_product / (norm_v1 * norm_v2)
            return float(similarity)
        except Exception as e:
            logger.error(f"Error calculating similarity: {str(e)}")
            return 0.0


# Global content processor instance
content_processor = ContentProcessor()