# Evolution of Todo Application - Quickstart Guide

## Overview

This quickstart guide provides instructions for setting up and running the Evolution of Todo Application. The project is structured in five phases, each building upon the previous one. This guide covers the initial setup and how to run each phase.

## Prerequisites

- Python 3.11+
- Node.js 18+ and npm
- Docker and Docker Compose
- Kubernetes (Minikube for local development)
- Git
- OpenAI API key (for Phase III+)

## Initial Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd todo-app
```

### 2. Install Dependencies

#### Backend Dependencies

```bash
cd todo-app/phase2-webapp/backend
pip install -r requirements.txt
```

#### Frontend Dependencies

```bash
cd todo-app/phase2-webapp/frontend
npm install
```

### 3. Environment Configuration

Create a `.env` file in the backend directory with the following variables:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/todo_db
JWT_SECRET=your-super-secret-jwt-key
OPENAI_API_KEY=your-openai-api-key
NEON_DATABASE_URL=your-neon-database-url
```

## Phase I: In-Memory Python Console App

### Run the Console Application

```bash
cd todo-app/phase1-console/src
python todo_app.py
```

### Features
- Add, list, complete, and delete todos
- Filter todos by status and priority
- Set due dates and tags
- Unit tests available in `test_todo_app.py`

## Phase II: Full-Stack Web App

### Backend Setup

```bash
cd todo-app/phase2-webapp/backend
pip install -r requirements.txt
```

### Frontend Setup

```bash
cd todo-app/phase2-webapp/frontend
npm install
```

### Run the Application

#### Backend

```bash
cd todo-app/phase2-webapp/backend
uvicorn src.main:app --reload --port 8000
```

#### Frontend

```bash
cd todo-app/phase2-webapp/frontend
npm run dev
```

### Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Phase III: AI Todo Chatbot

### Setup AI Components

```bash
cd todo-app/phase3-ai
pip install -r requirements.txt
```

### Run the AI-Enhanced Backend

```bash
cd todo-app/phase3-ai/backend
uvicorn src.main:app --reload --port 8000
```

### AI Features
- Natural language processing for todo commands
- Voice command processing
- AI-powered suggestions
- MCP (Model Context Protocol) integration

## Phase IV: Local Kubernetes Deployment

### Prerequisites

- Docker Desktop with Kubernetes enabled OR Minikube
- Helm 3+

### Deploy to Local Kubernetes

```bash
cd todo-app/phase4-k8s
minikube start
kubectl apply -f manifests/
# OR using Helm
helm install todo-app helm/
```

### Access the Application

```bash
minikube service frontend --url
```

## Phase V: Cloud-Native Event-Driven System

### Prerequisites

- DigitalOcean account with DOKS cluster
- Kafka cluster (can be Aiven, Confluent Cloud, or self-hosted)
- Dapr installed and configured

### Deploy to Production

```bash
# Configure kubectl to point to DOKS cluster
doctl kubernetes cluster kubeconfig save <cluster-name>

# Deploy with Dapr
kubectl apply -f todo-app/phase5-cloud-native/dapr/
kubectl apply -f todo-app/phase5-cloud-native/manifests/
```

## Development Commands

### Running Tests

#### Phase I Tests

```bash
cd todo-app/phase1-console/src
python -m pytest test_todo_app.py -v
```

#### Phase II Tests

```bash
# Backend tests
cd todo-app/phase2-webapp/backend
python -m pytest src/ -v

# Frontend tests
cd todo-app/phase2-webapp/frontend
npm run test
```

### Building Docker Images

```bash
cd todo-app/phase4-k8s/docker
docker build -f Dockerfile.backend -t todo-backend:latest .
docker build -f Dockerfile.frontend -t todo-frontend:latest .
```

### Running with Docker Compose

```bash
cd todo-app/phase4-k8s
docker-compose up -d
```

## Troubleshooting

### Common Issues

1. **Database Connection Issues**
   - Ensure PostgreSQL is running
   - Check database URL in environment variables
   - Run database migrations if needed

2. **Frontend-Backend Communication**
   - Verify backend is running on the expected port
   - Check CORS settings in backend configuration
   - Ensure API endpoints are correctly configured

3. **AI Service Not Responding**
   - Verify OpenAI API key is correctly set
   - Check network connectivity to OpenAI
   - Review AI service logs for errors

### Useful Commands

```bash
# Check all running pods (Kubernetes)
kubectl get pods

# View logs for a specific pod
kubectl logs <pod-name>

# Port forward to access services locally
kubectl port-forward service/backend-api 8000:8000

# Check Dapr sidecar status
kubectl get pods -l app=backend-api-dapr
dapr status -k
```

## Next Steps

1. Explore the detailed documentation in each phase directory
2. Review the API specifications in the `specs/api/` directory
3. Check the architecture documentation in the `specs/` directory
4. Review the deployment configurations in the `phase4-k8s/` and `phase5-cloud-native/` directories