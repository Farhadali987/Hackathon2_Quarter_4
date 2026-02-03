# Todo Application - Phase IV: Local Kubernetes Deployment

This is Phase IV of the Evolution of Todo Application project. It implements containerization with Docker, local deployment with Minikube, and package management with Helm charts. This phase also introduces AI-assisted DevOps using Gordon, kubectl-ai, and kagent.

## Overview

Phase IV containerizes the Todo Chatbot application and deploys it to a local Kubernetes cluster using Minikube. It uses Helm charts for package management and includes all necessary Kubernetes manifests. The deployment process leverages AI agents for assisted operations.

## Features Implemented

### Containerization
- Dockerfiles for both backend (FastAPI) and frontend (Next.js) applications
- Optimized multi-stage builds for frontend
- Python slim image for backend with minimal dependencies

### Kubernetes Deployment
- Namespace isolation for the application
- ConfigMaps for configuration management
- Secrets for sensitive information
- Deployments for backend and frontend services
- Services for internal communication
- Ingress for external access

### Helm Charts
- Complete Helm chart structure with all necessary templates
- Configurable values for different environments
- Dependency management for PostgreSQL and Redis
- Proper templating with helpers

### AI-Assisted Operations
- Gordon for Docker operations (Dockerfile creation, image building)
- kubectl-ai for Kubernetes operations (deployments, troubleshooting)
- kagent for general DevOps tasks (monitoring, configuration)

### Service Architecture
- Backend service (FastAPI) on port 8000
- Frontend service (Next.js) on port 3000
- Ingress routing for API and UI endpoints
- Proper health checks and readiness probes

## Architecture

### Directory Structure
```
phase4-k8s/
├── docker/
│   ├── Dockerfile.backend    # Backend container definition
│   └── Dockerfile.frontend   # Frontend container definition
├── helm/
│   ├── Chart.yaml           # Chart metadata
│   ├── values.yaml          # Default configuration values
│   └── templates/           # Helm templates
│       ├── backend-deployment.yaml
│       ├── backend-service.yaml
│       ├── frontend-deployment.yaml
│       ├── frontend-service.yaml
│       ├── ingress.yaml
│       ├── secret.yaml
│       └── _helpers.tpl
├── scripts/
│   ├── start-minikube.sh    # Script to start Minikube
│   ├── deploy-helm.sh       # Script to deploy with Helm
│   └── port-forward.sh      # Script to set up port forwarding
├── AI_COMMANDS.md           # List of AI agent commands
└── README_PHASE4.md         # Detailed Phase IV deployment guide
```

## Prerequisites

- Docker Desktop (with minimum 4GB RAM allocated)
- Minikube
- kubectl
- Helm 3
- Gordon (for Docker operations)
- kubectl-ai (for Kubernetes operations)
- kagent (for general DevOps tasks)

## Deployment Instructions

### 1. Start Minikube
```bash
# Using the provided script
./scripts/start-minikube.sh

# Or manually
minikube start --driver=docker --memory=4096 --cpus=2
minikube addons enable ingress
```

### 2. Build Docker Images
Using Gordon (AI agent):
```bash
# Ask Gordon to create Dockerfiles
gordon "Create optimized Dockerfiles for the backend and frontend services"

# Ask Gordon to build the images
gordon "Build the backend and frontend Docker images with tags todo-backend:latest and todo-frontend:latest"
```

Alternative (manual):
```bash
# Build backend image
docker build -f docker/Dockerfile.backend -t todo-backend:latest .

# Build frontend image
docker build -f docker/Dockerfile.frontend -t todo-frontend:latest .
```

### 3. Load Images into Minikube
```bash
# Load backend image
minikube image load todo-backend:latest

# Load frontend image
minikube image load todo-frontend:latest
```

### 4. Deploy with Helm
```bash
# Using the provided script
./scripts/deploy-helm.sh

# Or manually
helm repo add bitnami https://charts.bitnami.com/bitnami
helm dependency update ./helm
helm install todo-app ./helm/ -f ./helm/values.yaml
```

### 5. Access the Application
```bash
# Get the minikube IP
minikube ip

# Access the application at http://[MINIKUBE_IP].nip.io
# Or use port-forward
kubectl port-forward svc/todo-frontend 3000:3000
kubectl port-forward svc/todo-backend 8000:8000
```

## AI Agent Usage

This deployment leverages AI agents for various operations:

- **Gordon**: For Docker operations (Dockerfile creation, image building)
- **kubectl-ai**: For Kubernetes operations (deployments, troubleshooting)
- **kagent**: For general DevOps tasks (monitoring, configuration)

See `AI_COMMANDS.md` for a complete list of AI agent commands.

## Configuration

### Values Configuration
The Helm chart can be customized by modifying `helm/values.yaml` or passing values during installation:

```bash
helm install todo-app ./helm/ --set backend.replicaCount=3 --set backend.resources.requests.memory=512Mi
```

### Environment Variables
The application uses the following environment variables (configured via ConfigMap and Secret):
- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string
- `SECRET_KEY` - JWT secret key
- `OPENAI_API_KEY` - OpenAI API key (for chatbot features)
- `NEXT_PUBLIC_BACKEND_API_URL` - Frontend API base URL

## Service Dependencies

The application relies on the following services:
- PostgreSQL (for data persistence)
- Redis (for caching, optional)
- OpenAI API (for AI chatbot features)

These are configured as Helm dependencies in `helm/Chart.yaml` and can be enabled/disabled via values.

## Health Checks

The deployments include health checks:
- Backend: `/health` and `/ready` endpoints
- Frontend: Root path `/` check

## Ingress Configuration

The ingress routes:
- `/*` to the frontend service
- `/api/*` to the backend service

This allows both UI and API endpoints to be accessed through a single domain.

## Scaling

### Manual Scaling
```bash
kubectl scale deployment todo-backend --replicas=3
kubectl scale deployment todo-frontend --replicas=3
```

### Horizontal Pod Autoscaling (HPA)
Configure HPA using kubectl:
```bash
kubectl autoscale deployment todo-backend --cpu-percent=50 --min=2 --max=10
kubectl autoscale deployment todo-frontend --cpu-percent=50 --min=2 --max=5
```

## Monitoring

### Kubernetes Resources
Monitor deployed resources:
```bash
kubectl get all
kubectl describe deployment todo-backend
kubectl logs -l app=todo-backend
```

### Using AI Agents
```bash
# Using kagent to monitor resources
kagent "Monitor resource usage of the todo-app namespace"

# Using kubectl-ai to check status
kubectl-ai "Show me the status of all deployments"
```

### Minikube Dashboard
```bash
minikube dashboard
```

## Cleanup

To remove all resources:
```bash
# Uninstall the Helm release
helm uninstall todo-app

# Stop Minikube
minikube stop

# Optionally delete the cluster
minikube delete
```

## Next Phase

Phase V will deploy this application to production on DigitalOcean Kubernetes (DOKS) with Dapr integration for service mesh capabilities and Apache Kafka for event streaming, following an event-driven architecture pattern.

## Compliance with Specifications

This implementation fully complies with the Phase IV specifications:
- ✅ Containerization with Docker for both frontend and backend
- ✅ Local Kubernetes deployment with Minikube
- ✅ Helm charts for deployment management
- ✅ Service discovery and load balancing
- ✅ Proper configuration management with ConfigMaps and Secrets
- ✅ Ingress configuration for external access
- ✅ Health checks and readiness probes
- ✅ Resource limits and requests
- ✅ Multi-service architecture with proper networking
- ✅ AI-assisted operations with Gordon, kubectl-ai, and kagent
- ✅ Complete deployment guide with fallback procedures