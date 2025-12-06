 How to Run the Project

  Prerequisites

  - Python 3.11+
  - Node.js 18+
  - Git

  Step-by-Step Setup

  1. Clone the Repository

  git clone <your-repo-url>
  cd Physical-AI-Textbook

  2. Backend Setup (Terminal 1)

  # Navigate to backend
  cd backend

  # Create virtual environment
  python -m venv venv

  # Activate virtual environment
  # On Windows:
  venv\Scripts\activate
  # On Mac/Linux:
  source venv/bin/activate

  # Install dependencies
  pip install -r requirements.txt

  # Create environment file
  cp .env.example .env
  # Edit .env file with your actual configuration

  # Start the backend server
  python -m uvicorn src.main:app --reload

  3. Frontend Setup (Terminal 2)

  # Open a new terminal and navigate to frontend
  cd frontend

  # Install dependencies
  npm install

  # Start the frontend development server
  npm start

  4. Initialize Content (Terminal 3)

  # In another terminal, while backend is running
  cd backend
  source venv/bin/activate  # On Windows: venv\Scripts\activate
  python src/initialize_content.py

  Complete Command Sequence

  Terminal 1 (Backend):

  cd backend
  python -m venv venv
  source venv/bin/activate  # On Windows: venv\Scripts\activate
  pip install -r requirements.txt
  cp .env.example .env
  # Edit .env file as needed
  python -m uvicorn src.main:app --reload

  Terminal 2 (Frontend):

  cd frontend
  npm install
  npm start

  Terminal 3 (Content Initialization):

  cd backend
  source venv/bin/activate  # On Windows: venv\Scripts\activate
  python src/initialize_content.py

  Access the Application

  - Frontend: Open http://localhost:3000 in your browser
  - Backend API: Available at http://localhost:8000
  - API Documentation: Available at http://localhost:8000/docs

  Environment Variables

  Create a .env file in the backend directory with:
  QDRANT_HOST=localhost
  QDRANT_PORT=6333
  DATABASE_URL=postgresql+asyncpg://username:password@localhost/dbname
  EMBEDDING_MODEL=all-MiniLM-L6-v2
  EMBEDDING_DIMENSION=384
  API_HOST=0.0.0.0
  API_PORT=8000
  SECRET_KEY=your-secret-key-here
  DEBUG=True
  LOG_LEVEL=INFO

  Quick Test Commands

  After running the setup:

  1. Verify backend is running: Visit http://localhost:8000/health
  2. Test API: Visit http://localhost:8000/docs for interactive API docs
  3. Use the app: Navigate to http://localhost:3000 and test:
    - Browse textbook chapters
    - Use the chat interface (bottom-right button)
    - Select text and ask questions

  The application will be fully functional with all 6 textbook chapters and the RAG AI assistant ready to answer questions about the content!