# Physical AI & Humanoid Robotics Textbook

This project implements a Docusaurus-based textbook with RAG (Retrieval Augmented Generation) functionality for the Physical AI & Humanoid Robotics course. The system serves textbook content through Docusaurus, with an AI chat interface powered by FastAPI, Qdrant vector database, and Neon PostgreSQL for metadata. The solution operates within free-tier constraints with no GPU dependency.

## Features

- **Textbook Content**: Complete textbook on Physical AI & Humanoid Robotics with 6 chapters
- **AI-Powered Q&A**: Ask questions about textbook content and get AI-generated answers
- **Text Selection**: Select text in the textbook and ask questions about it directly
- **Fast Loading**: Optimized for quick page loads and responsive interactions
- **Free-Tier Optimized**: Designed to operate within free-tier resource constraints

## Architecture

### Frontend
- **Framework**: Docusaurus for static site generation
- **Components**: Custom RAG chat interface and text selection utilities
- **Styling**: Custom CSS for textbook presentation and chat interface

### Backend
- **Framework**: FastAPI for high-performance API
- **Database**: PostgreSQL via Neon for metadata and logs
- **Vector Database**: Qdrant for embedding storage and similarity search
- **Embeddings**: Sentence Transformers for lightweight, CPU-based embeddings (no GPU dependency)

## Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker (for local Qdrant, optional)

### Backend Setup
1. Navigate to the backend directory: `cd backend`
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Set up environment variables by copying `.env.example` to `.env` and updating values
6. Start the API server: `python -m uvicorn src.main:app --reload`

### Frontend Setup
1. Navigate to the frontend directory: `cd frontend`
2. Install dependencies: `npm install`
3. Start development server: `npm start`
4. Access the textbook at `http://localhost:3000`

### Database Setup
1. For local development, start Qdrant with Docker: `docker-compose up -d` (if using local Qdrant)
2. For Neon Postgres, create a free-tier account and update the DATABASE_URL in your `.env` file
3. Initialize the textbook content: `python backend/src/initialize_content.py`

## Environment Variables

Create a `.env` file in the backend directory with the following variables:

```bash
# Qdrant Configuration
QDRANT_HOST=localhost
QDRANT_PORT=6333
QDRANT_API_KEY=your_qdrant_api_key_here

# Neon Postgres Configuration
DATABASE_URL=postgresql+asyncpg://username:password@ep-xxx.us-east-1.aws.neon.tech/dbname?sslmode=require

# Embedding Configuration
EMBEDDING_MODEL=all-MiniLM-L6-v2
EMBEDDING_DIMENSION=384

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application Settings
DEBUG=False
LOG_LEVEL=INFO
```

## API Endpoints

### Textbook Endpoints
- `GET /api/textbook/chapters` - Get all textbook chapters
- `GET /api/textbook/chapters/{chapter_id}` - Get specific chapter content
- `GET /api/textbook/sections/{section_id}` - Get specific section content
- `GET /api/textbook/` - Get complete textbook content

### RAG Endpoints
- `POST /api/rag/query` - Submit a question to the RAG system
- `POST /api/rag/validate` - Validate if a query can be answered from textbook content

### Analytics Endpoints
- `POST /api/analytics/interaction` - Log user interactions
- `GET /api/analytics/stats` - Get interaction statistics

## Deployment

### Frontend (Docusaurus)
Deploy to GitHub Pages or your preferred static hosting service:
1. Build the site: `npm run build`
2. Deploy the `build/` directory to your hosting service

### Backend (FastAPI)
Deploy to a free-tier cloud service like:
- Railway
- Render
- Heroku (with hobby plan)
- Google Cloud Run (with free tier)
- AWS (with free tier)

## Free-Tier Compliance

This implementation is designed to operate within free-tier constraints:
- No GPU usage (using CPU-based embeddings with Sentence Transformers)
- Lightweight architecture minimizing resource usage
- Efficient data storage and retrieval
- Configurable resource limits

## Security

- No personal data storage requirement
- Configurable authentication (not implemented in MVP but designed for future extension)
- Input validation and sanitization
- Rate limiting capabilities (configurable)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Add your license here]