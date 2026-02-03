# Infrastructure Specification: Helm Chart

**Feature Branch**: `001-k8s-deployment`
**Created**: 2026-01-02
**Status**: Draft
**Input**: User description: "Execute /sp.specify to create infrastructure specifications for Phase IV. Reference: - @constitution.md (Phase IV) - Previous phases' specs (especially @specs/architecture.md from Phase III) Output the full content of these blueprint/spec files: 1. specs/infrastructure/overview.md – Phase IV goals, local deployment scope 2. specs/infrastructure/docker.md – Containerization requirements for frontend and backend - Base images, ports, env vars, multi-stage builds 3. specs/infrastructure/helm.md – Helm chart structure and values - Releases: todo-frontend, todo-backend, postgres (or neon proxy if needed) - Replicas, resources, env secrets 4. specs/infrastructure/kubernetes.md – Desired cluster state - Deployments, Services (ClusterIP/NodePort), Ingress (minikube), ConfigMaps/Secrets 5. specs/infrastructure/ai-agents.md – Expected usage of Gordon, kubectl-ai, kagent - Example commands and outcomes 6. specs/infrastructure/testing.md – Local testing plan (port-forward, curl, chatbot interaction) Use markdown tables for ports, env vars, resource limits. Make specs unambiguous and AI-agent friendly."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create Helm Chart for Todo Application (Priority: P1)

As a DevOps engineer, I want to create a Helm chart for the Todo application so that I can package and deploy all Kubernetes resources together.

**Why this priority**: Helm charts are the standard way to package and deploy applications on Kubernetes.

**Independent Test**: The Helm chart can be installed on a Kubernetes cluster, creating all necessary resources for the Todo application.

**Acceptance Scenarios**:

1. **Given** a Kubernetes cluster is available, **When** I run `helm install todo-app ./helm`, **Then** all required resources are created and the application is accessible.
2. **Given** the Helm chart exists, **When** I run `helm lint ./helm`, **Then** no validation errors are reported.
3. **Given** the application is deployed with Helm, **When** I run `helm status todo-app`, **Then** the status shows all resources are healthy.

---

### User Story 2 - Configure Helm Values (Priority: P2)

As a DevOps engineer, I want to configure Helm values for different deployment environments so that I can customize deployments without modifying templates.

**Why this priority**: Different environments (dev, staging, prod) require different configurations.

**Independent Test**: Helm values can be overridden to customize the deployment for different environments.

**Acceptance Scenarios**:

1. **Given** the Helm chart exists, **When** I run `helm install todo-app ./helm --set replicaCount.backend=3`, **Then** the backend deployment has 3 replicas.
2. **Given** the Helm chart exists, **When** I run `helm install todo-app ./helm -f custom-values.yaml`, **Then** the deployment uses values from the custom file.

---

### User Story 3 - Include Dependencies in Helm Chart (Priority: P3)

As a DevOps engineer, I want to include PostgreSQL and Redis as dependencies in the Helm chart so that the application has all required services.

**Why this priority**: The Todo Chatbot application requires database and caching services to function properly.

**Independent Test**: Installing the Helm chart also deploys PostgreSQL and Redis if configured as dependencies.

**Acceptance Scenarios**:

1. **Given** the Helm chart with PostgreSQL dependency, **When** I install the chart, **Then** PostgreSQL is also deployed.
2. **Given** the Helm chart with Redis dependency, **When** I install the chart, **Then** Redis is also deployed if enabled.

### Edge Cases

- What happens when a dependency is not available in the configured repository?
- How does the system handle version conflicts between dependencies?
- What if the Kubernetes cluster doesn't have enough resources for the requested configuration?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST create a Helm chart that packages all Kubernetes resources for the Todo application
- **FR-002**: System MUST support configurable replica counts for frontend and backend deployments
- **FR-003**: Users MUST be able to override default values during installation
- **FR-004**: System MUST include PostgreSQL as a dependency in the Helm chart
- **FR-005**: System MUST include Redis as an optional dependency in the Helm chart
- **FR-006**: System MUST support configurable resource limits and requests for all deployments

### Key Entities *(include if feature involves data)*

- **Helm Chart**: Package containing Kubernetes manifests and templates
- **Helm Release**: Instance of a chart deployed to a Kubernetes cluster
- **Helm Values**: Configuration parameters for customizing chart deployments
- **Helm Template**: Go template files that generate Kubernetes manifests

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Helm chart installs successfully on a fresh Kubernetes cluster in under 5 minutes
- **SC-002**: All resources defined in the chart are created and in a healthy state
- **SC-003**: Custom values can be applied to override default configurations
- **SC-004**: Dependencies (PostgreSQL, Redis) are deployed when enabled
- **SC-005**: Helm upgrade and rollback operations work correctly

## Helm Chart Structure

```
helm/
├── Chart.yaml          # Chart metadata
├── values.yaml         # Default configuration values
├── charts/             # Dependency charts
└── templates/          # Kubernetes manifest templates
    ├── NOTES.txt
    ├── _helpers.tpl
    ├── backend-deployment.yaml
    ├── backend-service.yaml
    ├── frontend-deployment.yaml
    ├── frontend-service.yaml
    ├── ingress.yaml
    ├── configmap.yaml
    └── secret.yaml
```

## Release Configuration

| Release Name | Component | Default Replicas | Resource Requests | Resource Limits |
|--------------|-----------|------------------|-------------------|-----------------|
| todo-backend | Backend service | 1 | 100m CPU, 128Mi memory | 500m CPU, 512Mi memory |
| todo-frontend | Frontend service | 1 | 50m CPU, 64Mi memory | 200m CPU, 256Mi memory |
| postgresql | PostgreSQL database | 1 | 100m CPU, 256Mi memory | 500m CPU, 512Mi memory |
| redis | Redis cache | 0 (disabled) | 50m CPU, 64Mi memory | 200m CPU, 128Mi memory |

## Environment Variables

| Service | Variable | Purpose | Source | Required |
|---------|----------|---------|---------|----------|
| Backend | DATABASE_URL | Connection string for PostgreSQL | Secret/Values | Yes |
| Backend | REDIS_URL | Connection string for Redis | Secret/Values | No |
| Backend | SECRET_KEY | JWT secret key | Secret | Yes |
| Backend | OPENAI_API_KEY | OpenAI API key for chatbot | Secret | Yes |
| Frontend | NEXT_PUBLIC_BACKEND_API_URL | Base URL for backend API | ConfigMap/Values | Yes |