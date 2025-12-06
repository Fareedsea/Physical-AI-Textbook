from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # API Configuration
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", 8000))
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    # Database Configuration
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql+asyncpg://username:password@localhost/dbname"
    )

    # Qdrant Configuration
    qdrant_host: str = os.getenv("QDRANT_HOST", "localhost")
    qdrant_port: int = int(os.getenv("QDRANT_PORT", 6333))
    qdrant_api_key: Optional[str] = os.getenv("QDRANT_API_KEY")

    # Embedding Configuration
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    embedding_dimension: int = int(os.getenv("EMBEDDING_DIMENSION", 384))

    # Security
    secret_key: str = os.getenv("SECRET_KEY", "your-default-secret-key-change-in-production")
    algorithm: str = os.getenv("ALGORITHM", "HS256")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

    # Application Settings
    app_name: str = "Docusaurus RAG Textbook API"
    version: str = "1.0.0"
    description: str = "API for the Docusaurus RAG Textbook system"

    # Performance and Limits
    max_query_length: int = int(os.getenv("MAX_QUERY_LENGTH", 1000))
    max_context_length: int = int(os.getenv("MAX_CONTEXT_LENGTH", 5000))
    max_response_tokens: int = int(os.getenv("MAX_RESPONSE_TOKENS", 500))
    response_timeout: int = int(os.getenv("RESPONSE_TIMEOUT", 30))

    # RAG Configuration
    rag_top_k: int = int(os.getenv("RAG_TOP_K", 5))
    rag_min_similarity: float = float(os.getenv("RAG_MIN_SIMILARITY", 0.3))
    rag_max_chunk_size: int = int(os.getenv("RAG_MAX_CHUNK_SIZE", 512))

    class Config:
        env_file = ".env"
        case_sensitive = False


# Create a single instance of settings
settings = Settings()