# Implementation Plan: Infrastructure for Phase IV

**Branch**: `001-k8s-deployment` | **Date**: 2026-01-02 | **Spec**: [link]
**Input**: Feature specification from `/specs/infrastructure/overview.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of infrastructure for Phase IV: Local Kubernetes Deployment of the Todo Chatbot. It includes containerization with Docker, deployment to Minikube using Helm charts, and leveraging AI agents (Gordon, kubectl-ai, kagent) for assisted operations.

## Technical Context

**Language/Version**: N/A (Infrastructure as Code)
**Primary Dependencies**: Docker Desktop, Minikube, Helm 3, kubectl, Gordon (Docker AI), kubectl-ai, kagent
**Storage**: Kubernetes Persistent Volumes (for PostgreSQL persistence)
**Testing**: Manual verification via port-forward, curl, and UI interaction
**Target Platform**: Local Kubernetes cluster (Minikube)
**Project Type**: Infrastructure as Code (IaC)
**Performance Goals**: Deploy in under 10 minutes, achieve 95% uptime during 1-hour test
**Constraints**: Local only (Minikube + Docker Desktop), AI-assisted operations preferred
**Scale/Scope**: Single cluster deployment for development/testing

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Based on the constitution:
- ✅ Spec-Driven Infrastructure: All infrastructure changes defined in specifications/blueprints before implementation
- ✅ AI-Assisted DevOps: Leverage AI agents (Gordon, kubectl-ai, kagent) for assisted operations
- ✅ Reproducibility on Minikube: Ensure consistent, reproducible deployments across different local environments
- ✅ Zero-cost local development: Utilize local Kubernetes cluster (Minikube) for development and testing
- ✅ Extensibility for Phase V: Design infrastructure with future cloud deployment in mind

### Compliance Verification
- All infrastructure changes are defined in specifications before implementation
- AI agents (Gordon, kubectl-ai, kagent) are integrated into the workflow
- Deployment is reproducible on Minikube across different environments
- Solution uses local resources only (Minikube + Docker Desktop) for zero-cost development
- Architecture is designed to be extensible for cloud deployment in Phase V

## Project Structure

### Documentation (this feature)

```text
specs/infrastructure/
├── overview.md              # High-level requirements
├── docker.md                # Containerization requirements
├── helm.md                  # Helm chart requirements
├── kubernetes.md            # Kubernetes resource requirements
├── ai-agents.md             # AI agent usage requirements
├── testing.md               # Testing requirements
├── plan.md                  # This file (/sp.plan command output)
├── research.md              # Phase 0 output (/sp.plan command)
├── data-model.md            # Phase 1 output (/sp.plan command)
├── quickstart.md            # Phase 1 output (/sp.plan command)
├── contracts/               # Phase 1 output (/sp.plan command)
└── checklists/
    └── requirements.md      # Quality checklist
```

### Source Code (repository root)
```text
.
├── docker/
│   ├── Dockerfile.backend   # Backend container definition
│   └── Dockerfile.frontend  # Frontend container definition
├── helm/
│   ├── Chart.yaml           # Chart metadata
│   ├── values.yaml          # Default configuration values
│   └── templates/           # Helm templates
│       ├── backend-deployment.yaml
│       ├── backend-service.yaml
│       ├── frontend-deployment.yaml
│       ├── frontend-service.yaml
│       ├── ingress.yaml
│       ├── configmap.yaml
│       ├── secret.yaml
│       └── _helpers.tpl
├── manifests/               # Kubernetes manifests (alternative to Helm)
│   ├── 01-namespace.yaml
│   ├── 02-configmap.yaml
│   ├── 03-secret.yaml
│   ├── 04-backend-deployment.yaml
│   ├── 05-backend-service.yaml
│   ├── 06-frontend-deployment.yaml
│   ├── 07-frontend-service.yaml
│   └── 08-ingress.yaml
└── specs/                   # All specifications
    └── infrastructure/
```

**Structure Decision**: Infrastructure as Code with Docker for containerization, Helm for packaging, and Kubernetes for orchestration. AI agents will be used for assisted operations throughout the process.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

## Phase 0: Research & Resolution of Unknowns

### Research Tasks

1. **Docker Desktop Setup Verification**
   - Task: "Verify Docker Desktop is installed and running with sufficient resources allocated"
   - Resolution: Confirm Docker is running and has at least 4GB RAM and 2 CPUs allocated

2. **Minikube Installation and Configuration**
   - Task: "Research best practices for Minikube setup on Windows"
   - Resolution: Determine optimal driver (Docker, Hyper-V, VirtualBox) for the environment

3. **Helm Chart Best Practices**
   - Task: "Find best practices for Helm chart structure and values management"
   - Resolution: Follow standard Helm chart conventions with proper templating

4. **AI Agent Capabilities Research**
   - Task: "Research current capabilities of Gordon, kubectl-ai, and kagent"
   - Resolution: Document what each agent can do and create fallback procedures

### Research Findings

**Decision**: Use Docker driver for Minikube since Docker Desktop is already required
- **Rationale**: Simplifies setup by using the same container runtime
- **Alternatives considered**: Hyper-V, VirtualBox (require additional setup)

**Decision**: Implement a hybrid approach with both Helm charts and raw Kubernetes manifests
- **Rationale**: Helm for easier management, raw manifests as fallback
- **Alternatives considered**: Helm only, raw manifests only

**Decision**: Use official PostgreSQL and Redis Helm charts as dependencies
- **Rationale**: Well-maintained, configurable, and widely used
- **Alternatives considered**: Custom database deployments

## Phase 1: Data Model and Contracts

### Data Model (data-model.md)

**Docker Image Entity**:
- Name: String (e.g., "todo-backend", "todo-frontend")
- Tag: String (e.g., "latest", "v1.0.0")
- BaseImage: String (e.g., "python:3.11-slim", "node:18-alpine")
- BuildContext: String (path to build context)
- Ports: List of integers (e.g., [8000], [3000])
- EnvironmentVariables: Map of key-value pairs

**Kubernetes Deployment Entity**:
- Name: String (e.g., "todo-backend", "todo-frontend")
- Replicas: Integer (default: 1)
- Image: String (e.g., "todo-backend:latest")
- Ports: List of objects with containerPort and protocol
- Resources: Object with requests and limits for CPU and memory
- Environment: List of environment variable definitions
- ConfigMaps: List of ConfigMap references
- Secrets: List of Secret references

**Helm Chart Entity**:
- Name: String (e.g., "todo-app")
- Version: String (semantic version)
- AppVersion: String (application version)
- Dependencies: List of chart dependencies (e.g., PostgreSQL, Redis)
- Values: Map of configurable parameters
- Templates: List of Kubernetes manifest templates

### API Contracts

**Backend API Endpoints** (contracts/backend-openapi.yaml):
- GET /health - Health check endpoint
- GET /api/todos - Retrieve all todos
- POST /api/todos - Create a new todo
- PUT /api/todos/{id} - Update a todo
- DELETE /api/todos/{id} - Delete a todo
- POST /api/chat - Chatbot interaction endpoint

**Frontend API Endpoints** (contracts/frontend-openapi.yaml):
- GET / - Serve frontend application
- GET /api/* - Proxy to backend API

### Quickstart Guide (quickstart.md)

1. **Prerequisites Setup**:
   - Install Docker Desktop
   - Install Minikube
   - Install kubectl
   - Install Helm 3
   - Start Minikube: `minikube start`

2. **Build Docker Images**:
   - Using Gordon: "Gordon, create Dockerfiles for the backend and frontend services"
   - Using Gordon: "Gordon, build the backend and frontend Docker images"

3. **Deploy with Helm**:
   - Add PostgreSQL dependency: `helm repo add bitnami https://charts.bitnami.com/bitnami`
   - Install chart: `helm install todo-app ./helm/ -f ./helm/values.yaml`

4. **Access the Application**:
   - Get Minikube IP: `minikube ip`
   - Access frontend at: `http://[MINIKUBE_IP].nip.io`
   - Or use port-forward: `kubectl port-forward svc/todo-frontend 3000:3000`

## Phase 2: Implementation Plan

### 1. Prerequisites – Docker Desktop, Minikube, Helm, kubectl-ai, kagent, Gordon setup

- Install Docker Desktop with minimum 4GB RAM allocated
- Install Minikube (latest version)
- Install kubectl (matching Kubernetes version)
- Install Helm 3
- Verify Gordon, kubectl-ai, and kagent are accessible
- Start Minikube cluster: `minikube start --driver=docker`

### 2. Containerization Strategy – Use Gordon for Dockerfile generation/build

- Use Gordon to create optimized Dockerfiles for both frontend and backend
- Implement multi-stage builds to reduce image size
- Ensure proper .dockerignore files are in place
- Build images using Gordon with appropriate tagging

### 3. Helm Chart Strategy – Use kubectl-ai or kagent to generate/modify charts

- Create Helm chart structure with proper templates
- Implement configurable parameters for resources, replicas, and environment
- Add PostgreSQL and Redis as dependencies
- Use kubectl-ai or kagent to optimize resource definitions

### 4. Deployment Phases

#### Phase 4.1: Build images (Gordon)
- "Gordon, create an optimized Dockerfile for the Python FastAPI backend"
- "Gordon, create an optimized Dockerfile for the Next.js frontend with multi-stage build"
- "Gordon, build the backend image with tag todo-backend:latest"
- "Gordon, build the frontend image with tag todo-frontend:latest"

#### Phase 4.2: Create Helm charts
- Define templates for deployments, services, ingress, configmaps, and secrets
- Set up value parameters for configurable settings
- Add PostgreSQL and Redis as chart dependencies

#### Phase 4.3: Start Minikube
- `minikube start --driver=docker --memory=4096 --cpus=2`
- Verify cluster is ready: `kubectl get nodes`

#### Phase 4.4: Install Helm releases
- `helm repo add bitnami https://charts.bitnami.com/bitnami`
- `helm dependency update ./helm`
- `helm install todo-app ./helm/ -f ./helm/values.yaml`

#### Phase 4.5: Verify deployment
- Check pod status: `kubectl get pods -n todo-app`
- Check services: `kubectl get svc -n todo-app`
- Test ingress: `minikube service todo-frontend --namespace todo-app`

### 5. AI Agent Workflow

#### Gordon Commands:
- "Gordon, create a multi-stage Dockerfile for the FastAPI backend"
- "Gordon, optimize the frontend Dockerfile to reduce image size"
- "Gordon, build the backend image with security scanning"

#### kubectl-ai Commands:
- "kubectl-ai, deploy the frontend with 2 replicas and resource limits"
- "kubectl-ai, why is the backend pod failing?"
- "kubectl-ai, scale the frontend to 3 replicas"

#### kagent Commands:
- "kagent, check the logs for the backend service"
- "kagent, monitor resource usage of the todo-app namespace"
- "kagent, update the database URL in the config"

### 6. Fallback Plan – If Gordon/kubectl-ai unavailable, use standard CLI

#### If Gordon unavailable:
- Manually create Dockerfiles based on research findings
- Use standard `docker build` commands

#### If kubectl-ai unavailable:
- Manually create Kubernetes manifests
- Use standard `kubectl apply` commands

#### If kagent unavailable:
- Use standard kubectl and system commands for monitoring
- Use standard Docker commands for image management

### 7. Access Methods – port-forward, minikube service, ingress

#### Method 1: Port Forward
- Frontend: `kubectl port-forward svc/todo-frontend 3000:3000 -n todo-app`
- Backend: `kubectl port-forward svc/todo-backend 8000:8000 -n todo-app`

#### Method 2: Minikube Service
- `minikube service todo-frontend --namespace todo-app`

#### Method 3: Ingress
- Get Minikube IP: `minikube ip`
- Access via: `http://[MINIKUBE_IP].nip.io`

### 8. Risks & Mitigations – Port conflicts, resource limits, AI agent availability

#### Risk 1: Insufficient local resources
- **Mitigation**: Document minimum requirements (8GB RAM, 4 CPU cores)
- **Detection**: Monitor system performance during deployment
- **Response**: Reduce replica counts or resource requests temporarily

#### Risk 2: AI agent unavailability
- **Mitigation**: Prepare fallback procedures using standard tools
- **Detection**: Verify agent availability before starting
- **Response**: Switch to manual operations using standard CLIs

#### Risk 3: Port conflicts
- **Mitigation**: Use dynamic port assignment where possible
- **Detection**: Check for "port already in use" errors
- **Response**: Use alternative ports or stop conflicting services

#### Risk 4: Network connectivity issues
- **Mitigation**: Pre-download required images and dependencies
- **Detection**: Check for "pull access denied" or timeout errors
- **Response**: Use local registry or offline installation methods