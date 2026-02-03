# Quickstart Guide: Phase 5 Advanced Features

## Overview
This guide provides instructions for setting up and running the Physical AI & Humanoid Robotics textbook platform with advanced features including multi-language support, RAG chatbot, and personalized learning.

## Prerequisites
- Python 3.13+
- Node.js 18+ (for Docusaurus)
- Docker and Docker Compose
- Kubernetes cluster (for production deployment)
- PostgreSQL-compatible database (Neon recommended)
- Qdrant vector database
- OpenAI API key

## Environment Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration
```

### 3. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration
```

## Configuration

### Environment Variables
Create `.env` files in both backend and frontend directories with the following variables:

**Backend (.env):**
```env
DATABASE_URL=postgresql://user:password@host:port/database
QDRANT_URL=http://localhost:6333
OPENAI_API_KEY=your_openai_api_key
JWT_SECRET=your_jwt_secret
AUTH_SECRET=your_auth_secret
NEON_DATABASE_URL=your_neon_database_url
```

**Frontend (.env):**
```env
REACT_APP_API_BASE_URL=http://localhost:8000
REACT_APP_AUTH_BASE_URL=http://localhost:8000
```

## Running Locally

### 1. Start Dependencies
```bash
# In the project root
docker-compose up -d
```

### 2. Initialize Database
```bash
# In the backend directory
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python -m src.database.init
```

### 3. Run Backend
```bash
# In the backend directory
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python -m src.main
```

### 4. Run Frontend
```bash
# In the frontend directory
cd frontend
npm start
```

## Running with Docker

### 1. Build Images
```bash
# In the project root
docker-compose build
```

### 2. Start Services
```bash
# In the project root
docker-compose up -d
```

## Running in Kubernetes

### 1. Apply Kubernetes Manifests
```bash
# In the k8s directory
kubectl apply -f k8s/
```

### 2. Verify Deployment
```bash
kubectl get pods
kubectl get services
```

## Key Features Setup

### 1. Multi-language Support
- Add language configurations to the database
- Prepare translated content in the `docs/` directory
- Configure language detection and switching

### 2. RAG Chatbot
- Load textbook content into the vector database
- Configure OpenAI API for question answering
- Set up chat session management

### 3. Personalization
- Configure user preference settings
- Set up progress tracking mechanisms
- Enable difficulty level customization

## API Documentation
The API follows OpenAPI 3.0 specification. Documentation is available at:
- Local: http://localhost:8000/docs
- Interactive: http://localhost:8000/redoc

## Testing
Run the test suite to verify the installation:

```bash
# Backend tests
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
pytest

# Frontend tests
cd frontend
npm test
```

## Troubleshooting

### Common Issues
1. **Database connection errors**: Verify DATABASE_URL in .env
2. **Vector database errors**: Check QDRANT_URL in .env
3. **API key errors**: Ensure OPENAI_API_KEY is set correctly
4. **Port conflicts**: Check if ports 8000 (backend) and 3000 (frontend) are available

### Logs
- Backend logs: Check console output or configured log files
- Frontend logs: Check browser console
- Docker logs: `docker-compose logs -f`

## Next Steps
1. Customize the textbook content in the `docs/` directory
2. Configure authentication providers
3. Set up monitoring and observability
4. Deploy to production environment