# Phase V: Event-Driven Architecture Specification

**Feature Branch**: `003-phase5-advanced-features`
**Created**: 2026-01-11
**Status**: Event Schema Specification

## Overview

This specification defines the event-driven communication patterns, Kafka/Redpanda topics, event schemas, producers, and consumers for Phase V. All service-to-service communication for state changes flows through events, implementing the CQRS and Event Sourcing patterns.

## Event-Driven Principles

### Core Principles

1. **Events as Source of Truth**: All state changes are captured as immutable events
2. **Asynchronous Communication**: Services communicate via events, not direct calls
3. **Event Sourcing**: Complete audit trail by storing all events
4. **CQRS**: Separate command (write) and query (read) models
5. **At-Least-Once Delivery**: Events may be delivered multiple times; handlers must be idempotent
6. **Event Versioning**: Events are versioned for backward compatibility

### Event Naming Convention

Format: `{domain}.{entity}.{action}`

Examples:
- `task.created`
- `task.updated`
- `task.deleted`
- `task.completed`
- `reminder.due`
- `task.recurring.generated`

## Kafka/Redpanda Topics

### Topic Configuration

| Topic Name | Partitions | Replication Factor | Retention | Purpose |
|------------|------------|-------------------|-----------|---------|
| `task-events` | 6 | 3 | 30 days | All task-related events |
| `reminder-events` | 3 | 3 | 7 days | Reminder notifications |
| `user-events` | 3 | 3 | 90 days | User account events |
| `system-events` | 2 | 3 | 7 days | System health and metrics |
| `dead-letter-queue` | 2 | 3 | 30 days | Failed event processing |

### Partition Strategy

**Task Events**: Partition by `user_id` to ensure ordering per user
```python
partition_key = event.user_id
```

**Reminder Events**: Partition by `task_id` to ensure ordering per task
```python
partition_key = event.task_id
```

**User Events**: Partition by `user_id`
```python
partition_key = event.user_id
```

## Event Schemas

### Base Event Schema

All events inherit from this base schema:

```typescript
interface BaseEvent {
  event_id: string;           // UUID v4
  event_type: string;          // e.g., "task.created"
  event_version: string;       // Semantic version (e.g., "1.0.0")
  timestamp: string;           // ISO 8601 UTC timestamp
  correlation_id: string;      // For distributed tracing
  causation_id?: string;       // ID of event that caused this event
  user_id: string;             // User who triggered the event
  metadata: EventMetadata;
}

interface EventMetadata {
  source_service: string;      // Service that published the event
  source_ip?: string;          // Client IP (if applicable)
  user_agent?: string;         // Client user agent (if applicable)
  request_id?: string;         // Original HTTP request ID
}
```

### Task Events

#### 1. task.created (v1.0.0)

Published when a new task is created.

```typescript
interface TaskCreatedEvent extends BaseEvent {
  event_type: "task.created";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    title: string;
    description?: string;
    status: "pending";
    priority?: "low" | "medium" | "high" | "urgent";
    due_date?: string;          // ISO 8601 timestamp
    tags: string[];             // Array of tag IDs
    recurring_pattern?: RecurringPattern;
    parent_recurring_id?: string;
    created_at: string;
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service, Reminder Service, AI Service (for learning)

#### 2. task.updated (v1.0.0)

Published when a task is modified.

```typescript
interface TaskUpdatedEvent extends BaseEvent {
  event_type: "task.updated";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    changes: {
      field: string;
      old_value: any;
      new_value: any;
    }[];
    updated_at: string;
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service, Reminder Service

#### 3. task.deleted (v1.0.0)

Published when a task is deleted.

```typescript
interface TaskDeletedEvent extends BaseEvent {
  event_type: "task.deleted";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    deleted_at: string;
    soft_delete: boolean;       // True if soft delete, false if hard delete
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service, Reminder Service

#### 4. task.completed (v1.0.0)

Published when a task is marked as completed.

```typescript
interface TaskCompletedEvent extends BaseEvent {
  event_type: "task.completed";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    completed_at: string;
    completion_time_seconds: number;  // Time from creation to completion
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service, Reminder Service, Analytics Service (future)

#### 5. task.status.changed (v1.0.0)

Published when task status changes (pending → in_progress → completed).

```typescript
interface TaskStatusChangedEvent extends BaseEvent {
  event_type: "task.status.changed";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    old_status: "pending" | "in_progress" | "completed" | "cancelled";
    new_status: "pending" | "in_progress" | "completed" | "cancelled";
    changed_at: string;
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service, Notification Service (future)

#### 6. task.priority.changed (v1.0.0)

Published when task priority changes.

```typescript
interface TaskPriorityChangedEvent extends BaseEvent {
  event_type: "task.priority.changed";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    old_priority?: "low" | "medium" | "high" | "urgent";
    new_priority?: "low" | "medium" | "high" | "urgent";
    changed_at: string;
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service

### Recurring Task Events

#### 7. task.recurring.scheduled (v1.0.0)

Published when a recurring pattern is set on a task.

```typescript
interface TaskRecurringScheduledEvent extends BaseEvent {
  event_type: "task.recurring.scheduled";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    recurring_pattern: RecurringPattern;
    next_occurrence: string;    // ISO 8601 timestamp
    scheduled_at: string;
  };
}
```

**Producers**: Command Service
**Consumers**: Reminder Service

#### 8. task.recurring.generated (v1.0.0)

Published when a new instance of a recurring task is generated.

```typescript
interface TaskRecurringGeneratedEvent extends BaseEvent {
  event_type: "task.recurring.generated";
  event_version: "1.0.0";
  data: {
    new_task_id: string;
    parent_recurring_id: string;
    user_id: string;
    occurrence_date: string;    // ISO 8601 date
    generated_at: string;
  };
}
```

**Producers**: Reminder Service
**Consumers**: Command Service (creates the task), Query Service

#### 9. task.recurring.stopped (v1.0.0)

Published when a recurring pattern is removed.

```typescript
interface TaskRecurringStoppedEvent extends BaseEvent {
  event_type: "task.recurring.stopped";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    recurring_pattern: RecurringPattern;  // The pattern that was stopped
    stopped_at: string;
    cancel_future_instances: boolean;
  };
}
```

**Producers**: Command Service
**Consumers**: Reminder Service, Query Service

### Reminder Events

#### 10. reminder.scheduled (v1.0.0)

Published when a reminder is scheduled for a task.

```typescript
interface ReminderScheduledEvent extends BaseEvent {
  event_type: "reminder.scheduled";
  event_version: "1.0.0";
  data: {
    reminder_id: string;
    task_id: string;
    user_id: string;
    remind_at: string;          // ISO 8601 timestamp
    reminder_type: "due_date" | "custom" | "recurring";
    scheduled_at: string;
  };
}
```

**Producers**: Reminder Service
**Consumers**: Notification Service (future)

#### 11. reminder.due (v1.0.0)

Published when a reminder time arrives.

```typescript
interface ReminderDueEvent extends BaseEvent {
  event_type: "reminder.due";
  event_version: "1.0.0";
  data: {
    reminder_id: string;
    task_id: string;
    user_id: string;
    task_title: string;
    task_due_date?: string;
    reminder_message: string;
    triggered_at: string;
  };
}
```

**Producers**: Reminder Service
**Consumers**: Notification Service (future), Frontend (via WebSocket in Phase VI)

#### 12. reminder.cancelled (v1.0.0)

Published when a reminder is cancelled (task completed or deleted).

```typescript
interface ReminderCancelledEvent extends BaseEvent {
  event_type: "reminder.cancelled";
  event_version: "1.0.0";
  data: {
    reminder_id: string;
    task_id: string;
    user_id: string;
    cancellation_reason: "task_completed" | "task_deleted" | "user_cancelled";
    cancelled_at: string;
  };
}
```

**Producers**: Reminder Service
**Consumers**: Notification Service (future)

#### 13. reminder.snoozed (v1.0.0)

Published when a user snoozes a reminder.

```typescript
interface ReminderSnoozedEvent extends BaseEvent {
  event_type: "reminder.snoozed";
  event_version: "1.0.0";
  data: {
    reminder_id: string;
    task_id: string;
    user_id: string;
    original_remind_at: string;
    snooze_until: string;       // ISO 8601 timestamp
    snoozed_at: string;
  };
}
```

**Producers**: Reminder Service
**Consumers**: Notification Service (future)

### Tag Events

#### 14. tag.created (v1.0.0)

Published when a new tag is created.

```typescript
interface TagCreatedEvent extends BaseEvent {
  event_type: "tag.created";
  event_version: "1.0.0";
  data: {
    tag_id: string;
    user_id: string;
    name: string;
    color: string;              // Hex color code
    created_at: string;
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service

#### 15. tag.deleted (v1.0.0)

Published when a tag is deleted.

```typescript
interface TagDeletedEvent extends BaseEvent {
  event_type: "tag.deleted";
  event_version: "1.0.0";
  data: {
    tag_id: string;
    user_id: string;
    name: string;
    affected_task_count: number;  // Number of tasks that had this tag
    deleted_at: string;
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service

#### 16. task.tags.updated (v1.0.0)

Published when tags are added or removed from a task.

```typescript
interface TaskTagsUpdatedEvent extends BaseEvent {
  event_type: "task.tags.updated";
  event_version: "1.0.0";
  data: {
    task_id: string;
    user_id: string;
    added_tags: string[];       // Array of tag IDs
    removed_tags: string[];     // Array of tag IDs
    current_tags: string[];     // Complete current tag list
    updated_at: string;
  };
}
```

**Producers**: Command Service
**Consumers**: Query Service

## Event Producers

### Command Service

**Publishes**:
- `task.created`
- `task.updated`
- `task.deleted`
- `task.completed`
- `task.status.changed`
- `task.priority.changed`
- `task.recurring.scheduled`
- `task.recurring.stopped`
- `tag.created`
- `tag.deleted`
- `task.tags.updated`

**Publishing Pattern**:
```python
async def publish_event(event: BaseEvent):
    """Publish event to Kafka via Dapr Pub/Sub"""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"http://localhost:{DAPR_HTTP_PORT}/v1.0/publish/pubsub/task-events",
            json=event.dict(),
            headers={"Content-Type": "application/json"}
        )
        response.raise_for_status()
```

### Reminder Service

**Publishes**:
- `reminder.scheduled`
- `reminder.due`
- `reminder.cancelled`
- `reminder.snoozed`
- `task.recurring.generated`

**Publishing Pattern**: Same as Command Service

## Event Consumers

### Query Service

**Subscribes to**:
- `task.created` → Insert into read model
- `task.updated` → Update read model
- `task.deleted` → Remove from read model
- `task.completed` → Update status in read model
- `task.status.changed` → Update status in read model
- `task.priority.changed` → Update priority in read model
- `task.recurring.generated` → Insert new task instance
- `tag.created` → Insert tag into read model
- `tag.deleted` → Remove tag from read model
- `task.tags.updated` → Update task-tag relationships

**Subscription Pattern**:
```python
@app.post("/dapr/subscribe")
async def subscribe():
    """Dapr subscription endpoint"""
    return [
        {
            "pubsubname": "pubsub",
            "topic": "task-events",
            "route": "/events/task"
        }
    ]

@app.post("/events/task")
async def handle_task_event(event: dict):
    """Handle task events"""
    event_type = event.get("type")

    if event_type == "task.created":
        await handle_task_created(event["data"])
    elif event_type == "task.updated":
        await handle_task_updated(event["data"])
    # ... handle other event types

    return {"status": "SUCCESS"}
```

### Reminder Service

**Subscribes to**:
- `task.created` → Schedule reminders if due date set
- `task.updated` → Update reminder schedules
- `task.deleted` → Cancel all reminders
- `task.completed` → Cancel all reminders
- `task.recurring.scheduled` → Schedule recurring task generation

**Event Handler Pattern**:
```python
async def handle_task_created(event: TaskCreatedEvent):
    """Handle task created event"""
    if event.data.due_date:
        # Schedule default reminder (1 hour before)
        reminder_time = parse_iso(event.data.due_date) - timedelta(hours=1)

        await schedule_reminder(
            task_id=event.data.task_id,
            user_id=event.data.user_id,
            remind_at=reminder_time
        )
```

### AI Service

**Subscribes to**:
- `task.created` → Learn user patterns
- `task.completed` → Track completion patterns
- `task.priority.changed` → Learn priority preferences

**Purpose**: Passive learning for future AI features (suggestions, smart scheduling)

## Event Versioning Strategy

### Version Format

Semantic versioning: `MAJOR.MINOR.PATCH`

- **MAJOR**: Breaking changes (incompatible schema changes)
- **MINOR**: Backward-compatible additions (new optional fields)
- **PATCH**: Bug fixes, documentation updates

### Handling Multiple Versions

**Producer Side**:
```python
def publish_task_created_v1(task: Task):
    """Publish task.created v1.0.0"""
    event = TaskCreatedEvent(
        event_id=str(uuid4()),
        event_type="task.created",
        event_version="1.0.0",
        # ... rest of event
    )
    await publish_event(event)

def publish_task_created_v2(task: Task):
    """Publish task.created v2.0.0 (future)"""
    event = TaskCreatedEventV2(
        event_id=str(uuid4()),
        event_type="task.created",
        event_version="2.0.0",
        # ... new schema
    )
    await publish_event(event)
```

**Consumer Side**:
```python
async def handle_task_event(event: dict):
    """Handle task events with version support"""
    event_version = event.get("event_version", "1.0.0")

    if event_version.startswith("1."):
        await handle_task_created_v1(event)
    elif event_version.startswith("2."):
        await handle_task_created_v2(event)
    else:
        logger.warning(f"Unsupported event version: {event_version}")
```

### Migration Strategy

1. **Add new version**: Publish both v1 and v2 events during transition
2. **Update consumers**: Deploy consumers that handle both versions
3. **Monitor adoption**: Track which consumers are using which versions
4. **Deprecate old version**: Stop publishing v1 after all consumers upgraded
5. **Remove old handlers**: Clean up v1 handling code after deprecation period

## Event Ordering Guarantees

### Per-User Ordering

All events for a single user are ordered by using `user_id` as partition key:

```python
# Events for user-123 always go to the same partition
partition_key = "user-123"
```

**Guarantee**: Events for the same user are processed in order.

### Per-Task Ordering

Task-specific events maintain order within a task:

```python
# All events for task-456 go to the same partition
partition_key = f"task-{task_id}"
```

**Guarantee**: Events for the same task are processed in order.

### Cross-Entity Ordering

No ordering guarantee across different users or tasks. This is acceptable because:
- User A's tasks are independent of User B's tasks
- Task 1's events don't affect Task 2's events

## Idempotency

### Idempotency Keys

All event handlers must be idempotent. Use `event_id` as idempotency key:

```python
async def handle_task_created(event: TaskCreatedEvent):
    """Idempotent event handler"""
    # Check if already processed
    if await is_event_processed(event.event_id):
        logger.info(f"Event {event.event_id} already processed, skipping")
        return

    # Process event
    await create_task_in_read_model(event.data)

    # Mark as processed
    await mark_event_processed(event.event_id)
```

### Idempotency Store

Use Dapr State API to track processed events:

```python
async def is_event_processed(event_id: str) -> bool:
    """Check if event already processed"""
    state = await dapr_client.get_state(
        store_name="statestore",
        key=f"processed-event-{event_id}"
    )
    return state.data is not None

async def mark_event_processed(event_id: str):
    """Mark event as processed"""
    await dapr_client.save_state(
        store_name="statestore",
        key=f"processed-event-{event_id}",
        value="processed",
        state_options={"ttl": 86400}  # 24 hours TTL
    )
```

## Error Handling

### Retry Strategy

**Automatic Retries**: Dapr handles retries with exponential backoff

```yaml
# Dapr resiliency configuration
apiVersion: dapr.io/v1alpha1
kind: Resiliency
metadata:
  name: task-resiliency
spec:
  policies:
    retries:
      pubsubRetry:
        policy: exponential
        maxInterval: 60s
        maxRetries: 5
```

### Dead Letter Queue

Failed events after max retries go to DLQ:

```yaml
# Dapr subscription with DLQ
apiVersion: dapr.io/v1alpha1
kind: Subscription
metadata:
  name: task-events-subscription
spec:
  topic: task-events
  route: /events/task
  pubsubname: pubsub
  deadLetterTopic: dead-letter-queue
```

### Error Monitoring

```python
async def handle_event_with_monitoring(event: dict):
    """Handle event with error tracking"""
    try:
        await handle_event(event)

        # Increment success metric
        metrics.event_processed_total.labels(
            event_type=event["type"],
            status="success"
        ).inc()

    except Exception as e:
        # Log error
        logger.error(f"Event processing failed: {e}", extra={
            "event_id": event.get("event_id"),
            "event_type": event.get("type"),
            "error": str(e)
        })

        # Increment error metric
        metrics.event_processed_total.labels(
            event_type=event["type"],
            status="error"
        ).inc()

        # Re-raise for Dapr retry
        raise
```

## Performance Considerations

### Batch Processing

Process events in batches for better throughput:

```python
async def process_event_batch(events: List[dict]):
    """Process multiple events in a batch"""
    async with db.transaction():
        for event in events:
            await handle_event(event)
```

### Parallel Processing

Multiple consumer instances for horizontal scaling:

```yaml
# Kubernetes deployment with multiple replicas
apiVersion: apps/v1
kind: Deployment
metadata:
  name: query-service
spec:
  replicas: 5  # 5 parallel consumers
```

### Event Compression

Enable compression for large events:

```yaml
# Kafka topic configuration
compression.type: snappy
```

## Monitoring and Observability

### Key Metrics

```python
# Prometheus metrics
event_published_total = Counter(
    "event_published_total",
    "Total events published",
    ["event_type", "status"]
)

event_processed_total = Counter(
    "event_processed_total",
    "Total events processed",
    ["event_type", "status"]
)

event_processing_duration = Histogram(
    "event_processing_duration_seconds",
    "Event processing duration",
    ["event_type"]
)

event_lag = Gauge(
    "event_consumer_lag",
    "Consumer lag in events",
    ["consumer_group", "topic"]
)
```

### Distributed Tracing

All events include `correlation_id` for tracing:

```python
# Propagate correlation ID
event = TaskCreatedEvent(
    event_id=str(uuid4()),
    correlation_id=request.headers.get("X-Correlation-ID"),
    # ... rest of event
)
```

## Testing Strategy

### Unit Tests

Test event serialization/deserialization:

```python
def test_task_created_event_serialization():
    """Test event can be serialized and deserialized"""
    event = TaskCreatedEvent(
        event_id="test-123",
        event_type="task.created",
        event_version="1.0.0",
        # ... rest of event
    )

    # Serialize
    json_data = event.json()

    # Deserialize
    deserialized = TaskCreatedEvent.parse_raw(json_data)

    assert deserialized.event_id == event.event_id
```

### Integration Tests

Test event publishing and consumption:

```python
@pytest.mark.asyncio
async def test_task_created_event_flow():
    """Test complete event flow"""
    # Publish event
    await command_service.create_task(task_data)

    # Wait for event processing
    await asyncio.sleep(1)

    # Verify read model updated
    task = await query_service.get_task(task_id)
    assert task is not None
```

### Contract Tests

Verify event schemas don't break consumers:

```python
def test_task_created_event_contract():
    """Verify event schema matches contract"""
    schema = TaskCreatedEvent.schema()

    # Verify required fields
    assert "event_id" in schema["required"]
    assert "event_type" in schema["required"]
    assert "data" in schema["required"]
```

## References

- [Architecture Specification](../architecture.md)
- [Advanced Features Specification](./advanced.md)
- [API Events Specification](../api/events.md)
- [Dapr Pub/Sub Documentation](https://docs.dapr.io/developing-applications/building-blocks/pubsub/)
- [Kafka Documentation](https://kafka.apache.org/documentation/)
