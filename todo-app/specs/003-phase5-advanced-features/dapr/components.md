# Phase V: Dapr Components Specification

**Feature Branch**: `003-phase5-advanced-features`
**Created**: 2026-01-11
**Status**: Dapr Configuration Specification

## Overview

This specification defines all Dapr components required for Phase V, including Pub/Sub (Kafka/Redpanda), State Store (Redis), Secrets (Kubernetes), and Bindings (Cron). All components follow Dapr's component specification format and are deployed as Kubernetes Custom Resources.

## Dapr Architecture

### Component Types

1. **Pub/Sub**: Event streaming via Kafka/Redpanda
2. **State Store**: Transient state management via Redis
3. **Secrets**: Secure secrets management via Kubernetes Secrets
4. **Bindings**: External integrations (Cron for scheduled tasks)
5. **Service Invocation**: Service-to-service communication (built-in)

### Component Deployment

All components are deployed as Kubernetes Custom Resources in the `dapr-system` namespace:

```bash
kubectl apply -f dapr/components/ -n dapr-system
```

## 1. Pub/Sub Component (Kafka/Redpanda)

### Component Specification

**File**: `dapr/components/pubsub-kafka.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: pubsub
  namespace: dapr-system
spec:
  type: pubsub.kafka
  version: v1
  metadata:
  # Broker Configuration
  - name: brokers
    value: "redpanda-0.redpanda.redpanda.svc.cluster.local:9092,redpanda-1.redpanda.redpanda.svc.cluster.local:9092,redpanda-2.redpanda.redpanda.svc.cluster.local:9092"
  - name: consumerGroup
    value: "todo-app-consumers"
  - name: clientId
    value: "todo-app-client"

  # Authentication (SASL/SCRAM)
  - name: authType
    value: "password"
  - name: saslUsername
    secretKeyRef:
      name: redpanda-credentials
      key: username
  - name: saslPassword
    secretKeyRef:
      name: redpanda-credentials
      key: password
  - name: saslMechanism
    value: "SCRAM-SHA-256"

  # TLS Configuration (for production)
  - name: enableTLS
    value: "true"
  - name: skipVerify
    value: "false"

  # Consumer Configuration
  - name: consumeRetryInterval
    value: "200ms"
  - name: maxMessageBytes
    value: "1048576"  # 1 MB
  - name: version
    value: "2.8.0"

  # Producer Configuration
  - name: maxMessageBytes
    value: "1048576"  # 1 MB
  - name: compressionType
    value: "snappy"
  - name: idempotent
    value: "true"

  # Topic Configuration
  - name: initialOffset
    value: "newest"
  - name: sessionTimeout
    value: "6000"
  - name: heartbeatInterval
    value: "2000"
```

### Redpanda Cloud Configuration

**File**: `dapr/components/pubsub-redpanda-cloud.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: pubsub
  namespace: dapr-system
spec:
  type: pubsub.kafka
  version: v1
  metadata:
  # Redpanda Cloud Broker
  - name: brokers
    value: "seed-12345.cloud.redpanda.com:9092"

  # Authentication
  - name: authType
    value: "password"
  - name: saslUsername
    secretKeyRef:
      name: redpanda-cloud-credentials
      key: username
  - name: saslPassword
    secretKeyRef:
      name: redpanda-cloud-credentials
      key: password
  - name: saslMechanism
    value: "SCRAM-SHA-256"

  # TLS (required for Redpanda Cloud)
  - name: enableTLS
    value: "true"

  # Consumer Group
  - name: consumerGroup
    value: "todo-app-prod"

  # Performance Tuning
  - name: maxMessageBytes
    value: "1048576"
  - name: compressionType
    value: "snappy"
```

### Topic Subscriptions

**File**: `dapr/subscriptions/task-events-subscription.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Subscription
metadata:
  name: task-events-subscription
  namespace: default
spec:
  topic: task-events
  route: /events/task
  pubsubname: pubsub
  metadata:
    rawPayload: "false"
  scopes:
  - query-service
  - reminder-service
  deadLetterTopic: dead-letter-queue
```

**File**: `dapr/subscriptions/reminder-events-subscription.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Subscription
metadata:
  name: reminder-events-subscription
  namespace: default
spec:
  topic: reminder-events
  route: /events/reminder
  pubsubname: pubsub
  scopes:
  - frontend-service
  - notification-service
  deadLetterTopic: dead-letter-queue
```

## 2. State Store Component (Redis)

### Component Specification

**File**: `dapr/components/statestore-redis.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: statestore
  namespace: dapr-system
spec:
  type: state.redis
  version: v1
  metadata:
  # Redis Connection
  - name: redisHost
    value: "redis-master.redis.svc.cluster.local:6379"
  - name: redisPassword
    secretKeyRef:
      name: redis-credentials
      key: password
  - name: redisDB
    value: "0"

  # Connection Pool
  - name: maxRetries
    value: "3"
  - name: maxRetryBackoff
    value: "2s"
  - name: enableTLS
    value: "false"  # Set to true for production

  # Performance
  - name: dialTimeout
    value: "5s"
  - name: readTimeout
    value: "3s"
  - name: writeTimeout
    value: "3s"
  - name: poolSize
    value: "20"
  - name: minIdleConns
    value: "5"

  # TTL Support
  - name: ttlInSeconds
    value: "3600"  # Default 1 hour TTL
```

### Redis Sentinel Configuration (High Availability)

**File**: `dapr/components/statestore-redis-sentinel.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: statestore
  namespace: dapr-system
spec:
  type: state.redis
  version: v1
  metadata:
  # Sentinel Configuration
  - name: redisType
    value: "sentinel"
  - name: sentinelMasterName
    value: "mymaster"
  - name: sentinels
    value: "redis-sentinel-0:26379,redis-sentinel-1:26379,redis-sentinel-2:26379"
  - name: redisPassword
    secretKeyRef:
      name: redis-credentials
      key: password

  # Connection Settings
  - name: maxRetries
    value: "3"
  - name: poolSize
    value: "20"
```

### State Store Usage Patterns

**Idempotency Tracking**:
```python
# Store processed event IDs
await dapr_client.save_state(
    store_name="statestore",
    key=f"processed-event-{event_id}",
    value="processed",
    state_options={"ttl": 86400}  # 24 hours
)
```

**Caching**:
```python
# Cache frequently accessed data
await dapr_client.save_state(
    store_name="statestore",
    key=f"user-tasks-{user_id}",
    value=tasks_json,
    state_options={"ttl": 300}  # 5 minutes
)
```

**Distributed Locks**:
```python
# Acquire lock for recurring task generation
lock_acquired = await dapr_client.try_lock(
    store_name="statestore",
    resource_id=f"recurring-task-{task_id}",
    lock_owner="reminder-service-pod-1",
    expiry_in_seconds=60
)
```

## 3. Secrets Component (Kubernetes)

### Component Specification

**File**: `dapr/components/secretstore-kubernetes.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: kubernetes-secrets
  namespace: dapr-system
spec:
  type: secretstores.kubernetes
  version: v1
  metadata: []
```

### Kubernetes Secrets

**Redpanda Credentials**:

**File**: `k8s/secrets/redpanda-credentials.yaml`

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: redpanda-credentials
  namespace: dapr-system
type: Opaque
stringData:
  username: "todo-app-user"
  password: "${REDPANDA_PASSWORD}"  # Injected via CI/CD
```

**Redis Credentials**:

**File**: `k8s/secrets/redis-credentials.yaml`

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: redis-credentials
  namespace: redis
type: Opaque
stringData:
  password: "${REDIS_PASSWORD}"  # Injected via CI/CD
```

**PostgreSQL Credentials**:

**File**: `k8s/secrets/postgres-credentials.yaml`

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: postgres-credentials
  namespace: default
type: Opaque
stringData:
  username: "todo_app"
  password: "${POSTGRES_PASSWORD}"  # Injected via CI/CD
  database: "todo_db"
  host: "postgres.postgres.svc.cluster.local"
  port: "5432"
```

**OpenAI API Key**:

**File**: `k8s/secrets/openai-credentials.yaml`

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: openai-credentials
  namespace: default
type: Opaque
stringData:
  api-key: "${OPENAI_API_KEY}"  # Injected via CI/CD
```

### Secret Access in Services

```python
# Access secrets via Dapr Secrets API
async def get_openai_api_key():
    """Retrieve OpenAI API key from Kubernetes Secrets"""
    secret = await dapr_client.get_secret(
        store_name="kubernetes-secrets",
        key="openai-credentials",
        metadata={"namespace": "default"}
    )
    return secret["api-key"]
```

## 4. Cron Binding Component

### Component Specification

**File**: `dapr/components/binding-cron-reminder.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: reminder-cron
  namespace: dapr-system
spec:
  type: bindings.cron
  version: v1
  metadata:
  # Run every minute
  - name: schedule
    value: "@every 1m"
  - name: direction
    value: "input"
```

**File**: `dapr/components/binding-cron-recurring-tasks.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: recurring-tasks-cron
  namespace: dapr-system
spec:
  type: bindings.cron
  version: v1
  metadata:
  # Run every 5 minutes
  - name: schedule
    value: "*/5 * * * *"
  - name: direction
    value: "input"
```

**File**: `dapr/components/binding-cron-cleanup.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: cleanup-cron
  namespace: dapr-system
spec:
  type: bindings.cron
  version: v1
  metadata:
  # Run daily at 2 AM UTC
  - name: schedule
    value: "0 2 * * *"
  - name: direction
    value: "input"
```

### Cron Binding Usage

```python
from fastapi import FastAPI

app = FastAPI()

@app.post("/cron/reminder")
async def handle_reminder_cron():
    """Triggered every minute by Dapr cron binding"""
    # Check for due reminders
    due_reminders = await get_due_reminders()

    for reminder in due_reminders:
        await publish_reminder_due_event(reminder)

    return {"status": "success", "processed": len(due_reminders)}

@app.post("/cron/recurring-tasks")
async def handle_recurring_tasks_cron():
    """Triggered every 5 minutes by Dapr cron binding"""
    # Generate recurring task instances
    tasks_to_generate = await get_recurring_tasks_due()

    for task in tasks_to_generate:
        await publish_recurring_task_generated_event(task)

    return {"status": "success", "generated": len(tasks_to_generate)}

@app.post("/cron/cleanup")
async def handle_cleanup_cron():
    """Triggered daily at 2 AM UTC"""
    # Clean up old processed event IDs
    await cleanup_old_event_ids()

    # Clean up expired cache entries
    await cleanup_expired_cache()

    return {"status": "success"}
```

## 5. Service Invocation (Built-in)

### Configuration

Service invocation is built into Dapr and requires no component configuration. Services are discovered via Kubernetes DNS.

### Usage Pattern

**AI Service calling Command Service**:

```python
async def create_task_via_command_service(task_data: dict):
    """Invoke Command Service to create a task"""
    response = await dapr_client.invoke_method(
        app_id="command-service",
        method_name="api/v1/tasks",
        data=json.dumps(task_data),
        http_verb="POST"
    )
    return response.json()
```

**AI Service calling Query Service**:

```python
async def get_tasks_via_query_service(user_id: str):
    """Invoke Query Service to get tasks"""
    response = await dapr_client.invoke_method(
        app_id="query-service",
        method_name=f"api/v1/tasks?user_id={user_id}",
        http_verb="GET"
    )
    return response.json()
```

## 6. Resiliency Configuration

### Resiliency Specification

**File**: `dapr/resiliency/task-resiliency.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Resiliency
metadata:
  name: task-resiliency
  namespace: default
spec:
  policies:
    # Retry Policies
    retries:
      pubsubRetry:
        policy: exponential
        duration: 1s
        maxDuration: 60s
        maxRetries: 5

      stateRetry:
        policy: constant
        duration: 500ms
        maxRetries: 3

      serviceInvocationRetry:
        policy: exponential
        duration: 500ms
        maxDuration: 30s
        maxRetries: 3

    # Timeout Policies
    timeouts:
      general:
        timeout: 30s

      stateTimeout:
        timeout: 5s

      pubsubTimeout:
        timeout: 10s

    # Circuit Breaker Policies
    circuitBreakers:
      pubsubCB:
        maxRequests: 3
        interval: 10s
        timeout: 30s
        trip: consecutiveFailures >= 5

      stateCB:
        maxRequests: 5
        interval: 5s
        timeout: 20s
        trip: consecutiveFailures >= 3

  targets:
    # Apply to Pub/Sub
    components:
      pubsub:
        outbound:
          retry: pubsubRetry
          timeout: pubsubTimeout
          circuitBreaker: pubsubCB

      statestore:
        outbound:
          retry: stateRetry
          timeout: stateTimeout
          circuitBreaker: stateCB

    # Apply to Service Invocation
    apps:
      command-service:
        retry: serviceInvocationRetry
        timeout: general

      query-service:
        retry: serviceInvocationRetry
        timeout: general
```

## 7. Observability Configuration

### Metrics Configuration

**File**: `dapr/configuration/metrics-config.yaml`

```yaml
apiVersion: dapr.io/v1alpha1
kind: Configuration
metadata:
  name: dapr-config
  namespace: default
spec:
  # Metrics
  metric:
    enabled: true
    rules:
      - name: appmetrics
        labels:
        - name: app_id
          value: ${APP_ID}
        - name: version
          value: ${APP_VERSION}

  # Tracing
  tracing:
    samplingRate: "0.1"  # 10% sampling
    zipkin:
      endpointAddress: "http://jaeger-collector.observability.svc.cluster.local:9411/api/v2/spans"

  # Logging
  logging:
    level: "info"
    outputLevel: "info"
```

### Prometheus Scraping

**File**: `k8s/monitoring/servicemonitor-dapr.yaml`

```yaml
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: dapr-metrics
  namespace: observability
spec:
  selector:
    matchLabels:
      app: dapr
  endpoints:
  - port: metrics
    interval: 15s
    path: /metrics
```

## 8. Access Control (RBAC)

### Service Account

**File**: `k8s/rbac/dapr-service-account.yaml`

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: dapr-service-account
  namespace: default
```

### Role for Secrets Access

**File**: `k8s/rbac/dapr-secrets-role.yaml`

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: dapr-secrets-reader
  namespace: default
rules:
- apiGroups: [""]
  resources: ["secrets"]
  verbs: ["get", "list"]
```

### Role Binding

**File**: `k8s/rbac/dapr-secrets-rolebinding.yaml`

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: dapr-secrets-reader-binding
  namespace: default
subjects:
- kind: ServiceAccount
  name: dapr-service-account
  namespace: default
roleRef:
  kind: Role
  name: dapr-secrets-reader
  apiGroup: rbac.authorization.k8s.io
```

## 9. Component Testing

### Local Development (Docker Compose)

**File**: `docker-compose.dapr.yml`

```yaml
version: '3.8'

services:
  # Dapr Placement Service
  dapr-placement:
    image: daprio/dapr:1.12.0
    command: ["./placement", "-port", "50006"]
    ports:
      - "50006:50006"

  # Redis for State Store
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    command: redis-server --requirepass redispassword

  # Redpanda for Pub/Sub
  redpanda:
    image: vectorized/redpanda:latest
    command:
      - redpanda
      - start
      - --smp 1
      - --memory 1G
      - --reserve-memory 0M
      - --overprovisioned
      - --node-id 0
      - --kafka-addr PLAINTEXT://0.0.0.0:9092
      - --advertise-kafka-addr PLAINTEXT://redpanda:9092
    ports:
      - "9092:9092"
      - "9644:9644"
```

### Component Validation Script

**File**: `scripts/validate-dapr-components.sh`

```bash
#!/bin/bash

echo "Validating Dapr components..."

# Check Pub/Sub component
kubectl get component pubsub -n dapr-system
if [ $? -ne 0 ]; then
    echo "❌ Pub/Sub component not found"
    exit 1
fi

# Check State Store component
kubectl get component statestore -n dapr-system
if [ $? -ne 0 ]; then
    echo "❌ State Store component not found"
    exit 1
fi

# Check Secrets component
kubectl get component kubernetes-secrets -n dapr-system
if [ $? -ne 0 ]; then
    echo "❌ Secrets component not found"
    exit 1
fi

# Check Cron Bindings
kubectl get component reminder-cron -n dapr-system
if [ $? -ne 0 ]; then
    echo "❌ Reminder Cron binding not found"
    exit 1
fi

echo "✅ All Dapr components validated successfully"
```

## 10. Migration from Phase III

### Phase III (No Dapr)

```python
# Direct Kafka client
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

producer.send('task-events', event_data)
```

### Phase V (With Dapr)

```python
# Dapr Pub/Sub API
import httpx

async with httpx.AsyncClient() as client:
    await client.post(
        f"http://localhost:3500/v1.0/publish/pubsub/task-events",
        json=event_data
    )
```

### Benefits of Migration

1. **Portability**: Switch from Kafka to RabbitMQ without code changes
2. **Resilience**: Built-in retries and circuit breakers
3. **Observability**: Automatic metrics and tracing
4. **Simplicity**: No SDK dependencies in application code
5. **Security**: Centralized secrets management

## References

- [Dapr Documentation](https://docs.dapr.io/)
- [Dapr Pub/Sub Spec](https://docs.dapr.io/reference/components-reference/supported-pubsub/)
- [Dapr State Store Spec](https://docs.dapr.io/reference/components-reference/supported-state-stores/)
- [Dapr Secrets Spec](https://docs.dapr.io/reference/components-reference/supported-secret-stores/)
- [Dapr Bindings Spec](https://docs.dapr.io/reference/components-reference/supported-bindings/)
- [Kubernetes Secrets](https://kubernetes.io/docs/concepts/configuration/secret/)
