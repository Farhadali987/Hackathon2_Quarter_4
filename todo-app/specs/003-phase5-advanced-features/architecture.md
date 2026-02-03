# Phase V: Event-Driven Architecture with Dapr and Redpanda

**Feature Branch**: `003-phase5-advanced-features`
**Created**: 2026-01-11
**Status**: Architecture Specification

## Architecture Overview

Phase V implements a cloud-native, event-driven microservices architecture using Dapr for infrastructure abstraction and Redpanda/Kafka for event streaming. The system follows CQRS (Command Query Responsibility Segregation) and Event Sourcing patterns for scalability, auditability, and real-time synchronization.

## High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              KUBERNETES CLUSTER                              │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                         INGRESS CONTROLLER                          │    │
│  │                    (TLS/SSL, Load Balancing)                        │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                    │                                         │
│                                    ▼                                         │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                         FRONTEND SERVICE                            │    │
│  │                  Next.js 14 + TypeScript + Tailwind                 │    │
│  │                    (Static Site + API Routes)                       │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                    │                                         │
│                                    ▼                                         │
│  ┌────────────────────────────────────────────────────────────────────┐    │
│  │                          API GATEWAY                                │    │
│  │                  (Authentication, Rate Limiting)                    │    │
│  └────────────────────────────────────────────────────────────────────┘    │
│                                    │                                         │
│         ┌──────────────────────────┼──────────────────────────┐            │
│         ▼                          ▼                          ▼             │
│  ┌─────────────┐          ┌─────────────┐          ┌─────────────┐        │
│  │  COMMAND    │          │   QUERY     │          │     AI      │        │
│  │  SERVICE    │          │  SERVICE    │          │  SERVICE    │        │
│  │             │          │             │          │             │        │
│  │  FastAPI    │          │  FastAPI    │          │  FastAPI    │        │
│  │  + Dapr     │          │  + Dapr     │          │  + Dapr     │        │
│  └─────────────┘          └─────────────┘          └─────────────┘        │
│         │                          │                          │             │
│         │ Publish Events           │ Subscribe Events         │             │
│         ▼                          ▼                          ▼             │
│  ┌──────────────────────────────────────────────────────────────────┐     │
│  │                    DAPR PUB/SUB COMPONENT                         │     │
│  │                     (Redpanda/Kafka Broker)                       │     │
│  └──────────────────────────────────────────────────────────────────┘     │
│         │                          │                          │             │
│         │                          │                          │             │
│         ▼                          ▼                          ▼             │
│  ┌─────────────┐          ┌─────────────┐          ┌─────────────┐        │
│  │   EVENT     │          │   QUERY     │          │  REMINDER   │        │
│  │   STORE     │          │   STORE     │          │  SERVICE    │        │
│  │             │          │             │          │             │        │
│  │ PostgreSQL  │          │ PostgreSQL  │          │  FastAPI    │        │
│  │ (Write DB)  │          │  (Read DB)  │          │  + Dapr     │        │
│  └─────────────┘          └─────────────┘          └─────────────┘        │
│         │                          │                          │             │
│         │                          │                          │             │
│         └──────────────────────────┴──────────────────────────┘            │
│                                    │                                         │
│                                    ▼                                         │
│  ┌──────────────────────────────────────────────────────────────────┐     │
│  │                    DAPR STATE COMPONENT                           │     │
│  │                        (Redis State Store)                        │     │
│  └──────────────────────────────────────────────────────────────────┘     │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────┐     │
│  │                  OBSERVABILITY STACK                              │     │
│  │                                                                    │     │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │     │
│  │  │  Prometheus  │  │   Grafana    │  │    Jaeger    │           │     │
│  │  │   (Metrics)  │  │ (Dashboards) │  │   (Traces)   │           │     │
│  │  └──────────────┘  └──────────────┘  └──────────────┘           │     │
│  └──────────────────────────────────────────────────────────────────┘     │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘

External Services:
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│ Redpanda Cloud  │  │  Neon Postgres  │  │   OpenAI API    │
│  (Event Broker) │  │   (Database)    │  │  (AI Service)   │
└─────────────────┘  └─────────────────┘  └─────────────────┘
```

## Service Architecture

### 1. Command Service (Write Operations)

**Responsibilities**:
- Handle all write operations (create, update, delete tasks)
- Validate commands and business rules
- Publish domain events to event stream
- Store events in event store (event sourcing)

**Technology Stack**:
- FastAPI for REST API
- Dapr Pub/Sub for event publishing
- Dapr State API for transient state
- PostgreSQL for event store

**Endpoints**:
- `POST /api/v1/tasks` - Create task
- `PUT /api/v1/tasks/{id}` - Update task
- `DELETE /api/v1/tasks/{id}` - Delete task
- `POST /api/v1/tasks/{id}/complete` - Complete task
- `POST /api/v1/tasks/{id}/recurring` - Set recurring schedule

**Event Publishing**:
- `task.created`
- `task.updated`
- `task.deleted`
- `task.completed`
- `task.recurring.scheduled`

### 2. Query Service (Read Operations)

**Responsibilities**:
- Handle all read operations (list, search, filter tasks)
- Maintain optimized read models (projections)
- Subscribe to domain events and update projections
- Provide fast query responses

**Technology Stack**:
- FastAPI for REST API
- Dapr Pub/Sub for event subscription
- PostgreSQL for read models (denormalized)
- Redis for caching (via Dapr State API)

**Endpoints**:
- `GET /api/v1/tasks` - List tasks with filters
- `GET /api/v1/tasks/{id}` - Get task details
- `GET /api/v1/tasks/search` - Advanced search
- `GET /api/v1/tasks/tags` - List all tags
- `GET /api/v1/tasks/upcoming` - Tasks with upcoming due dates

**Event Subscriptions**:
- `task.created` → Update read model
- `task.updated` → Update read model
- `task.deleted` → Remove from read model
- `task.completed` → Update status in read model

### 3. Reminder Service

**Responsibilities**:
- Monitor tasks with due dates
- Generate reminder events based on schedules
- Handle recurring task generation
- Manage notification delivery

**Technology Stack**:
- FastAPI for internal API
- Dapr Bindings for cron triggers
- Dapr Pub/Sub for reminder events
- Redis for reminder state (via Dapr State API)

**Event Publishing**:
- `reminder.due` - Task reminder triggered
- `task.recurring.generated` - New recurring task instance created

**Event Subscriptions**:
- `task.created` → Schedule reminders if due date set
- `task.updated` → Update reminder schedules
- `task.deleted` → Cancel reminders

### 4. AI Service (Chatbot)

**Responsibilities**:
- Natural language processing for task operations
- AI-powered task suggestions
- Voice command processing
- MCP tool integration

**Technology Stack**:
- FastAPI for chat API
- OpenAI GPT for NLP
- Dapr Service Invocation for command/query calls
- MCP server for tool integration

**Endpoints**:
- `POST /api/v1/chat` - Chat with AI assistant
- `POST /api/v1/chat/voice` - Voice command processing

**Service Invocation**:
- Calls Command Service for write operations
- Calls Query Service for read operations

## Event-Driven Communication

### Event Flow: Create Task

```
1. User → Frontend → API Gateway → Command Service
2. Command Service validates request
3. Command Service stores event in Event Store
4. Command Service publishes "task.created" event to Dapr Pub/Sub
5. Dapr Pub/Sub forwards event to Redpanda/Kafka
6. Query Service subscribes to "task.created" event
7. Query Service updates read model in PostgreSQL
8. Reminder Service subscribes to "task.created" event
9. Reminder Service schedules reminder if due date exists
10. Frontend polls Query Service for updated task list
```

### Event Flow: Update Task

```
1. User → Frontend → API Gateway → Command Service
2. Command Service validates update
3. Command Service stores event in Event Store
4. Command Service publishes "task.updated" event
5. Query Service updates read model
6. Reminder Service updates reminder schedule
7. Frontend receives updated task data
```

### Event Flow: Recurring Task Generation

```
1. Dapr Cron Binding triggers Reminder Service (every minute)
2. Reminder Service checks for due recurring tasks
3. Reminder Service publishes "task.recurring.generated" event
4. Command Service subscribes and creates new task instance
5. Command Service publishes "task.created" event
6. Query Service updates read model with new task
```

## CQRS Pattern Implementation

### Write Model (Command Side)

**Event Store Schema**:
```sql
CREATE TABLE events (
    id UUID PRIMARY KEY,
    aggregate_id UUID NOT NULL,
    aggregate_type VARCHAR(50) NOT NULL,
    event_type VARCHAR(100) NOT NULL,
    event_data JSONB NOT NULL,
    metadata JSONB,
    version INTEGER NOT NULL,
    created_at TIMESTAMP NOT NULL,
    user_id UUID NOT NULL
);

CREATE INDEX idx_events_aggregate ON events(aggregate_id, version);
CREATE INDEX idx_events_type ON events(event_type);
CREATE INDEX idx_events_created ON events(created_at);
```

**Event Sourcing Benefits**:
- Complete audit trail of all changes
- Ability to replay events to rebuild state
- Temporal queries (state at any point in time)
- Event-driven architecture foundation

### Read Model (Query Side)

**Optimized Read Schema**:
```sql
CREATE TABLE tasks_read (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    title VARCHAR(500) NOT NULL,
    description TEXT,
    status VARCHAR(20) NOT NULL,
    priority VARCHAR(20),
    due_date TIMESTAMP,
    tags TEXT[],
    recurring_pattern JSONB,
    completed_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL,
    search_vector TSVECTOR
);

CREATE INDEX idx_tasks_user ON tasks_read(user_id);
CREATE INDEX idx_tasks_status ON tasks_read(status);
CREATE INDEX idx_tasks_due_date ON tasks_read(due_date);
CREATE INDEX idx_tasks_tags ON tasks_read USING GIN(tags);
CREATE INDEX idx_tasks_search ON tasks_read USING GIN(search_vector);
```

**Projection Updates**:
- Asynchronous updates via event subscriptions
- Eventually consistent (typically < 100ms lag)
- Optimized for query performance

## Dapr Components

### 1. Pub/Sub Component (Redpanda/Kafka)

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: pubsub
spec:
  type: pubsub.kafka
  version: v1
  metadata:
  - name: brokers
    value: "redpanda-cloud-broker:9092"
  - name: authType
    value: "password"
  - name: saslUsername
    secretKeyRef:
      name: redpanda-secret
      key: username
  - name: saslPassword
    secretKeyRef:
      name: redpanda-secret
      key: password
```

### 2. State Store Component (Redis)

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: statestore
spec:
  type: state.redis
  version: v1
  metadata:
  - name: redisHost
    value: "redis-master:6379"
  - name: redisPassword
    secretKeyRef:
      name: redis-secret
      key: password
```

### 3. Secrets Component (Kubernetes)

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: kubernetes-secrets
spec:
  type: secretstores.kubernetes
  version: v1
  metadata: []
```

### 4. Cron Binding Component

```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: reminder-cron
spec:
  type: bindings.cron
  version: v1
  metadata:
  - name: schedule
    value: "@every 1m"
```

## Data Flow Patterns

### Pattern 1: Command → Event → Projection

```
Command Service                Query Service
     │                              │
     │ 1. Validate Command          │
     │                              │
     │ 2. Store Event               │
     │                              │
     │ 3. Publish Event             │
     ├──────────────────────────────▶
     │                              │
     │                         4. Subscribe Event
     │                              │
     │                         5. Update Projection
     │                              │
     │                         6. Cache Result
```

### Pattern 2: Scheduled Task → Event → Action

```
Dapr Cron Binding          Reminder Service          Command Service
     │                           │                          │
     │ 1. Trigger Every Minute   │                          │
     ├──────────────────────────▶│                          │
     │                           │                          │
     │                      2. Check Due Tasks              │
     │                           │                          │
     │                      3. Publish Event                │
     │                           ├─────────────────────────▶│
     │                           │                          │
     │                           │                    4. Create Task
     │                           │                          │
     │                           │                    5. Publish Event
```

### Pattern 3: AI Service → Command/Query Invocation

```
AI Service              Dapr Sidecar           Command/Query Service
     │                        │                          │
     │ 1. Process NLP         │                          │
     │                        │                          │
     │ 2. Invoke Service      │                          │
     ├───────────────────────▶│                          │
     │                        │                          │
     │                        │ 3. Service-to-Service    │
     │                        ├─────────────────────────▶│
     │                        │                          │
     │                        │ 4. Response              │
     │                        │◀─────────────────────────┤
     │                        │                          │
     │ 5. Return to User      │                          │
     │◀───────────────────────┤                          │
```

## Scalability and Resilience

### Horizontal Scaling

- **Command Service**: 3+ replicas (stateless)
- **Query Service**: 5+ replicas (read-heavy, stateless)
- **AI Service**: 2+ replicas (stateless)
- **Reminder Service**: 1 replica (leader election via Dapr)

### Resilience Patterns

1. **Circuit Breaker**: Dapr automatically handles service failures
2. **Retry Logic**: Configurable retry policies for event delivery
3. **Bulkhead**: Service isolation prevents cascading failures
4. **Rate Limiting**: API Gateway enforces rate limits
5. **Health Checks**: Kubernetes probes for liveness and readiness

### Event Delivery Guarantees

- **At-Least-Once Delivery**: Kafka/Redpanda guarantees
- **Idempotency**: Event handlers must be idempotent
- **Ordering**: Partition keys ensure ordering per aggregate
- **Replay**: Event store enables event replay for recovery

## Security Architecture

### Authentication Flow

```
User → Frontend → API Gateway (JWT Validation) → Services
                       │
                       ▼
                 Dapr Middleware
                       │
                       ▼
                 Service Logic
```

### Authorization

- JWT tokens contain user ID and roles
- Services validate user ownership of resources
- Kubernetes RBAC for service-to-service communication

### Secrets Management

- Kubernetes Secrets for sensitive data
- Dapr Secrets API for application access
- No secrets in environment variables or code
- Automatic secret rotation support

## Observability Architecture

### Metrics Collection

```
Services → Prometheus Metrics Endpoint → Prometheus Server → Grafana
              (Dapr Sidecar)
```

**Key Metrics**:
- Request rate, latency, error rate (RED metrics)
- Event publishing/subscription rates
- Database query performance
- Cache hit/miss rates
- Resource utilization (CPU, memory)

### Distributed Tracing

```
Services → OpenTelemetry SDK → Dapr Sidecar → Jaeger Collector → Jaeger UI
```

**Trace Context**:
- Correlation IDs propagated across services
- Span creation for each operation
- Parent-child span relationships
- Trace sampling (10% in production)

### Logging

```
Services → Structured JSON Logs → Stdout → Kubernetes → Loki/ELK
```

**Log Structure**:
```json
{
  "timestamp": "2026-01-11T10:30:00Z",
  "level": "INFO",
  "service": "command-service",
  "correlation_id": "abc-123-def",
  "user_id": "user-456",
  "event_type": "task.created",
  "message": "Task created successfully"
}
```

## Deployment Architecture

### Kubernetes Resources

- **Deployments**: Stateless services (Command, Query, AI)
- **StatefulSets**: Stateful services (Databases, Kafka)
- **Services**: Internal service discovery
- **Ingress**: External traffic routing with TLS
- **ConfigMaps**: Application configuration
- **Secrets**: Sensitive data (credentials, API keys)
- **HPA**: Horizontal Pod Autoscaler for auto-scaling

### Namespace Organization

```
todo-app-prod/
├── frontend/
├── command-service/
├── query-service/
├── ai-service/
├── reminder-service/
├── dapr-system/
├── monitoring/
└── databases/
```

## Performance Optimization

### Caching Strategy

- **Query Service**: Redis cache for frequently accessed data
- **TTL**: 5 minutes for task lists, 1 hour for tags
- **Cache Invalidation**: Event-driven (on task updates)

### Database Optimization

- **Read Replicas**: PostgreSQL read replicas for Query Service
- **Connection Pooling**: PgBouncer for connection management
- **Indexing**: Optimized indexes for common queries
- **Partitioning**: Time-based partitioning for event store

### Event Processing

- **Batch Processing**: Process events in batches where possible
- **Parallel Processing**: Multiple consumer groups for scalability
- **Backpressure**: Rate limiting on event publishing

## Migration Strategy (Phase III → Phase V)

### Step 1: Parallel Run (Week 1-2)

- Deploy Phase V alongside Phase III
- Route read traffic to Phase V Query Service
- Keep Phase III as write source
- Validate data consistency

### Step 2: Event Sourcing Migration (Week 3-4)

- Replay Phase III database to generate events
- Populate event store with historical data
- Build read models from events
- Validate projections match source data

### Step 3: Write Traffic Migration (Week 5-6)

- Route 10% write traffic to Phase V Command Service
- Monitor for errors and performance
- Gradually increase to 100%
- Keep Phase III as fallback

### Step 4: Decommission Phase III (Week 7-8)

- Verify all traffic on Phase V
- Archive Phase III data
- Remove Phase III services
- Update documentation

## References

- [Dapr Documentation](https://docs.dapr.io/)
- [CQRS Pattern](https://martinfowler.com/bliki/CQRS.html)
- [Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html)
- [Kubernetes Best Practices](https://kubernetes.io/docs/concepts/configuration/overview/)
