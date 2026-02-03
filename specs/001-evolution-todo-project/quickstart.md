# Quickstart Guide: Evolution of Todo Project

## Overview
This guide provides quick setup instructions for each phase of the Evolution of Todo project, from the initial console application to the advanced cloud-native implementation.

## Prerequisites
- Git
- Python 3.13+ with pip
- Node.js 18+ with npm/yarn
- Docker Desktop
- Kubernetes CLI (kubectl)
- DigitalOcean CLI (doctl) - for Phase V
- OpenAI API key - for Phase III

## Phase I: Console Application

### Setup
```bash
# Clone the repository
git clone https://github.com/panaversity/hackathon-evolution-of-todo.git
cd hackathon-evolution-of-todo/todo-app/phase1-console

# Install dependencies
pip install -r requirements.txt

# Run the console application
python -m src.todo_app.main --help
```

### Basic Usage
```bash
# Add a new task
python -m src.todo_app.main add "Buy groceries" "Milk, bread, eggs"

# List all tasks
python -m src.todo_app.main list

# Update a task
python -m src.todo_app.main update 1 "Buy weekly groceries" "Milk, bread, eggs, fruits, vegetables"

# Mark a task as complete
python -m src.todo_app.main mark 1 complete

# Delete a task
python -m src.todo_app.main delete 1
```

### Development
```bash
# Run tests
pytest tests/

# Format code
black src/
isort src/
```

## Phase II: Web Application

### Setup
```bash
# Navigate to the web app directory
cd ../phase2-webapp

# Backend setup
cd backend
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your Neon PostgreSQL connection string and Better Auth config

# Run database migrations
alembic upgrade head

# Start the backend
uvicorn app.main:app --reload --port 8000

# Frontend setup (in a new terminal)
cd ../frontend
npm install
npm run dev
```

### Environment Variables
```bash
# backend/.env
DATABASE_URL="postgresql://..."
AUTH_SECRET="your-secret-key"
NEON_DATABASE_URL="your-neon-db-url"
```

```bash
# frontend/.env
NEXT_PUBLIC_API_URL="http://localhost:8000"
```

### Access the Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Backend Docs: http://localhost:8000/docs

## Phase III: AI Chatbot

### Setup
```bash
# Navigate to the AI chatbot directory
cd ../phase3-ai

# Backend setup
cd backend
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your OpenAI API key and Neon DB connection

# Start the AI backend
uvicorn app.main:app --reload --port 8001

# Frontend setup (in a new terminal)
cd ../frontend
npm install
# Configure ChatKit with your OpenAI settings
npm run dev
```

### Environment Variables
```bash
# backend/.env
OPENAI_API_KEY="your-openai-api-key"
DATABASE_URL="your-neon-db-url"
MCP_SERVER_PORT=8080
```

### Start the MCP Tools Server
```bash
# In the backend directory
python -m app.mcp_tools.server
```

## Phase IV: Kubernetes Deployment

### Setup
```bash
# Ensure Docker Desktop is running
# Ensure kubectl is installed and configured

# Navigate to the k8s directory
cd ../phase4-k8s

# Start Minikube
minikube start

# Build Docker images
cd docker
docker-compose build

# Deploy to Minikube
kubectl apply -f manifests/

# Or use Helm
helm install todo-app helm/todo-app/ --values helm/todo-app/values.yaml
```

### Access the Application
```bash
# Get the service URL
minikube service todo-app-frontend --url
```

### Useful Commands
```bash
# View logs
kubectl logs -f deployment/todo-app-backend
kubectl logs -f deployment/todo-app-frontend

# Scale deployments
kubectl scale deployment todo-app-backend --replicas=3

# Check status
kubectl get pods
kubectl get services
kubectl get deployments
```

## Phase V: Advanced Cloud-Native

### Setup
```bash
# Ensure you have DigitalOcean CLI configured
doctl auth init

# Navigate to the cloud-native directory
cd ../phase5-cloud-native

# Provision infrastructure (using Terraform)
cd terraform
terraform init
terraform plan
terraform apply

# Deploy applications to DOKS
cd ../k8s
kubectl apply -f namespaces/
kubectl apply -f dapr/
kubectl apply -f apps/
```

### Dapr Setup
```bash
# Initialize Dapr in your Kubernetes cluster
dapr init -k

# Check Dapr status
dapr status -k
```

### Redpanda Setup
```bash
# Deploy Redpanda to your cluster
kubectl apply -f redpanda/

# Verify Redpanda is running
kubectl get pods -l app=redpanda
```

## Development Workflow

### Using AI Assistance
This project uses AI-assisted development. When implementing features:

1. Create detailed specifications first
2. Use Claude Code for implementation assistance
3. Follow the established architecture patterns
4. Write tests for all new functionality
5. Update documentation as needed

### Reusable Agents
The project includes specialized agents for each phase:

- `phase1-todo-app-implementer`: For console application development
- `fullstack-expert-phase2`: For web application development
- `todo-chatbot-agent`: For AI chatbot implementation
- `minikube-deployer`: For Kubernetes deployment
- `cloud-native-architect`: For advanced cloud patterns

### Running Tests
```bash
# Phase I tests
cd todo-app/phase1-console
pytest

# Phase II tests
cd todo-app/phase2-webapp/backend
pytest
cd ../frontend
npm run test

# Phase III tests
cd todo-app/phase3-ai/backend
pytest

# Phase IV tests
# Kubernetes integration tests
kubectl apply -f test-manifests/
# Run e2e tests
npm run test:e2e

# Phase V tests
# Dapr component tests
dapr components -k
# Integration tests for distributed components
pytest tests/integration/
```

## Troubleshooting

### Common Issues

1. **Database Connection Issues**:
   - Verify your Neon PostgreSQL connection string
   - Check that your database is accessible
   - Run migrations: `alembic upgrade head`

2. **Kubernetes Deployment Failures**:
   - Ensure Minikube/DOKS is running
   - Check image pull secrets if using private registries
   - Verify resource limits are appropriate

3. **AI Chatbot Not Responding**:
   - Verify OpenAI API key is correct
   - Check that MCP tools server is running
   - Ensure backend can connect to OpenAI

### Resetting the Environment
```bash
# Reset Phase I
cd todo-app/phase1-console
# Clear in-memory storage by restarting the application

# Reset Phase II
cd todo-app/phase2-webapp/backend
alembic downgrade base
alembic upgrade head

# Reset Phase IV
kubectl delete namespace todo-app
# Restart Minikube if needed
minikube delete
minikube start
```

## Bonus Features

### Urdu Support
To enable Urdu localization:
```bash
# Set language preference in frontend
export NEXT_PUBLIC_LOCALE=ur
npm run dev
```

### Voice Commands
Voice command support is available in the frontend:
1. Navigate to the voice command interface
2. Click the microphone icon
3. Speak your command (e.g., "Add a task to buy groceries")

### Reusable Agents
To use the specialized agents:
```bash
# Create an agent for a specific task
python -m agents.create --type phase1-todo-app-implementer --task "implement task update functionality"
```

This quickstart guide provides the essential information to get started with each phase of the Evolution of Todo project. For more detailed information, refer to the specific documentation in each phase directory.