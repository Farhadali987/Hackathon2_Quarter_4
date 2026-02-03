# Quickstart Guide: AI-Powered Todo Chatbot

**Feature**: AI-Powered Todo Chatbot
**Date**: 2026-01-27
**Status**: Complete

## Overview

This guide provides step-by-step instructions for setting up the Phase III Todo AI Chatbot development environment. Follow these instructions to get the application running locally.

## Prerequisites

### Required Software

- **Python 3.11+**: Backend and MCP server
  ```bash
  python --version  # Should be 3.11 or higher
  ```

- **Node.js 18+**: Frontend
  ```bash
  node --version  # Should be 18.0.0 or higher
  npm --version   # Should be 9.0.0 or higher
  ```

- **PostgreSQL Client**: Database access
  ```bash
  psql --version  # Should be 15.0 or higher
  ```

- **Git**: Version control
  ```bash
  git --version
  ```

### Required Accounts

- **Neon PostgreSQL**: Cloud database (https://neon.tech)
- **OpenAI API**: AI agent (https://platform.openai.com)
- **Better Auth**: Authentication (https://www.better-auth.com)

## Project Structure

```text
phase3-ai/
├── backend/          # FastAPI backend
├── frontend/         # React/ChatKit frontend
├── mcp/              # MCP server
└── specs/            # Documentation and specs
```

## Step 1: Clone Repository

```bash
# Clone the repository
git clone <repository-url>
cd phase3-ai

# Checkout the feature branch
git checkout 002-ai-chatbot
```

## Step 2: Database Setup

### Create Neon PostgreSQL Database

1. Sign up at https://neon.tech
2. Create a new project: "todo-chatbot-dev"
3. Copy the connection string (format: `postgresql://user:password@host/database`)

### Run Database Migrations

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set database URL
export DATABASE_URL="postgresql://user:password@host/database"

# Run migrations
alembic upgrade head

# Verify tables created
psql $DATABASE_URL -c "\dt"
# Should show: tasks, conversations, messages
```

### Seed Development Data (Optional)

```bash
# Run seed script
python scripts/seed_dev_data.py

# This creates:
# - Test user account
# - Sample tasks
# - Sample conversation
```

## Step 3: Backend Setup

### Configure Environment Variables

Create `.env` file in `backend/` directory:

```bash
# Database
DATABASE_URL=postgresql://user:password@host/database
DATABASE_POOL_SIZE=10
DATABASE_MAX_OVERFLOW=20

# OpenAI
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_MAX_TOKENS=4000

# Better Auth
BETTER_AUTH_SECRET=your-secret-key-here
BETTER_AUTH_ISSUER=https://auth.example.com
BETTER_AUTH_AUDIENCE=todo-chatbot-api

# Application
APP_ENV=development
LOG_LEVEL=DEBUG
CORS_ORIGINS=http://localhost:3000

# MCP Server
MCP_SERVER_URL=http://localhost:8001
```

### Install Dependencies

```bash
cd backend

# Activate virtual environment (if not already active)
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import fastapi; import openai; import sqlalchemy; print('All dependencies installed')"
```

### Run Backend Server

```bash
# Development mode with auto-reload
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Server should start at http://localhost:8000
# API docs available at http://localhost:8000/docs
```

### Verify Backend

```bash
# Health check
curl http://localhost:8000/health

# Expected response:
# {"status": "healthy", "database": "connected"}
```

## Step 4: MCP Server Setup

### Configure Environment Variables

Create `.env` file in `mcp/` directory:

```bash
# Database
DATABASE_URL=postgresql://user:password@host/database

# Application
APP_ENV=development
LOG_LEVEL=DEBUG
MCP_SERVER_PORT=8001
```

### Install Dependencies

```bash
cd mcp

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt
```

### Run MCP Server

```bash
# Development mode
python mcp_server.py

# Server should start at http://localhost:8001
```

### Verify MCP Server

```bash
# List available tools
curl http://localhost:8001/tools

# Expected response:
# {"tools": ["add_task", "list_tasks", "complete_task", "delete_task", "update_task"]}
```

## Step 5: Frontend Setup

### Configure Environment Variables

Create `.env.local` file in `frontend/` directory:

```bash
# API
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_API_TIMEOUT=30000

# Better Auth
NEXT_PUBLIC_AUTH_URL=https://auth.example.com
NEXT_PUBLIC_AUTH_CLIENT_ID=your-client-id

# Application
NEXT_PUBLIC_APP_ENV=development
```

### Install Dependencies

```bash
cd frontend

# Install npm packages
npm install

# Verify installation
npm list --depth=0
```

### Run Frontend Server

```bash
# Development mode with hot reload
npm run dev

# Server should start at http://localhost:3000
```

### Verify Frontend

1. Open browser: http://localhost:3000
2. You should see the landing page
3. Click "Sign In" to test authentication
4. After login, you should see the chat interface

## Step 6: Run All Services

### Option 1: Manual (Separate Terminals)

**Terminal 1 - Backend**:
```bash
cd backend
source venv/bin/activate
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - MCP Server**:
```bash
cd mcp
source venv/bin/activate
python mcp_server.py
```

**Terminal 3 - Frontend**:
```bash
cd frontend
npm run dev
```

### Option 2: Docker Compose (Recommended)

```bash
# From project root
docker-compose up

# All services start automatically:
# - Backend: http://localhost:8000
# - MCP Server: http://localhost:8001
# - Frontend: http://localhost:3000
# - PostgreSQL: localhost:5432 (if using local DB)
```

### Option 3: Development Script

```bash
# From project root
./scripts/dev.sh

# This script:
# - Checks prerequisites
# - Starts all services
# - Monitors logs
# - Handles graceful shutdown
```

## Step 7: Testing the Application

### Manual Testing

1. **Open Application**: http://localhost:3000
2. **Sign In**: Use test credentials or create account
3. **Test Task Creation**:
   - Type: "Add buy milk"
   - Verify: Task created confirmation
4. **Test Task Listing**:
   - Type: "Show my tasks"
   - Verify: Task list displayed
5. **Test Task Completion**:
   - Type: "Mark buy milk as done"
   - Verify: Task marked complete
6. **Test Task Deletion**:
   - Type: "Delete buy milk"
   - Verify: Confirmation prompt, then deletion

### Automated Testing

**Backend Tests**:
```bash
cd backend
pytest tests/ -v --cov=src --cov-report=html

# Coverage report: htmlcov/index.html
```

**MCP Server Tests**:
```bash
cd mcp
pytest tests/ -v --cov=. --cov-report=html
```

**Frontend Tests**:
```bash
cd frontend
npm test

# E2E tests
npm run test:e2e
```

**Integration Tests**:
```bash
# From project root
pytest tests/integration/ -v
```

## Step 8: Development Workflow

### Making Changes

1. **Create Feature Branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make Changes**: Edit code in `backend/`, `mcp/`, or `frontend/`

3. **Run Tests**:
   ```bash
   # Backend
   cd backend && pytest tests/

   # Frontend
   cd frontend && npm test
   ```

4. **Commit Changes**:
   ```bash
   git add .
   git commit -m "feat: your feature description"
   ```

5. **Push and Create PR**:
   ```bash
   git push origin feature/your-feature-name
   # Create PR on GitHub
   ```

### Database Migrations

**Create New Migration**:
```bash
cd backend
alembic revision --autogenerate -m "Add new column to tasks"
```

**Apply Migration**:
```bash
alembic upgrade head
```

**Rollback Migration**:
```bash
alembic downgrade -1
```

### Debugging

**Backend Debugging**:
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG

# Run with debugger
python -m debugpy --listen 5678 --wait-for-client -m uvicorn src.main:app --reload
```

**Frontend Debugging**:
- Use browser DevTools (F12)
- React DevTools extension
- Network tab for API calls

**Database Debugging**:
```bash
# Connect to database
psql $DATABASE_URL

# View recent queries
SELECT * FROM pg_stat_activity;

# Explain query plan
EXPLAIN ANALYZE SELECT * FROM tasks WHERE user_id = '...';
```

## Troubleshooting

### Backend Won't Start

**Issue**: `ModuleNotFoundError: No module named 'fastapi'`
**Solution**:
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

**Issue**: `Database connection failed`
**Solution**:
- Verify DATABASE_URL in `.env`
- Check Neon PostgreSQL is accessible
- Test connection: `psql $DATABASE_URL`

### MCP Server Won't Start

**Issue**: `Port 8001 already in use`
**Solution**:
```bash
# Find process using port
lsof -i :8001  # macOS/Linux
netstat -ano | findstr :8001  # Windows

# Kill process
kill -9 <PID>  # macOS/Linux
taskkill /PID <PID> /F  # Windows
```

### Frontend Won't Start

**Issue**: `npm ERR! missing script: dev`
**Solution**:
```bash
cd frontend
npm install
npm run dev
```

**Issue**: `API calls failing with CORS error`
**Solution**:
- Verify CORS_ORIGINS in backend `.env`
- Should include `http://localhost:3000`
- Restart backend server

### Authentication Issues

**Issue**: `401 Unauthorized` on API calls
**Solution**:
- Verify Better Auth configuration
- Check JWT token in browser DevTools (Application > Local Storage)
- Test token: `curl -H "Authorization: Bearer <token>" http://localhost:8000/api/chat`

### Database Issues

**Issue**: `relation "tasks" does not exist`
**Solution**:
```bash
cd backend
alembic upgrade head
```

**Issue**: `too many connections`
**Solution**:
- Reduce DATABASE_POOL_SIZE in `.env`
- Check for connection leaks in code
- Restart database

## Next Steps

1. **Read Documentation**:
   - Architecture: `specs/002-ai-chatbot/plan.md`
   - Data Model: `specs/002-ai-chatbot/data-model.md`
   - API Contracts: `specs/002-ai-chatbot/contracts/`

2. **Explore Codebase**:
   - Backend: `backend/src/`
   - MCP Tools: `mcp/tools/`
   - Frontend: `frontend/src/`

3. **Run Tests**:
   - Unit tests: `pytest tests/unit/`
   - Integration tests: `pytest tests/integration/`
   - E2E tests: `npm run test:e2e`

4. **Start Development**:
   - Pick a task from `specs/002-ai-chatbot/tasks.md`
   - Create feature branch
   - Implement, test, commit, push

## Useful Commands

```bash
# Backend
cd backend && uvicorn src.main:app --reload  # Start backend
cd backend && pytest tests/ -v               # Run tests
cd backend && alembic upgrade head           # Run migrations

# MCP Server
cd mcp && python mcp_server.py               # Start MCP server
cd mcp && pytest tests/ -v                   # Run tests

# Frontend
cd frontend && npm run dev                   # Start frontend
cd frontend && npm test                      # Run tests
cd frontend && npm run build                 # Build for production

# Database
psql $DATABASE_URL                           # Connect to database
alembic revision --autogenerate -m "msg"     # Create migration
alembic upgrade head                         # Apply migrations

# Docker
docker-compose up                            # Start all services
docker-compose down                          # Stop all services
docker-compose logs -f backend               # View backend logs
```

## Support

- **Documentation**: `specs/002-ai-chatbot/`
- **Issues**: GitHub Issues
- **Slack**: #todo-chatbot-dev
- **Email**: dev-team@example.com
