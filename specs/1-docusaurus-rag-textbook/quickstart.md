# Quickstart Guide: Docusaurus RAG Textbook

## Development Setup

### Prerequisites
- Node.js 18+ for Docusaurus frontend
- Python 3.11+ for FastAPI backend
- Docker (for local Qdrant and Neon setup)
- Git

### Frontend Setup (Docusaurus)
1. Navigate to the frontend directory: `cd frontend`
2. Install dependencies: `npm install`
3. Start development server: `npm start`
4. Access the textbook at `http://localhost:3000`

### Backend Setup (FastAPI)
1. Navigate to the backend directory: `cd backend`
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Start the API server: `uvicorn src.main:app --reload`
6. API documentation available at `http://localhost:8000/docs`

### Database Setup
1. For local development, start Qdrant with Docker: `docker-compose up -d`
2. For Neon Postgres, create a free-tier account and update environment variables

### Environment Variables
Create `.env` files in both frontend and backend with required configuration:
- Backend: `NEON_DATABASE_URL`, `QDRANT_URL`, `EMBEDDING_MODEL`
- Frontend: `API_BASE_URL`

## Running the Full System
1. Start Qdrant: `docker-compose up -d`
2. Start backend: `cd backend && uvicorn src.main:app --reload`
3. Start frontend: `cd frontend && npm start`
4. Access the textbook at `http://localhost:3000`

## Content Management
- Textbook content is stored in `frontend/docs/` in Docusaurus format
- After adding/changing content, re-run the embedding pipeline to update the vector database
- Use the content processing script: `python backend/src/utils/process_content.py`

## Testing
- Backend tests: `cd backend && pytest`
- Frontend tests: `cd frontend && npm test`
- Integration tests: `cd backend && pytest tests/integration/`

## Deployment
- Frontend: Deploy to GitHub Pages using the provided GitHub Actions workflow
- Backend: Deploy to free-tier platform (Railway, Render, etc.) with environment configuration