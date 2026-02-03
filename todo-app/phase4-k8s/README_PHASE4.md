# Phase IV: Local Kubernetes Deployment

This document provides a step-by-step guide for deploying the Todo Chatbot application to a local Kubernetes cluster using Minikube and Helm.

## Overview

Phase IV containerizes the Todo Chatbot application and deploys it to a local Kubernetes cluster using Minikube. It uses Helm charts for package management and includes all necessary Kubernetes manifests.

## Prerequisites

- Docker Desktop (with minimum 4GB RAM allocated)
- Minikube
- kubectl
- Helm 3
- Gordon (for Docker operations)
- kubectl-ai (for Kubernetes operations)
- kagent (for general DevOps tasks)

## Deployment Steps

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

### 5. Verify Deployment

```bash
# Check all resources
kubectl get all -n default

# Check pod status
kubectl get pods

# Check service endpoints
kubectl get svc
```

## Access the Application

### Option 1: Using Ingress
```bash
# Get Minikube IP
minikube ip

# Access the application at http://[MINIKUBE_IP].nip.io
# Example: If Minikube IP is 192.168.49.2, access http://192.168.49.2.nip.io
```

### Option 2: Using Port Forward
```bash
# Using the provided script
./scripts/port-forward.sh

# Or manually
kubectl port-forward svc/todo-frontend 3000:3000
kubectl port-forward svc/todo-backend 8000:8000
```

### Option 3: Using Minikube Service
```bash
# Open frontend in browser
minikube service todo-frontend --url

# Get backend URL
minikube service todo-backend --url
```

## AI Agent Usage

This deployment leverages AI agents for various operations:

- **Gordon**: For Docker operations (Dockerfile creation, image building)
- **kubectl-ai**: For Kubernetes operations (deployments, troubleshooting)
- **kagent**: For general DevOps tasks (monitoring, configuration)

See `AI_COMMANDS.md` for a complete list of AI agent commands.

## Troubleshooting

### If Pods are Not Starting
```bash
# Check pod logs
kubectl logs -l app=todo-backend
kubectl logs -l app=todo-frontend

# Describe pod for more details
kubectl describe pod -l app=todo-backend
```

### If Services are Not Accessible
```bash
# Check service configuration
kubectl get svc -o wide

# Check ingress
kubectl get ingress -o wide
```

### Using AI Agents for Troubleshooting
```bash
# Ask kubectl-ai to diagnose issues
kubectl-ai "Why is the backend pod failing?"

# Ask kagent to check logs
kagent "Show logs for the backend service"
```

## Cleanup

```bash
# Uninstall the Helm release
helm uninstall todo-app

# Stop Minikube
minikube stop

# Optionally delete the cluster
minikube delete
```

## Configuration

The deployment can be customized by modifying `helm/values.yaml` or passing values during installation:

```bash
helm install todo-app ./helm/ --set backend.replicaCount=3 --set backend.resources.requests.memory=512Mi
```

## Architecture

The deployed application consists of:

- Frontend: Next.js application serving the UI
- Backend: FastAPI application handling API requests and chatbot logic
- PostgreSQL: Database for storing todos and user data
- Redis: Optional caching layer (disabled by default)
- Ingress: Routing for external access

## Fallback Procedures

If AI agents are unavailable, use the standard CLI tools:

- Docker: Use `docker` commands directly
- Kubernetes: Use `kubectl` commands directly
- Helm: Use `helm` commands directly