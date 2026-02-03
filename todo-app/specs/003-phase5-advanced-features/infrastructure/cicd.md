# Phase V: CI/CD Pipeline Infrastructure

**Feature Branch**: `003-phase5-advanced-features`
**Created**: 2026-01-11
**Status**: CI/CD Specification

## Overview

This specification defines the Continuous Integration and Continuous Deployment (CI/CD) pipeline for Phase V. The pipeline automates testing, building, and deployment of the Todo application to Kubernetes clusters using GitHub Actions.

## CI/CD Architecture

### Pipeline Stages

```
┌─────────────────────────────────────────────────────────────────┐
│                        GITHUB REPOSITORY                         │
│                                                                  │
│  Developer Push/PR → GitHub Actions Triggered                   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    STAGE 1: CODE QUALITY                         │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Linting    │  │  Formatting  │  │   Security   │         │
│  │   (flake8,   │  │   (black,    │  │   Scanning   │         │
│  │   ESLint)    │  │   prettier)  │  │   (Snyk)     │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    STAGE 2: TESTING                              │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │  Unit Tests  │  │ Integration  │  │  Contract    │         │
│  │   (pytest,   │  │    Tests     │  │    Tests     │         │
│  │    Jest)     │  │              │  │              │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│                                                                  │
│  ┌──────────────────────────────────────────────────┐          │
│  │         Code Coverage Report (Codecov)            │          │
│  └──────────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    STAGE 3: BUILD                                │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Docker     │  │   Docker     │  │   Helm       │         │
│  │   Build      │  │   Push       │  │   Package    │         │
│  │   (Multi-    │  │   (GHCR)     │  │   (Chart)    │         │
│  │   stage)     │  │              │  │              │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    STAGE 4: DEPLOY (Staging)                     │
│                                                                  │
│  ┌──────────────────────────────────────────────────┐          │
│  │      Deploy to Staging Kubernetes Cluster         │          │
│  │         (Automatic on merge to main)              │          │
│  └──────────────────────────────────────────────────┘          │
│                              │                                   │
│                              ▼                                   │
│  ┌──────────────────────────────────────────────────┐          │
│  │         Smoke Tests & Health Checks              │          │
│  └──────────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                STAGE 5: DEPLOY (Production)                      │
│                                                                  │
│  ┌──────────────────────────────────────────────────┐          │
│  │         Manual Approval Required                  │          │
│  └──────────────────────────────────────────────────┘          │
│                              │                                   │
│                              ▼                                   │
│  ┌──────────────────────────────────────────────────┐          │
│  │    Deploy to Production Kubernetes Cluster        │          │
│  │         (Rolling Update Strategy)                 │          │
│  └──────────────────────────────────────────────────┘          │
│                              │                                   │
│                              ▼                                   │
│  ┌──────────────────────────────────────────────────┐          │
│  │    Post-Deployment Verification & Monitoring      │          │
│  └──────────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

## GitHub Actions Workflows

### 1. Pull Request Workflow

**File**: `.github/workflows/pr.yml`

```yaml
name: Pull Request CI

on:
  pull_request:
    branches: [main, develop]

jobs:
  code-quality:
    name: Code Quality Checks
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install flake8 black mypy
          pip install -r backend/requirements.txt

      - name: Lint with flake8
        run: |
          flake8 backend/src --count --select=E9,F63,F7,F82 --show-source --statistics
          flake8 backend/src --count --max-complexity=10 --max-line-length=127 --statistics

      - name: Check formatting with black
        run: black --check backend/src

      - name: Type check with mypy
        run: mypy backend/src

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'

      - name: Install frontend dependencies
        run: |
          cd frontend
          npm ci

      - name: Lint frontend
        run: |
          cd frontend
          npm run lint

      - name: Check frontend formatting
        run: |
          cd frontend
          npm run format:check

  security-scan:
    name: Security Scanning
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Run Snyk to check for vulnerabilities
        uses: snyk/actions/python@master
        env:
          SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}
        with:
          args: --severity-threshold=high

      - name: Run Trivy vulnerability scanner
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: 'fs'
          scan-ref: '.'
          format: 'sarif'
          output: 'trivy-results.sarif'

      - name: Upload Trivy results to GitHub Security
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: 'trivy-results.sarif'

  test-backend:
    name: Backend Tests
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: postgres
          POSTGRES_DB: test_db
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432

      redis:
        image: redis:7-alpine
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 6379:6379

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install -r backend/requirements.txt
          pip install pytest pytest-cov pytest-asyncio

      - name: Run unit tests
        env:
          DATABASE_URL: postgresql://postgres:postgres@localhost:5432/test_db
          REDIS_URL: redis://localhost:6379
        run: |
          cd backend
          pytest tests/unit --cov=src --cov-report=xml --cov-report=term

      - name: Run integration tests
        env:
          DATABASE_URL: postgresql://postgres:postgres@localhost:5432/test_db
          REDIS_URL: redis://localhost:6379
        run: |
          cd backend
          pytest tests/integration --cov=src --cov-append --cov-report=xml

      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
        with:
          files: ./backend/coverage.xml
          flags: backend
          name: backend-coverage

  test-frontend:
    name: Frontend Tests
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '18'

      - name: Install dependencies
        run: |
          cd frontend
          npm ci

      - name: Run tests
        run: |
          cd frontend
          npm test -- --coverage --watchAll=false

      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
        with:
          files: ./frontend/coverage/coverage-final.json
          flags: frontend
          name: frontend-coverage

  contract-tests:
    name: Contract Tests
    runs-on: ubuntu-latest
    needs: [test-backend, test-frontend]
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install -r backend/requirements.txt
          pip install pytest

      - name: Run contract tests
        run: |
          cd backend
          pytest tests/contract

  build-check:
    name: Build Check
    runs-on: ubuntu-latest
    needs: [code-quality, security-scan, test-backend, test-frontend, contract-tests]
    steps:
      - uses: actions/checkout@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Build backend image (no push)
        uses: docker/build-push-action@v5
        with:
          context: ./backend
          file: ./backend/Dockerfile
          push: false
          tags: todo-app-backend:pr-${{ github.event.pull_request.number }}
          cache-from: type=gha
          cache-to: type=gha,mode=max

      - name: Build frontend image (no push)
        uses: docker/build-push-action@v5
        with:
          context: ./frontend
          file: ./frontend/Dockerfile
          push: false
          tags: todo-app-frontend:pr-${{ github.event.pull_request.number }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

### 2. Main Branch Workflow (Deploy to Staging)

**File**: `.github/workflows/deploy-staging.yml`

```yaml
name: Deploy to Staging

on:
  push:
    branches: [main]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  build-and-push:
    name: Build and Push Docker Images
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    strategy:
      matrix:
        service: [command-service, query-service, ai-service, reminder-service, frontend]
    steps:
      - uses: actions/checkout@v4

      - name: Log in to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}/${{ matrix.service }}
          tags: |
            type=sha,prefix={{branch}}-
            type=ref,event=branch
            type=semver,pattern={{version}}

      - name: Build and push
        uses: docker/build-push-action@v5
        with:
          context: ./${{ matrix.service }}
          file: ./${{ matrix.service }}/Dockerfile
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max

  deploy-staging:
    name: Deploy to Staging
    runs-on: ubuntu-latest
    needs: build-and-push
    environment:
      name: staging
      url: https://staging.todo-app.com
    steps:
      - uses: actions/checkout@v4

      - name: Set up kubectl
        uses: azure/setup-kubectl@v3
        with:
          version: 'v1.28.0'

      - name: Set up Helm
        uses: azure/setup-helm@v3
        with:
          version: 'v3.13.0'

      - name: Configure kubectl
        run: |
          echo "${{ secrets.KUBECONFIG_STAGING }}" | base64 -d > kubeconfig
          export KUBECONFIG=kubeconfig

      - name: Deploy with Helm
        run: |
          helm upgrade --install todo-app ./helm \
            --namespace staging \
            --create-namespace \
            --set image.tag=${{ github.sha }} \
            --set environment=staging \
            --set ingress.host=staging.todo-app.com \
            --wait \
            --timeout 10m

      - name: Run smoke tests
        run: |
          ./scripts/smoke-tests.sh https://staging.todo-app.com

      - name: Notify Slack
        if: always()
        uses: 8398a7/action-slack@v3
        with:
          status: ${{ job.status }}
          text: 'Staging deployment ${{ job.status }}'
          webhook_url: ${{ secrets.SLACK_WEBHOOK }}
```

### 3. Production Deployment Workflow

**File**: `.github/workflows/deploy-production.yml`

```yaml
name: Deploy to Production

on:
  workflow_dispatch:
    inputs:
      version:
        description: 'Version to deploy (git tag or SHA)'
        required: true
        type: string

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  approval:
    name: Manual Approval
    runs-on: ubuntu-latest
    environment:
      name: production-approval
    steps:
      - name: Approval checkpoint
        run: echo "Deployment approved for version ${{ inputs.version }}"

  deploy-production:
    name: Deploy to Production
    runs-on: ubuntu-latest
    needs: approval
    environment:
      name: production
      url: https://app.todo-app.com
    steps:
      - uses: actions/checkout@v4
        with:
          ref: ${{ inputs.version }}

      - name: Set up kubectl
        uses: azure/setup-kubectl@v3
        with:
          version: 'v1.28.0'

      - name: Set up Helm
        uses: azure/setup-helm@v3
        with:
          version: 'v3.13.0'

      - name: Configure kubectl
        run: |
          echo "${{ secrets.KUBECONFIG_PRODUCTION }}" | base64 -d > kubeconfig
          export KUBECONFIG=kubeconfig

      - name: Create backup
        run: |
          ./scripts/backup-production.sh

      - name: Deploy with Helm (Rolling Update)
        run: |
          helm upgrade --install todo-app ./helm \
            --namespace production \
            --create-namespace \
            --set image.tag=${{ inputs.version }} \
            --set environment=production \
            --set ingress.host=app.todo-app.com \
            --set replicaCount.commandService=3 \
            --set replicaCount.queryService=5 \
            --set replicaCount.aiService=2 \
            --set replicaCount.reminderService=1 \
            --set replicaCount.frontend=3 \
            --wait \
            --timeout 15m

      - name: Run smoke tests
        run: |
          ./scripts/smoke-tests.sh https://app.todo-app.com

      - name: Monitor deployment
        run: |
          ./scripts/monitor-deployment.sh production 5m

      - name: Rollback on failure
        if: failure()
        run: |
          helm rollback todo-app --namespace production

      - name: Notify Slack
        if: always()
        uses: 8398a7/action-slack@v3
        with:
          status: ${{ job.status }}
          text: 'Production deployment ${{ job.status }} for version ${{ inputs.version }}'
          webhook_url: ${{ secrets.SLACK_WEBHOOK }}

      - name: Create GitHub Release
        if: success()
        uses: actions/create-release@v1
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        with:
          tag_name: ${{ inputs.version }}
          release_name: Release ${{ inputs.version }}
          body: |
            Production deployment successful
            Deployed at: ${{ github.event.head_commit.timestamp }}
          draft: false
          prerelease: false
```

## Deployment Scripts

### Smoke Tests

**File**: `scripts/smoke-tests.sh`

```bash
#!/bin/bash
set -e

BASE_URL=$1

echo "Running smoke tests against $BASE_URL"

# Health check
echo "Testing health endpoint..."
curl -f "$BASE_URL/health" || exit 1

# API availability
echo "Testing API availability..."
curl -f "$BASE_URL/api/v1/health" || exit 1

# Authentication
echo "Testing authentication..."
TOKEN=$(curl -s -X POST "$BASE_URL/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass"}' \
  | jq -r '.token')

if [ -z "$TOKEN" ]; then
  echo "Authentication failed"
  exit 1
fi

# Task creation
echo "Testing task creation..."
TASK_ID=$(curl -s -X POST "$BASE_URL/api/v1/tasks" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Smoke test task"}' \
  | jq -r '.id')

if [ -z "$TASK_ID" ]; then
  echo "Task creation failed"
  exit 1
fi

# Task retrieval
echo "Testing task retrieval..."
curl -f -H "Authorization: Bearer $TOKEN" \
  "$BASE_URL/api/v1/tasks/$TASK_ID" || exit 1

echo "✅ All smoke tests passed"
```

### Monitoring Script

**File**: `scripts/monitor-deployment.sh`

```bash
#!/bin/bash
set -e

NAMESPACE=$1
DURATION=$2

echo "Monitoring deployment in namespace $NAMESPACE for $DURATION"

# Monitor pod status
kubectl get pods -n $NAMESPACE -w &
WATCH_PID=$!

# Monitor error rate
echo "Checking error rate..."
ERROR_RATE=$(kubectl exec -n observability prometheus-0 -- \
  promtool query instant \
  'rate(http_requests_total{status=~"5..",namespace="'$NAMESPACE'"}[5m])' \
  | jq -r '.data.result[0].value[1]')

if (( $(echo "$ERROR_RATE > 0.05" | bc -l) )); then
  echo "❌ High error rate detected: $ERROR_RATE"
  kill $WATCH_PID
  exit 1
fi

# Wait for duration
sleep $DURATION

kill $WATCH_PID
echo "✅ Deployment monitoring complete"
```

### Backup Script

**File**: `scripts/backup-production.sh`

```bash
#!/bin/bash
set -e

TIMESTAMP=$(date +%Y%m%d-%H%M%S)
BACKUP_DIR="/tmp/backups/$TIMESTAMP"

mkdir -p $BACKUP_DIR

echo "Creating production backup at $BACKUP_DIR"

# Backup PostgreSQL
kubectl exec -n production postgres-0 -- \
  pg_dump -U todo_app todo_db | \
  gzip > "$BACKUP_DIR/postgres-$TIMESTAMP.sql.gz"

# Backup Redis
kubectl exec -n production redis-0 -- \
  redis-cli --rdb /tmp/dump.rdb

kubectl cp production/redis-0:/tmp/dump.rdb \
  "$BACKUP_DIR/redis-$TIMESTAMP.rdb"

# Upload to S3
s3cmd put "$BACKUP_DIR/*" s3://todo-app-backups/production/

echo "✅ Backup complete: $BACKUP_DIR"
```

## Secrets Management

### GitHub Secrets

Required secrets in GitHub repository settings:

**Container Registry**:
- `GITHUB_TOKEN` (automatically provided)

**Kubernetes Access**:
- `KUBECONFIG_STAGING` (base64-encoded kubeconfig for staging)
- `KUBECONFIG_PRODUCTION` (base64-encoded kubeconfig for production)

**External Services**:
- `REDPANDA_USERNAME`
- `REDPANDA_PASSWORD`
- `POSTGRES_PASSWORD`
- `REDIS_PASSWORD`
- `OPENAI_API_KEY`

**Monitoring & Notifications**:
- `SLACK_WEBHOOK`
- `SNYK_TOKEN`

**Backup Storage**:
- `S3_ACCESS_KEY`
- `S3_SECRET_KEY`

### Secret Rotation

**Automated Rotation** (every 90 days):
```yaml
name: Rotate Secrets

on:
  schedule:
    - cron: '0 0 1 */3 *'  # Every 3 months

jobs:
  rotate-secrets:
    runs-on: ubuntu-latest
    steps:
      - name: Generate new passwords
        run: |
          NEW_POSTGRES_PASSWORD=$(openssl rand -base64 32)
          NEW_REDIS_PASSWORD=$(openssl rand -base64 32)

      - name: Update Kubernetes secrets
        run: |
          kubectl create secret generic postgres-credentials \
            --from-literal=password=$NEW_POSTGRES_PASSWORD \
            --dry-run=client -o yaml | kubectl apply -f -

      - name: Restart affected pods
        run: |
          kubectl rollout restart deployment -n production
```

## Monitoring and Alerting

### Deployment Metrics

**Prometheus Metrics**:
```yaml
# Deployment success rate
deployment_success_total{environment="production"}
deployment_failure_total{environment="production"}

# Deployment duration
deployment_duration_seconds{environment="production"}

# Rollback count
deployment_rollback_total{environment="production"}
```

### Alerting Rules

**File**: `k8s/monitoring/deployment-alerts.yaml`

```yaml
groups:
- name: deployment
  rules:
  - alert: DeploymentFailed
    expr: deployment_failure_total > 0
    for: 1m
    labels:
      severity: critical
    annotations:
      summary: "Deployment failed"
      description: "Deployment to {{ $labels.environment }} failed"

  - alert: HighRollbackRate
    expr: rate(deployment_rollback_total[1h]) > 0.1
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "High rollback rate"
      description: "Rollback rate is {{ $value }} per hour"
```

## Rollback Procedures

### Automatic Rollback

Triggered automatically on:
- Smoke test failures
- High error rate (> 5%)
- Pod crash loops
- Health check failures

### Manual Rollback

```bash
# List deployment history
helm history todo-app -n production

# Rollback to previous version
helm rollback todo-app -n production

# Rollback to specific revision
helm rollback todo-app 5 -n production
```

## Performance Optimization

### Build Optimization

**Docker Layer Caching**:
```dockerfile
# Multi-stage build with caching
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-slim
COPY --from=builder /root/.local /root/.local
COPY . .
```

**GitHub Actions Caching**:
```yaml
- uses: actions/cache@v3
  with:
    path: ~/.cache/pip
    key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}
```

### Parallel Execution

```yaml
strategy:
  matrix:
    service: [command, query, ai, reminder, frontend]
  max-parallel: 5
```

## Cost Optimization

### GitHub Actions Minutes

**Free Tier**: 2,000 minutes/month
**Estimated Usage**: ~500 minutes/month
- PR checks: ~10 minutes × 20 PRs = 200 minutes
- Staging deployments: ~15 minutes × 20 deploys = 300 minutes

**Cost**: $0 (within free tier)

### Container Registry Storage

**GitHub Container Registry**: Free for public repositories
**Estimated Storage**: ~5 GB (10 images × 500 MB)

**Cost**: $0

## References

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Docker Build Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Helm Documentation](https://helm.sh/docs/)
- [Kubernetes Deployment Strategies](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
