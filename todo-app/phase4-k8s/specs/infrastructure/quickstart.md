# Quickstart Guide: Phase IV Infrastructure

## Overview
This guide provides a quick way to get the Todo Chatbot application running on your local Kubernetes cluster using Minikube and Helm.

## Prerequisites
- Docker Desktop (with minimum 4GB RAM allocated)
- Minikube
- kubectl
- Helm 3
- Gordon (for Docker operations)
- kubectl-ai (for Kubernetes operations)
- kagent (for general DevOps tasks)

## Setup Steps

### 1. Verify Prerequisites
```bash
# Check Docker is running
docker version

# Check Minikube is installed
minikube version

# Check kubectl is installed
kubectl version --client

# Check Helm is installed
helm version
```

### 2. Start Minikube
```bash
# Start Minikube with Docker driver and sufficient resources
minikube start --driver=docker --memory=4096 --cpus=2

# Verify cluster is running
kubectl get nodes
```

### 3. Build Docker Images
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

### 4. Load Images into Minikube
```bash
# Load backend image
minikube image load todo-backend:latest

# Load frontend image
minikube image load todo-frontend:latest
```

### 5. Deploy with Helm
```bash
# Add dependency repositories
helm repo add bitnami https://charts.bitnami.com/bitnami

# Update dependencies
helm dependency update ./helm

# Install the chart
helm install todo-app ./helm/ -f ./helm/values.yaml
```

### 6. Verify Deployment
```bash
# Check all resources
kubectl get all -n todo-app

# Check pod status
kubectl get pods -n todo-app

# Check service endpoints
kubectl get svc -n todo-app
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
# Forward frontend port
kubectl port-forward svc/todo-frontend 3000:3000 -n todo-app

# In another terminal, forward backend port
kubectl port-forward svc/todo-backend 8000:8000 -n todo-app

# Access frontend at http://localhost:3000
# Access backend at http://localhost:8000
```

### Option 3: Using Minikube Service
```bash
# Open frontend in browser
minikube service todo-frontend --namespace todo-app --url

# Get backend URL
minikube service todo-backend --namespace todo-app --url
```

## Troubleshooting

### If Pods are Not Starting
```bash
# Check pod logs
kubectl logs -l app=todo-backend -n todo-app
kubectl logs -l app=todo-frontend -n todo-app

# Describe pod for more details
kubectl describe pod -l app=todo-backend -n todo-app
```

### If Services are Not Accessible
```bash
# Check service configuration
kubectl get svc -n todo-app -o wide

# Check ingress
kubectl get ingress -n todo-app -o wide
```

### Using AI Agents for Troubleshooting
```bash
# Ask kubectl-ai to diagnose issues
kubectl-ai "Why is the backend pod failing?"

# Ask kagent to check logs
kagent "Show logs for the backend service in the todo-app namespace"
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