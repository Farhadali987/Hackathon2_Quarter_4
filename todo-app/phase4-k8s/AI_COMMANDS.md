# AI Agent Commands for Todo Chatbot Deployment

This document lists the commands to use AI agents (Gordon, kubectl-ai, kagent) for various deployment tasks.

## Gordon Commands (Docker Operations)

### Dockerfile Creation
- `Gordon, create an optimized Dockerfile for the Python FastAPI backend`
- `Gordon, create a multi-stage Dockerfile for the Next.js frontend`
- `Gordon, optimize the backend Dockerfile to reduce image size`

### Docker Image Building
- `Gordon, build the backend image with tag todo-backend:latest`
- `Gordon, build the frontend image with tag todo-frontend:latest`
- `Gordon, scan the backend image for security vulnerabilities`

## kubectl-ai Commands (Kubernetes Operations)

### Deployment Management
- `kubectl-ai, deploy the frontend with 2 replicas and resource limits`
- `kubectl-ai, deploy the backend with 1 replica and appropriate resources`
- `kubectl-ai, scale the frontend to 3 replicas`

### Troubleshooting
- `kubectl-ai, why is the backend pod failing?`
- `kubectl-ai, show me the logs for the frontend pod`
- `kubectl-ai, check the status of all deployments in the todo-app namespace`

### Resource Management
- `kubectl-ai, create a deployment for the todo-backend`
- `kubectl-ai, create a service for the todo-frontend`
- `kubectl-ai, create an ingress for the todo-app`

## kagent Commands (General DevOps Tasks)

### Monitoring
- `kagent, check the logs for the backend service in the todo-app namespace`
- `kagent, monitor resource usage of the todo-app namespace`
- `kagent, show me the current status of all pods`

### Configuration Management
- `kagent, update the database URL in the config`
- `kagent, create a secret for the OpenAI API key`
- `kagent, check the current configuration values`

### General Tasks
- `kagent, what's the status of the cluster?`
- `kagent, run a health check on the todo-app`
- `kagent, backup the current configuration`

## Fallback Commands (When AI Agents Unavailable)

### Docker Operations
- `docker build -f docker/Dockerfile.backend -t todo-backend:latest .`
- `docker build -f docker/Dockerfile.frontend -t todo-frontend:latest .`
- `docker run -p 8000:8000 todo-backend:latest`

### Kubernetes Operations
- `kubectl apply -f manifests/`
- `kubectl get pods`
- `kubectl logs <pod-name>`

### Helm Operations
- `helm install todo-app ./helm/ -f ./helm/values.yaml`
- `helm upgrade todo-app ./helm/ -f ./helm/values.yaml`
- `helm uninstall todo-app`