# Local Infrastructure Specification

## Overview

This document defines the local infrastructure requirements for Phase IV of the Evolution of Todo project. The focus is on containerizing the application and deploying it locally using Minikube, with Helm charts for orchestration and Gordon/kubectl-ai for enhanced command-line operations.

## Containerization Requirements

### 1. Docker Images
- **Frontend Image**: Containerized Next.js application
  - Base image: Node.js LTS
  - Multi-stage build for optimized production image
  - Environment-specific configurations
  - Health check endpoints

- **Backend Image**: Containerized FastAPI application
  - Base image: Python 3.11+ slim
  - Multi-stage build with dependency caching
  - Environment-specific configurations
  - Health check endpoints

- **Database Migration Image**: Container for database schema updates
  - Includes migration tools and scripts
  - Runs as init container before main services

### 2. Dockerfile Specifications

#### Frontend Dockerfile
```dockerfile
# Multi-stage build for Next.js frontend
FROM node:18-alpine AS deps
WORKDIR /app
COPY package.json yarn.lock ./
RUN yarn install --frozen-lockfile

FROM node:18-alpine AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN yarn build

FROM node:18-alpine AS runner
WORKDIR /app
ENV NODE_ENV production
COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./  
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static
USER nextjs
EXPOSE 3000
CMD ["node", "server.js"]
```

#### Backend Dockerfile
```dockerfile
# Multi-stage build for FastAPI backend
FROM python:3.11-slim as base
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

FROM base as deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM base as runtime
COPY --from=deps /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY . .
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 3. Multi-container Configuration
- **docker-compose.yml** for local development
- **Environment variables** for configuration
- **Volume mounts** for persistent data during development
- **Network configuration** for inter-service communication

## Kubernetes Deployment Requirements

### 1. Minikube Setup
- **Version**: Latest stable Minikube version
- **Resources**: Minimum 4GB RAM, 2 CPU cores
- **Addons**: Enable ingress, metrics-server, dashboard
- **Storage**: Configure persistent volumes for data persistence
- **Networking**: Configure ingress controller for external access

### 2. Service Architecture
- **Frontend Service**: Next.js application exposed via ingress
- **Backend Service**: FastAPI application with internal cluster IP
- **Database Service**: PostgreSQL (Neon connection) or local Postgres
- **Monitoring Service**: Prometheus and Grafana for metrics
- **Logging Service**: ELK stack or alternative logging solution

### 3. Deployment Configuration
- **Replica Sets**: Minimum 1 replica for development, configurable for testing
- **Resource Limits**: CPU and memory requests/limits for each service
- **Health Checks**: Liveness and readiness probes for all services
- **Auto-scaling**: HPA configuration for load-based scaling

## Helm Chart Requirements

### 1. Chart Structure
```
charts/todo-app/
├── Chart.yaml
├── values.yaml
├── values-dev.yaml
├── values-prod.yaml
├── templates/
│   ├── NOTES.txt
│   ├── _helpers.tpl
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── ingress.yaml
│   ├── configmap.yaml
│   ├── secret.yaml
│   ├── pvc.yaml
│   └── hpa.yaml
└── ci/
    └── ...
```

### 2. Template Specifications

#### Deployment Template
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: {{ include "todo-app.fullname" . }}
  labels:
    {{- include "todo-app.labels" . | nindent 4 }}
spec:
  replicas: {{ .Values.replicaCount }}
  selector:
    matchLabels:
      {{- include "todo-app.selectorLabels" . | nindent 6 }}
  template:
    metadata:
      annotations:
        checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}
      labels:
        {{- include "todo-app.selectorLabels" . | nindent 8 }}
    spec:
      containers:
        - name: {{ .Chart.Name }}
          image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
          imagePullPolicy: {{ .Values.image.pullPolicy }}
          ports:
            - name: http
              containerPort: {{ .Values.service.port }}
              protocol: TCP
          livenessProbe:
            httpGet:
              path: /health
              port: http
            initialDelaySeconds: 30
            periodSeconds: 10
          readinessProbe:
            httpGet:
              path: /health
              port: http
            initialDelaySeconds: 5
            periodSeconds: 5
          resources:
            {{- toYaml .Values.resources | nindent 12 }}
          envFrom:
            - configMapRef:
                name: {{ include "todo-app.fullname" . }}-env
            - secretRef:
                name: {{ include "todo-app.fullname" . }}-secrets
```

#### Ingress Template
```yaml
{{- if .Values.ingress.enabled }}
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: {{ include "todo-app.fullname" . }}
  labels:
    {{- include "todo-app.labels" . | nindent 4 }}
  {{- with .Values.ingress.annotations }}
  annotations:
    {{- toYaml . | nindent 4 }}
  {{- end }}
spec:
  {{- if .Values.ingress.className }}
  ingressClassName: {{ .Values.ingress.className }}
  {{- end }}
  rules:
    {{- range .Values.ingress.hosts }}
    - host: {{ .host | quote }}
      http:
        paths:
          {{- range .paths }}
          - path: {{ .path }}
            pathType: {{ .pathType }}
            backend:
              service:
                name: {{ include "todo-app.fullname" $ }}
                port:
                  number: {{ $.Values.service.port }}
          {{- end }}
    {{- end }}
{{- end }}
```

### 3. Values Configuration
- **Environment-specific values**: Separate files for dev, staging, prod
- **Resource configurations**: CPU, memory, replica counts
- **Image configurations**: Repository, tag, pull policy
- **Service configurations**: Ports, types, external access
- **Ingress configurations**: Hosts, TLS, annotations

## Gordon/kubectl-ai Requirements

### 1. Command Enhancement
- **Natural language commands**: Use kubectl-ai for natural language K8s operations
- **Common operations**: Deploy, scale, debug, monitor with simple commands
- **Custom aliases**: Define shortcuts for common deployment tasks
- **Documentation**: Generate and maintain command reference

### 2. Deployment Scripts
- **One-click deployment**: Script to deploy entire application stack
- **Environment switching**: Easy switching between different configurations
- **Rollback procedures**: Automated rollback to previous versions
- **Health checks**: Post-deployment validation scripts

### 3. Monitoring and Debugging
- **Log aggregation**: Centralized logging for all services
- **Metric collection**: Resource usage and application metrics
- **Performance monitoring**: Response times, error rates, throughput
- **Debugging tools**: Port forwarding, exec commands, debugging pods

## Security Requirements

### 1. Image Security
- **Base image scanning**: Regular vulnerability scanning of base images
- **Secrets management**: Secure handling of sensitive information
- **Non-root containers**: Run containers as non-root users where possible
- **Image signing**: Sign images to ensure authenticity

### 2. Network Security
- **Network policies**: Define communication rules between services
- **TLS termination**: Secure connections with TLS
- **Ingress security**: Configure WAF and rate limiting
- **Service mesh**: Implement Istio or similar for advanced traffic control

### 3. Access Control
- **RBAC configuration**: Define roles and permissions for cluster access
- **Pod security policies**: Restrict pod capabilities and access
- **API server security**: Secure access to Kubernetes API
- **Audit logging**: Track all cluster activities

## Development Workflow

### 1. Local Development
- **Hot reloading**: Enable live code updates during development
- **Service linking**: Connect local services to cluster resources
- **Configuration management**: Easy switching between local and cluster configs
- **Testing environment**: Replicate production environment locally

### 2. CI/CD Preparation
- **Build pipeline**: Automated Docker image building
- **Test execution**: Run tests in Kubernetes environment
- **Deployment validation**: Verify deployments before promotion
- **Rollback strategy**: Automated rollback on failure detection

## Success Criteria

- Docker images build successfully with optimized layers
- Minikube cluster deploys all services correctly
- Helm charts install and configure all components properly
- Services are accessible via ingress with proper routing
- Resource utilization stays within defined limits
- Health checks pass consistently
- Gordon/kubectl-ai commands work for common operations
- Security best practices are implemented
- Local development workflow is efficient and reliable
- Monitoring and logging provide adequate visibility