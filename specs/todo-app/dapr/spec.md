# Todo Application Dapr Specification

## Overview

This document specifies the Dapr (Distributed Application Runtime) implementation for the Todo Application's Phase V. Dapr provides a portable, event-driven runtime that enables developers to build resilient, stateful, and serverless applications.

## Dapr Architecture

### 1. Dapr Runtime Components
- **Dapr Sidecars**: Each application service runs with a Dapr sidecar providing building blocks
- **Dapr Control Plane**: Manages sidecar lifecycle and configuration
- **State Stores**: For persisting state in a pluggable way
- **Pub/Sub Components**: For messaging between services
- **Service Discovery**: Automatic service discovery and invocation
- **Secret Stores**: Secure access to secrets

### 2. Building Blocks Used
- **Service Invocation**: For inter-service communication
- **State Management**: For storing and managing state
- **Publish/Subscribe**: For event-driven communication
- **Bindings**: For connecting to external systems
- **Actors**: For stateful objects (if required in future)
- **Secret Management**: For secure access to secrets
- **Observability**: For distributed tracing, metrics, and logging

## Dapr Components Configuration

### 1. State Store Configuration (Redis)

#### Redis State Store Component
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-statestore
  namespace: todo-app-prod
spec:
  type: state.redis
  version: v1
  metadata:
  - name: redisHost
    value: "redis-master:6379"
  - name: redisPassword
    secretKeyRef:
      name: redis
      key: redis-password
  - name: actorStateStore
    value: "true"
  - name: concurrency
    value: "first-write"
  - name: keyPrefix
    value: "namepace"
auth:
  secretStore: kubernetes
```

### 2. Pub/Sub Configuration (Kafka)

#### Kafka Pub/Sub Component
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-pubsub
  namespace: todo-app-prod
spec:
  type: pubsub.kafka
  version: v1
  metadata:
  - name: brokers
    value: "kafka-cluster:9092"
  - name: consumerGroup
    value: "todo-app"
  - name: clientID
    value: "todo-app-dapr"
  - name: authRequired
    value: "false"
  - name: maxMessageBytes
    value: "1048576"
  - name: consumeRetryInterval
    value: "200ms"
```

### 3. Secret Store Configuration

#### Kubernetes Secret Store Component
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: secretstore
  namespace: todo-app-prod
spec:
  type: secretstores.kubernetes
  version: v1
  metadata: []
```

### 4. Event Storage Configuration (Optional)

#### Apache Kafka Event Store
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: event-store
  namespace: todo-app-prod
spec:
  type: state.kafka
  version: v1
  metadata:
  - name: brokers
    value: "kafka-cluster:9092"
  - name: consumerGroup
    value: "dapr-consumer"
  - name: authRequired
    value: "false"
```

### 5. Input/Output Bindings

#### External API Binding (for AI services)
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: openai-binding
  namespace: todo-app-prod
spec:
  type: bindings.http
  version: v1
  metadata:
  - name: url
    value: "https://api.openai.com/v1/chat/completions"
  - name: method
    value: "POST"
  - name: headers
    value: |
      {
        "Content-Type": "application/json",
        "Authorization": "Bearer {{ .secrets.openaiApiKey }}"
      }
```

## Dapr-Enabled Services Integration

### 1. Backend API with Dapr Sidecar

#### Deployment with Dapr Sidecar
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: backend-api-dapr
  namespace: todo-app-prod
  annotations:
    dapr.io/enabled: "true"
    dapr.io/app-id: "backend-api"
    dapr.io/app-port: "8000"
    dapr.io/config: "dapr-config"
    dapr.io/enable-api-logging: "true"
    dapr.io/sidecar-cpu-limit: "0.5"
    dapr.io/sidecar-cpu-request: "0.1"
    dapr.io/sidecar-memory-limit: "512Mi"
    dapr.io/sidecar-memory-request: "256Mi"
spec:
  replicas: 3
  selector:
    matchLabels:
      app: backend-api-dapr
  template:
    metadata:
      labels:
        app: backend-api-dapr
    spec:
      containers:
      - name: backend-api
        image: todo-backend:latest
        ports:
        - containerPort: 8000
        env:
        - name: DAPR_HTTP_ENDPOINT
          value: "http://localhost:3500"
        - name: DAPR_GRPC_ENDPOINT
          value: "http://localhost:50001"
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
```

### 2. AI Service with Dapr Sidecar

#### AI Service Deployment with Dapr
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ai-service-dapr
  namespace: todo-app-prod
  annotations:
    dapr.io/enabled: "true"
    dapr.io/app-id: "ai-service"
    dapr.io/app-port: "8001"
    dapr.io/config: "dapr-config"
    dapr.io/enable-api-logging: "true"
spec:
  replicas: 2
  selector:
    matchLabels:
      app: ai-service-dapr
  template:
    metadata:
      labels:
        app: ai-service-dapr
    spec:
      containers:
      - name: ai-service
        image: todo-ai-service:latest
        ports:
        - containerPort: 8001
        env:
        - name: DAPR_HTTP_ENDPOINT
          value: "http://localhost:3500"
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "1Gi"
            cpu: "1"
        livenessProbe:
          httpGet:
            path: /health
            port: 8001
          initialDelaySeconds: 60
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8001
          initialDelaySeconds: 10
          periodSeconds: 5
```

### 3. Frontend Service with Dapr Sidecar (if needed)

#### Frontend Deployment with Dapr
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: frontend-dapr
  namespace: todo-app-prod
  annotations:
    dapr.io/enabled: "true"
    dapr.io/app-id: "frontend"
    dapr.io/app-port: "3000"
    dapr.io/config: "dapr-config"
spec:
  replicas: 3
  selector:
    matchLabels:
      app: frontend-dapr
  template:
    metadata:
      labels:
        app: frontend-dapr
    spec:
      containers:
      - name: frontend
        image: todo-frontend:latest
        ports:
        - containerPort: 3000
        env:
        - name: DAPR_HTTP_ENDPOINT
          value: "http://localhost:3500"
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "256Mi"
            cpu: "200m"
```

## Dapr Configuration

### 1. Default Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Configuration
metadata:
  name: dapr-config
  namespace: todo-app-prod
spec:
  tracing:
    samplingRate: "1"
    zipkin:
      endpointAddress: "http://zipkin.default.svc.cluster.local:9411/api/v2/spans"
  metric:
    enabled: true
  httpPipeline:
    handlers:
    - name: validator
      type: middleware.http.validator
  features:
    - name: AppHealthCheck
      enabled: true
    - name: InputBindingErrorAsRetry
      enabled: true
```

### 2. Access Control Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Configuration
metadata:
  name: dapr-traffic-policy
  namespace: todo-app-prod
spec:
  accessControl:
    defaultAction: allow
    targets:
    - name: backend-api
      rules:
      - name: allow-frontend
        verb: "*"
        port: 8000
        action: allow
      - name: allow-ai-service
        verb: "*"
        port: 8000
        action: allow
    - name: ai-service
      rules:
      - name: allow-backend
        verb: "*"
        port: 8001
        action: allow
```

## Dapr Service Invocation Implementation

### 1. Inter-Service Communication

#### From Frontend to Backend API
```javascript
// Example of calling backend API from frontend via Dapr sidecar
const response = await fetch(`http://localhost:3500/v1.0/invoke/backend-api/method/todos`, {
  method: 'GET',
  headers: {
    'Content-Type': 'application/json'
  }
});
```

#### From AI Service to Backend API
```javascript
// Example of calling backend API from AI service via Dapr sidecar
const response = await fetch(`http://localhost:3500/v1.0/invoke/backend-api/method/todos`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    title: "New task from AI",
    description: "Created by AI assistant"
  })
});
```

### 2. State Management Operations

#### Saving Todo State
```javascript
// Save a todo using Dapr state management
const todo = {
  id: "123",
  title: "Sample Todo",
  completed: false
};

await fetch(`http://localhost:3500/v1.0/state/todo-statestore`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify([{
    key: `todo-${todo.id}`,
    value: todo
  }])
});
```

#### Retrieving Todo State
```javascript
// Get a todo using Dapr state management
const response = await fetch(`http://localhost:3500/v1.0/state/todo-statestore/todo-123`);
const todo = await response.json();
```

## Dapr Publish/Subscribe Implementation

### 1. Event Publishing

#### Publish Todo Created Event
```javascript
// Publish a todo created event
const event = {
  id: "event-id-123",
  type: "todo.created",
  source: "backend-api",
  time: new Date().toISOString(),
  data: {
    todoId: "todo-id-123",
    title: "New Todo",
    userId: "user-id-456"
  }
};

await fetch(`http://localhost:3500/v1.0/publish/todo-pubsub/todo-events`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify(event)
});
```

### 2. Event Subscription

#### Subscribe to Todo Events
```yaml
apiVersion: dapr.io/v1alpha1
kind: Subscription
metadata:
  name: todo-processor-subscription
  namespace: todo-app-prod
spec:
  topic: todo-events
  route: /process-todo-event
  pubsubname: todo-pubsub
scopes:
  - backend-api
```

#### Event Processing Handler
```javascript
// Handler for todo events in backend API
app.post('/process-todo-event', async (req, res) => {
  const event = req.body;
  
  switch (event.type) {
    case 'todo.created':
      // Handle todo created event
      await handleTodoCreated(event.data);
      break;
    case 'todo.updated':
      // Handle todo updated event
      await handleTodoUpdated(event.data);
      break;
    case 'todo.deleted':
      // Handle todo deleted event
      await handleTodoDeleted(event.data);
      break;
    default:
      console.log(`Unknown event type: ${event.type}`);
  }
  
  res.status(200).send();
});
```

## Dapr Bindings Implementation

### 1. Input Bindings (Receiving External Events)

#### Cron Binding for Periodic Tasks
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: cron-binding
  namespace: todo-app-prod
spec:
  type: bindings.cron
  version: v1
  metadata:
  - name: schedule
    value: "@every 1h"
```

### 2. Output Bindings (Sending to External Services)

#### HTTP Output Binding for AI Service
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: ai-service-binding
  namespace: todo-app-prod
spec:
  type: bindings.http
  version: v1
  metadata:
  - name: url
    value: "http://ai-service:8001/ai/process"
  - name: method
    value: "POST"
```

## Dapr Actors (If Needed)

### 1. Actor Implementation

#### Todo Actor Type Definition
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-actors
  namespace: todo-app-prod
spec:
  type: actors.redis
  version: v1
  metadata:
  - name: redisHost
    value: "redis-master:6379"
  - name: actorIdleTimeout
    value: "1h"
  - name: actorScanInterval
    value: "30s"
  - name: drainOngoingCallTimeout
    value: "30s"
  - name: drainRebalancedActors
    value: "true"
```

## Observability with Dapr

### 1. Distributed Tracing
- All service invocations automatically include trace context
- Traces sent to configured zipkin endpoint
- Correlation IDs maintained across service boundaries

### 2. Metrics
- Dapr runtime metrics exposed via Prometheus endpoint
- Application metrics can be extended
- Custom metrics for business operations

### 3. Logging
- Structured logs from Dapr sidecars
- Correlation with application logs
- Centralized log aggregation

## Security with Dapr

### 1. mTLS
- Automatic mTLS encryption between sidecars
- Certificate management through Dapr control plane
- Service identity verification

### 2. Access Control
- API token validation for Dapr endpoints
- Permissive/blocking configuration for service invocation
- Configuration-based access policies

### 3. Secret Management
- Secure access to secrets through Dapr
- Avoid hardcoding secrets in applications
- Integration with Kubernetes secrets

## Dapr Operations

### 1. Health Checks
- Built-in health endpoints for Dapr sidecars
- Readiness and liveness probes for applications with Dapr
- Automatic sidecar health monitoring

### 2. Scaling
- Dapr sidecars automatically scale with applications
- Sidecar resource requirements configurable
- Horizontal pod autoscaling still applicable

### 3. Upgrades
- Dapr runtime upgrades managed separately from applications
- Sidecar injector for automatic sidecar injection
- Version management for Dapr runtime

## Integration with CQRS Pattern

### 1. Command Side with Dapr
- Commands sent via service invocation
- State updates using state management building block
- Commands published to Kafka via pub/sub

### 2. Query Side with Dapr
- Read models updated via event handlers
- Queries served directly from read-optimized stores
- Caching layer managed through Dapr state management

## Performance Considerations

### 1. Sidecar Overhead
- Dapr sidecars add minimal latency to requests
- Sidecar resource usage configurable
- Direct Dapr API calls bypass service invocation overhead

### 2. State Management Performance
- Redis-based state stores for low latency
- Connection pooling handled by Dapr
- Caching strategies for frequently accessed data

### 3. Pub/Sub Performance
- Kafka for high-throughput messaging
- Consumer group management by Dapr
- At-least-once delivery guarantee