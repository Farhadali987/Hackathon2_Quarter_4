# Dapr Specification

## Overview

This document defines the Dapr (Distributed Application Runtime) components and configurations required for Phase V of the Evolution of Todo project. Dapr will be used to implement advanced cloud-native patterns including service-to-service invocation, state management, pub/sub messaging, secret management, and resource bindings.

## Dapr Components

### 1. State Management

#### Component Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-statestore
spec:
  type: state.redis
  version: v1
  metadata:
  - name: redisHost
    value: redis-master:6379
  - name: redisPassword
    secretKeyRef:
      name: redis-password
      key: redis-password
  - name: actorStateStore
    value: "true"
  - name: concurrency
    value: "first-writer"
  - name: keyPrefix
    value: "todoapp"
```

#### Usage Patterns
- **Task State**: Store and retrieve task information
- **User Sessions**: Manage user authentication state
- **Application Cache**: Cache frequently accessed data
- **Workflow State**: Track long-running task workflows

#### Operations
| Operation | Method | Description |
|-----------|--------|-------------|
| Save State | POST /v1.0/state/{storeName} | Save key-value pairs to state store |
| Get State | GET /v1.0/state/{storeName}/{key} | Retrieve value for a specific key |
| Delete State | DELETE /v1.0/state/{storeName}/{key} | Remove a key-value pair |
| Transaction | POST /v1.0/state/{storeName}/transaction | Execute multiple operations atomically |
| Bulk Get | GET /v1.0/state/{storeName}/bulk | Retrieve multiple values at once |

### 2. Pub/Sub Messaging

#### Component Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-pubsub
spec:
  type: pubsub.kafka
  version: v1
  metadata:
  - name: brokers
    value: "redpanda-cluster:9092"
  - name: consumerGroup
    value: "todo-app-consumer-group"
  - name: clientID
    value: "todo-app"
  - name: authType
    value: "none"
  - name: maxMessageBytes
    value: "1048576"
  - name: consumeRetryInterval
    value: "200ms"
```

#### Topics Design
| Topic Name | Purpose | Message Schema |
|------------|---------|----------------|
| task.created | Notify when a new task is created | `{id: string, title: string, description: string, userId: string, createdAt: datetime}` |
| task.updated | Notify when a task is updated | `{id: string, title: string, description: string, status: string, updatedAt: datetime}` |
| task.completed | Notify when a task is completed | `{id: string, completedAt: datetime, userId: string}` |
| task.deleted | Notify when a task is deleted | `{id: string, deletedAt: datetime, userId: string}` |
| user.reminder | Schedule task reminders | `{taskId: string, userId: string, reminderTime: datetime, message: string}` |

#### Operations
| Operation | Method | Description |
|-----------|--------|-------------|
| Publish | POST /v1.0/publish/{pubsubname}/{topic} | Publish a message to a topic |
| Subscribe | GET /v1.0/subscriptions/{pubsubname} | Subscribe to topics with handlers |
| Bulk Publish | POST /v1.0/publish/{pubsubname}/{topic}/batch | Publish multiple messages |

### 3. Service-to-Service Invocation

#### Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Configuration
metadata:
  name: todo-dapr-config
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
  - name: InputBindingConcurrency
    enabled: true
```

#### Service Invocation Patterns
- **Direct Invocation**: Call specific services by app ID
- **Load Balancing**: Automatic load distribution across service instances
- **Retry Policies**: Configurable retry mechanisms for failed calls
- **Circuit Breaker**: Prevent cascading failures
- **mTLS**: Secure communication between services

#### Operations
| Operation | Method | Description |
|-----------|--------|-------------|
| Invoke Service | POST /v1.0/invoke/{appId}/method/{method} | Invoke a method on another service |
| Metadata | GET /v1.0/metadata | Get Dapr sidecar metadata |
| Health Check | GET /v1.0/healthz | Check Dapr sidecar health |

### 4. Secret Management

#### Component Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-secret-store
spec:
  type: secretstores.kubernetes
  version: v1
  metadata: []
---
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-vault-secrets
spec:
  type: secretstores.hashicorp.vault
  version: v1
  metadata:
  - name: vaultAddr
    value: "https://vault:8200"
  - name: skipVerify
    value: "false"
  - name: scheme
    value: "https"
  - name: roleName
    value: "dapr-role"
  - name: mountPath
    value: "secret"
```

#### Secret References
| Secret Name | Purpose | Access Scope |
|-------------|---------|--------------|
| db-password | Database connection password | Backend services only |
| jwt-secret | JWT signing key | Authentication service |
| openai-api-key | OpenAI API key | AI services only |
| smtp-password | Email service password | Notification service |
| oauth-client-secret | OAuth provider secrets | Authentication service |

#### Operations
| Operation | Method | Description |
|-----------|--------|-------------|
| Get Secret | GET /v1.0/secrets/{secretStoreName}/{key} | Retrieve a specific secret |
| Bulk Get Secrets | GET /v1.0/secrets/{secretStoreNewton bulk | Retrieve multiple secrets |

### 5. Resource Bindings

#### Input Binding Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-cron-binding
spec:
  type: bindings.cron
  version: v1
  metadata:
  - name: schedule
    value: "@every 30m"
---
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-http-binding
spec:
  type: bindings.http
  version: v1
  metadata:
  - name: url
    value: "https://api.example.com/webhook"
  - name: method
    value: "POST"
```

#### Output Binding Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-email-output
spec:
  type: bindings.smtp
  version: v1
  metadata:
  - name: host
    value: "smtp.example.com"
  - name: port
    value: "587"
  - name: user
    value: "user@example.com"
  - name: password
    secretKeyRef:
      name: smtp-password
      key: smtp-password
  - name: skipTLSVerify
    value: "false"
```

#### Binding Operations
| Operation | Method | Description |
|-----------|--------|-------------|
| Read from Binding | GET /v1.0/bindings/{name} | Read data from input binding |
| Write to Binding | POST /v1.0/bindings/{name} | Send data to output binding |

## Dapr Sidecar Configuration

### 1. Annotation Requirements
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: todo-frontend
spec:
  template:
    metadata:
      annotations:
        dapr.io/enabled: "true"
        dapr.io/app-id: "todo-frontend"
        dapr.io/app-port: "3000"
        dapr.io/app-protocol: "http"
        dapr.io/app-max-concurrency: "10"
        dapr.io/enable-metrics: "true"
        dapr.io/metrics-port: "9090"
        dapr.io/enable-tracing: "true"
        dapr.io/config: "todo-dapr-config"
        dapr.io/log-level: "info"
```

### 2. Resource Requirements
- **CPU**: Minimum 100m, Limit 500m per sidecar
- **Memory**: Minimum 128Mi, Limit 512Mi per sidecar
- **Storage**: No persistent storage required
- **Network**: Access to all required services and external endpoints

## Application Integration

### 1. Task Service Dapr Integration
```go
// Example Go code for Dapr integration
import (
    "context"
    "encoding/json"
    
    "github.com/dapr/go-sdk/client"
)

func (s *TaskService) CreateTask(ctx context.Context, task *Task) error {
    // Save task to state store
    client, err := client.NewClient()
    if err != nil {
        return err
    }
    defer client.Close()
    
    // Save to state
    data, _ := json.Marshal(task)
    err = client.SaveState(ctx, "todo-statestore", task.ID, data)
    if err != nil {
        return err
    }
    
    // Publish event
    eventData, _ := json.Marshal(map[string]interface{}{
        "id": task.ID,
        "title": task.Title,
        "userId": task.UserID,
        "createdAt": task.CreatedAt,
    })
    
    return client.PublishEvent(ctx, "todo-pubsub", "task.created", eventData)
}
```

### 2. Notification Service Dapr Integration
```javascript
// Example JavaScript code for Dapr integration
const express = require('express');
const { DaprClient } = require('@dapr/dapr');

const client = new DaprClient('localhost', '3500');
const app = express();

app.post('/subscribe/task.completed', async (req, res) => {
    const taskData = req.body;
    
    // Send notification via SMTP binding
    await client.binding.send('todo-email-output', 'create', {
        metadata: {
            emailTo: taskData.userEmail,
            subject: 'Task Completed',
            body: `Task "${taskData.title}" has been completed!`
        }
    });
    
    res.sendStatus(200);
});

// Subscribe to task completion events
app.get('/dapr/subscribe', (req, res) => {
    res.json([
        {
            pubsubname: 'todo-pubsub',
            topic: 'task.completed',
            route: '/subscribe/task.completed'
        }
    ]);
});
```

## Security Considerations

### 1. Service Communication Security
- **mTLS**: Enforce mutual TLS for all service communications
- **Authentication**: Verify service identities using Dapr's built-in authentication
- **Authorization**: Implement access control policies for service-to-service calls
- **Encryption**: Encrypt all data in transit between services

### 2. Secret Security
- **Least Privilege**: Grant services access only to required secrets
- **Rotation**: Implement secret rotation policies
- **Auditing**: Log all secret access for security monitoring
- **Validation**: Validate secret values before use

### 3. Component Security
- **Access Control**: Restrict access to Dapr components
- **Input Validation**: Validate all inputs to Dapr APIs
- **Rate Limiting**: Implement rate limiting for Dapr APIs
- **Monitoring**: Monitor Dapr component usage for anomalies

## Monitoring and Observability

### 1. Metrics Collection
- **Application Metrics**: Track custom application metrics
- **Dapr Metrics**: Monitor Dapr sidecar performance
- **State Store Metrics**: Monitor state store operations
- **Pub/Sub Metrics**: Track message publishing and consumption

### 2. Distributed Tracing
- **Trace Context**: Propagate trace context across service calls
- **Span Collection**: Collect spans for all service interactions
- **Visualization**: Visualize traces in monitoring dashboards
- **Analysis**: Identify performance bottlenecks through traces

### 3. Logging
- **Structured Logging**: Use structured logging format
- **Correlation IDs**: Include correlation IDs in logs
- **Centralized Logging**: Aggregate logs in centralized system
- **Log Retention**: Implement appropriate log retention policies

## Error Handling and Resilience

### 1. Retry Policies
- **Configurable Retries**: Allow configuring retry policies per service
- **Exponential Backoff**: Implement exponential backoff for retries
- **Circuit Breaker**: Prevent cascading failures with circuit breakers
- **Timeout Handling**: Set appropriate timeouts for all operations

### 2. Fault Tolerance
- **Graceful Degradation**: Services should degrade gracefully when dependencies fail
- **Fallback Mechanisms**: Implement fallback behaviors for critical operations
- **Health Checks**: Implement comprehensive health checks
- **Self-Healing**: Automatically recover from transient failures

## Success Criteria

- Dapr components configured and operational in Kubernetes
- State management working for all required data types
- Pub/sub messaging implemented for all required event types
- Service-to-service invocation secured with mTLS
- Secret management protecting all sensitive information
- Resource bindings configured for external integrations
- Distributed tracing providing visibility into service interactions
- Error handling and resilience patterns implemented
- Performance benchmarks met with Dapr overhead minimized
- Security best practices implemented throughout Dapr configuration