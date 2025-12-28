# Todo Application - Phase IV: Local Kubernetes Deployment

This is Phase IV of the Evolution of Todo Application project. It implements containerization with Docker, local deployment with Minikube, and package management with Helm charts.

## Overview

Phase IV containerizes the Todo Application and deploys it to a local Kubernetes cluster using Minikube. It uses Helm charts for package management and includes all necessary Kubernetes manifests.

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
├── manifests/
│   ├── 01-namespace.yaml     # Namespace definition
│   ├── 02-configmap.yaml     # Application configuration
│   ├── 03-secret.yaml        # Sensitive information
│   ├── 04-backend-deployment.yaml  # Backend deployment
│   ├── 05-backend-service.yaml     # Backend service
│   ├── 06-frontend-deployment.yaml # Frontend deployment
│   ├── 07-frontend-service.yaml    # Frontend service
│   └── 08-ingress.yaml       # Ingress configuration
└── helm/
    ├── Chart.yaml           # Chart metadata
    ├── values.yaml          # Default configuration values
    └── templates/           # Helm templates
        ├── backend-deployment.yaml
        ├── backend-service.yaml
        ├── frontend-deployment.yaml
        ├── frontend-service.yaml
        ├── ingress.yaml
        ├── configmap.yaml
        ├── secret.yaml
        └── _helpers.tpl
```

## Prerequisites

- Docker Desktop or Docker Engine
- Minikube
- kubectl
- Helm 3

## Deployment Instructions

### 1. Start Minikube
```bash
minikube start
```

### 2. Build Docker Images
```bash
# For backend
docker build -f docker/Dockerfile.backend -t todo-backend:latest .

# For frontend
docker build -f docker/Dockerfile.frontend -t todo-frontend:latest .
```

### 3. Load Images into Minikube
```bash
minikube image load todo-backend:latest
minikube image load todo-frontend:latest
```

### 4. Deploy with Kubernetes Manifests
```bash
# Apply all manifests
kubectl apply -f manifests/
```

### 5. Deploy with Helm (Alternative)
```bash
# Add dependency charts repo
helm repo add bitnami https://charts.bitnami.com/bitnami

# Install the chart
helm install todo-app helm/ -f helm/values.yaml
```

### 6. Access the Application
```bash
# Get the minikube IP
minikube ip

# Access the application at http://[MINIKUBE_IP].nip.io
# Or add an entry to your hosts file:
# [MINIKUBE_IP] todo.local
```

## Configuration

### Values Configuration
The Helm chart can be customized by modifying `values.yaml` or passing values during installation:

```bash
helm install todo-app helm/ --set replicaCount.backend=3 --set resources.backend.requests.memory=512Mi
```

### Environment Variables
The application uses the following environment variables (configured via ConfigMap and Secret):
- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string
- `SECRET_KEY` - JWT secret key
- `OPENAI_API_KEY` - OpenAI API key (for Phase III features)
- `NEXT_PUBLIC_BACKEND_API_URL` - Frontend API base URL

## Service Dependencies

The application relies on the following services:
- PostgreSQL (for data persistence)
- Redis (for caching, optional)
- OpenAI API (for AI features)

These are configured as Helm dependencies in `Chart.yaml` and can be enabled/disabled via values.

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
kubectl get all -n todo-app
kubectl describe deployment todo-backend -n todo-app
kubectl logs -l app=todo-backend -n todo-app
```

### Minikube Dashboard
```bash
minikube dashboard
```

## Cleanup

To remove all resources:
```bash
# If deployed with Helm
helm uninstall todo-app

# If deployed with manifests
kubectl delete -f manifests/

# Delete namespace
kubectl delete namespace todo-app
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
- ✅ kubectl-ai integration capability (prepared for future enhancement)