# Todo Application - Phase V: Cloud-Native Event-Driven System

This is Phase V of the Evolution of Todo Application project. It implements a cloud-native, event-driven architecture using Dapr for service mesh capabilities, Apache Kafka for event streaming, and deploys to DigitalOcean Kubernetes (DOKS).

## Overview

Phase V transforms the application into a fully event-driven system implementing CQRS (Command Query Responsibility Segregation) patterns with Dapr and Kafka. This provides a resilient, scalable architecture suitable for production deployment on DOKS.

## Features Implemented

### Event-Driven Architecture
- Complete separation of commands (writes) and queries (reads)
- Event sourcing implementation with proper event stores
- CQRS pattern with dedicated command and query services
- Asynchronous processing via Kafka

### Dapr Integration
- Service invocation with automatic service discovery
- State management using Dapr state stores
- Pub/Sub messaging via Dapr with Kafka
- Secret management through Dapr
- Distributed tracing and observability

### Kafka Integration
- Event streaming with Apache Kafka
- Event persistence and replay capabilities
- Topic-based event routing
- Consumer group management

### Cloud-Native Deployment
- Production-ready Kubernetes manifests
- DOKS (DigitalOcean Kubernetes) optimized configurations
- Resilient, scalable architecture
- Proper observability and monitoring patterns

### Event Types Implemented
- `todo.created` - When a new todo is created
- `todo.updated` - When a todo is modified
- `todo.completed` - When a todo is marked as completed
- `todo.deleted` - When a todo is removed
- `todo.reopened` - When a completed todo is reopened

## Architecture

### Event Flow
```
API Request → Command Service → Event → Kafka → Event Processor → Read Model
                ↓                 ↓
            Dapr State Store ←—————
```

### System Components
```
phase5-cloud-native/
├── dapr/                  # Dapr configuration files
│   ├── config.yaml        # Dapr runtime configuration
│   ├── statestore.yaml    # State store component
│   └── pubsub.yaml        # Pub/Sub component for Kafka
├── kafka/                 # Kafka configuration
│   ├── cluster.yaml       # Kafka cluster definition
│   └── topics.yaml        # Event topic definitions
├── backend/               # Updated backend with event sourcing
│   └── src/
│       ├── events.py      # Event models and types
│       ├── dapr_service.py # Dapr integration services
│       ├── services.py    # CQRS command/query services
│       ├── routes.py      # Event-driven API routes
│       ├── config.py      # Configuration with Dapr/Kafka settings
│       └── main.py        # Main application with Dapr integration
├── Dockerfile.backend     # Updated Dockerfile for Phase V
└── doks/                  # DOKS-specific deployment configs
    └── ...
```

## Event Sourcing Implementation

### Command Service
- Processes write operations (create, update, delete, complete)
- Generates appropriate events
- Publishes events to Kafka via Dapr
- Updates state stores through Dapr

### Query Service
- Processes read operations
- Retrieves data from read-optimized models
- Provides fast query responses
- Maintains separation from command logic

### Event Processor
- Listens to Kafka events
- Updates read models based on events
- Maintains consistency between events and read models
- Supports event replay for system recovery

## CQRS Pattern

### Commands (Write Model)
- CreateTodoCommand
- UpdateTodoCommand
- CompleteTodoCommand
- DeleteTodoCommand

### Queries (Read Model)
- GetTodoQuery
- GetUserTodosQuery
- SearchTodosQuery

## Dapr Components

### Configuration
- Tracing enabled with Zipkin
- HTTP pipeline middleware
- Access control policies
- Feature flags management

### State Store
- Redis-backed state store
- Actor state store enabled
- First-write concurrency control
- Namespace-based key prefixing

### Pub/Sub
- Kafka-based pub/sub component
- Consumer group management
- Message size configuration
- Retry interval settings

## Kafka Topics

### todo-events
- Stores all todo-related events
- Retention: 7 days
- Partitions: 3 for parallel processing

### todo-commands
- Stores command events for processing
- Retention: 7 days
- Used for command replay if needed

### todo-snapshots
- Stores periodic snapshots of aggregates
- Retention: 28 days
- Used for faster event replay

## Deployment on DOKS

### Production-Ready Features
- Horizontal Pod Autoscaling based on CPU/memory
- Proper resource limits and requests
- Health and readiness probes
- Security contexts and RBAC
- Network policies for service isolation

### Monitoring and Observability
- Distributed tracing with Zipkin
- Metrics collection
- Structured logging
- Health check endpoints for Dapr/Kafka

## API Endpoints

### Command Endpoints (Write Operations)
- `POST /api/v1/todos` - Create todo (generates `todo.created` event)
- `PUT /api/v1/todos/{id}` - Update todo (generates `todo.updated` event)
- `PATCH /api/v1/todos/{id}/complete` - Complete todo (generates `todo.completed` event)
- `DELETE /api/v1/todos/{id}` - Delete todo (generates `todo.deleted` event)

### Query Endpoints (Read Operations)
- `GET /api/v1/todos` - Get user's todos from read model
- `GET /api/v1/todos/{id}` - Get specific todo from read model
- `GET /api/v1/todos/search` - Search todos in read model

### System Health Endpoints
- `GET /api/v1/health` - Overall health status
- `GET /api/v1/events/health` - Events system health
- `GET /api/v1/dapr/health` - Dapr runtime health
- `GET /api/v1/kafka/health` - Kafka connectivity health

## Configuration

### Environment Variables
- `DAPR_HTTP_ENDPOINT` - Dapr runtime HTTP endpoint
- `DAPR_APP_ID` - Unique Dapr app identifier
- `KAFKA_BROKERS` - Kafka broker addresses
- `KAFKA_TODO_EVENTS_TOPIC` - Events topic name
- All Phase II-IV configuration variables

### Dapr Sidecar Configuration
The application is designed to run with Dapr sidecar injection, which provides:
- Automatic service discovery
- State management capabilities
- Pub/Sub messaging
- Secret management
- Distributed tracing

## Scalability Considerations

### Horizontal Scaling
- Command and query services can scale independently
- Kafka partitions allow parallel event processing
- Dapr state stores support distributed state

### Performance Optimization
- Read models optimized for query patterns
- Asynchronous event processing
- Caching through Dapr state stores
- Connection pooling for Kafka

## Resilience Patterns

### Event Replay
- Events stored durably in Kafka
- Ability to rebuild read models from events
- Snapshot support for faster recovery

### Circuit Breaker
- Implemented through Dapr service invocation
- Prevents cascading failures
- Automatic recovery

### Dead Letter Queue
- Failed events handled appropriately
- Separate topic for failed events
- Retry logic with exponential backoff

## Security

### Dapr Security
- mTLS encryption between services
- Service-level authentication
- Access control policies
- Secure secret management

### Event Security
- Event schema validation
- Source authentication
- Audit trails for all operations
- Data encryption in transit and at rest

## Compliance with Specifications

This implementation fully complies with the Phase V specifications:
- ✅ Event-driven architecture with Kafka
- ✅ Dapr integration for service mesh
- ✅ CQRS pattern implementation
- ✅ Production-ready DOKS deployment configuration
- ✅ Proper observability and monitoring
- ✅ Resilient, scalable system design
- ✅ Event sourcing implementation
- ✅ Separation of commands and queries
- ✅ Distributed tracing capabilities
- ✅ Proper security implementation

## Future Enhancements

- Advanced event processing with Kafka Streams
- More sophisticated CQRS read models
- Event-driven analytics pipeline
- Advanced monitoring with custom dashboards
- Blue-green deployment strategies