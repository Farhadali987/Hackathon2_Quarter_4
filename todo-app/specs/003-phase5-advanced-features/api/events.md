# Phase V: API Event Schemas

**Feature Branch**: `003-phase5-advanced-features`
**Created**: 2026-01-11
**Status**: API Event Schema Specification

## Overview

This specification defines the REST API event schemas and endpoints for Phase V. While the system uses event-driven architecture internally, the REST API provides synchronous interfaces for client applications. This document focuses on the API contracts for event-related operations.

## API Versioning

All APIs are versioned with the prefix `/api/v1/`. Future versions will use `/api/v2/`, etc.

**Base URL**: `https://api.todo-app.com/api/v1`

## Authentication

All endpoints require JWT authentication via the `Authorization` header:

```
Authorization: Bearer <jwt_token>
```

## Event History API

### 1. Get Task Event History

Retrieve the complete event history for a specific task (event sourcing).

**Endpoint**: `GET /api/v1/tasks/{task_id}/events`

**Request**:
```http
GET /api/v1/tasks/550e8400-e29b-41d4-a716-446655440000/events HTTP/1.1
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Query Parameters**:
- `limit` (optional): Number of events to return (default: 50, max: 100)
- `offset` (optional): Pagination offset (default: 0)
- `event_type` (optional): Filter by event type (e.g., "task.updated")
- `from_date` (optional): Filter events after this date (ISO 8601)
- `to_date` (optional): Filter events before this date (ISO 8601)

**Response** (200 OK):
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "total_events": 15,
  "events": [
    {
      "event_id": "123e4567-e89b-12d3-a456-426614174000",
      "event_type": "task.created",
      "event_version": "1.0.0",
      "timestamp": "2026-01-11T10:00:00Z",
      "user_id": "user-123",
      "data": {
        "task_id": "550e8400-e29b-41d4-a716-446655440000",
        "title": "Complete project proposal",
        "status": "pending",
        "priority": "high",
        "due_date": "2026-01-15T17:00:00Z",
        "tags": ["work", "urgent"]
      }
    },
    {
      "event_id": "223e4567-e89b-12d3-a456-426614174001",
      "event_type": "task.priority.changed",
      "event_version": "1.0.0",
      "timestamp": "2026-01-11T11:30:00Z",
      "user_id": "user-123",
      "data": {
        "task_id": "550e8400-e29b-41d4-a716-446655440000",
        "old_priority": "medium",
        "new_priority": "high"
      }
    }
  ],
  "pagination": {
    "limit": 50,
    "offset": 0,
    "has_more": false
  }
}
```

**Error Responses**:
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: User doesn't own this task
- `404 Not Found`: Task doesn't exist

### 2. Get User Activity Stream

Retrieve all events for a user across all tasks.

**Endpoint**: `GET /api/v1/users/me/events`

**Request**:
```http
GET /api/v1/users/me/events?limit=20&event_type=task.completed HTTP/1.1
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Query Parameters**:
- `limit` (optional): Number of events (default: 50, max: 100)
- `offset` (optional): Pagination offset
- `event_type` (optional): Filter by event type
- `from_date` (optional): Filter events after this date
- `to_date` (optional): Filter events before this date

**Response** (200 OK):
```json
{
  "user_id": "user-123",
  "total_events": 250,
  "events": [
    {
      "event_id": "323e4567-e89b-12d3-a456-426614174002",
      "event_type": "task.completed",
      "event_version": "1.0.0",
      "timestamp": "2026-01-11T14:00:00Z",
      "data": {
        "task_id": "550e8400-e29b-41d4-a716-446655440000",
        "title": "Complete project proposal",
        "completed_at": "2026-01-11T14:00:00Z",
        "completion_time_seconds": 14400
      }
    }
  ],
  "pagination": {
    "limit": 20,
    "offset": 0,
    "has_more": true
  }
}
```

## Webhook API (Future Phase)

### 3. Register Webhook

Register a webhook to receive real-time event notifications.

**Endpoint**: `POST /api/v1/webhooks`

**Request**:
```json
{
  "url": "https://myapp.com/webhooks/todo-events",
  "events": ["task.created", "task.completed", "reminder.due"],
  "secret": "webhook-secret-key",
  "active": true
}
```

**Response** (201 Created):
```json
{
  "webhook_id": "webhook-123",
  "url": "https://myapp.com/webhooks/todo-events",
  "events": ["task.created", "task.completed", "reminder.due"],
  "active": true,
  "created_at": "2026-01-11T10:00:00Z"
}
```

### 4. Webhook Payload Format

When events occur, the system sends POST requests to registered webhooks:

**Webhook POST Request**:
```http
POST /webhooks/todo-events HTTP/1.1
Host: myapp.com
Content-Type: application/json
X-Todo-Signature: sha256=abc123...
X-Todo-Event-Type: task.completed
X-Todo-Event-Id: 323e4567-e89b-12d3-a456-426614174002

{
  "event_id": "323e4567-e89b-12d3-a456-426614174002",
  "event_type": "task.completed",
  "event_version": "1.0.0",
  "timestamp": "2026-01-11T14:00:00Z",
  "user_id": "user-123",
  "data": {
    "task_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Complete project proposal",
    "completed_at": "2026-01-11T14:00:00Z"
  }
}
```

**Signature Verification**:
```python
import hmac
import hashlib

def verify_webhook_signature(payload: bytes, signature: str, secret: str) -> bool:
    """Verify webhook signature"""
    expected_signature = hmac.new(
        secret.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(f"sha256={expected_signature}", signature)
```

## Real-Time Event Streaming (WebSocket)

### 5. WebSocket Connection

Connect to real-time event stream for instant updates.

**Endpoint**: `wss://api.todo-app.com/api/v1/stream`

**Connection**:
```javascript
const ws = new WebSocket('wss://api.todo-app.com/api/v1/stream');

// Authenticate
ws.onopen = () => {
  ws.send(JSON.stringify({
    type: 'auth',
    token: 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...'
  }));
};

// Subscribe to events
ws.send(JSON.stringify({
  type: 'subscribe',
  events: ['task.created', 'task.updated', 'reminder.due']
}));

// Receive events
ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log('Event received:', data);
};
```

**Event Message Format**:
```json
{
  "type": "event",
  "event_id": "423e4567-e89b-12d3-a456-426614174003",
  "event_type": "task.created",
  "event_version": "1.0.0",
  "timestamp": "2026-01-11T15:00:00Z",
  "data": {
    "task_id": "650e8400-e29b-41d4-a716-446655440001",
    "title": "New task",
    "status": "pending"
  }
}
```

## Event Replay API

### 6. Replay Events

Replay events from a specific point in time (for debugging or recovery).

**Endpoint**: `POST /api/v1/events/replay`

**Request**:
```json
{
  "from_timestamp": "2026-01-11T00:00:00Z",
  "to_timestamp": "2026-01-11T23:59:59Z",
  "event_types": ["task.created", "task.updated"],
  "user_id": "user-123"
}
```

**Response** (202 Accepted):
```json
{
  "replay_id": "replay-123",
  "status": "processing",
  "estimated_events": 150,
  "created_at": "2026-01-11T16:00:00Z"
}
```

**Check Replay Status**:
```http
GET /api/v1/events/replay/replay-123 HTTP/1.1
```

**Response** (200 OK):
```json
{
  "replay_id": "replay-123",
  "status": "completed",
  "events_replayed": 150,
  "started_at": "2026-01-11T16:00:00Z",
  "completed_at": "2026-01-11T16:02:30Z"
}
```

## Event Statistics API

### 7. Get Event Statistics

Retrieve statistics about events for analytics.

**Endpoint**: `GET /api/v1/events/stats`

**Request**:
```http
GET /api/v1/events/stats?from_date=2026-01-01&to_date=2026-01-11 HTTP/1.1
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Response** (200 OK):
```json
{
  "user_id": "user-123",
  "period": {
    "from": "2026-01-01T00:00:00Z",
    "to": "2026-01-11T23:59:59Z"
  },
  "statistics": {
    "total_events": 1250,
    "events_by_type": {
      "task.created": 150,
      "task.updated": 450,
      "task.completed": 120,
      "task.deleted": 30,
      "reminder.due": 500
    },
    "tasks_created": 150,
    "tasks_completed": 120,
    "completion_rate": 0.80,
    "average_completion_time_hours": 48.5,
    "most_active_day": "2026-01-08",
    "most_active_hour": 14
  }
}
```

## Event Schema Validation

### 8. Validate Event Schema

Validate an event payload against the schema (for testing).

**Endpoint**: `POST /api/v1/events/validate`

**Request**:
```json
{
  "event_type": "task.created",
  "event_version": "1.0.0",
  "payload": {
    "event_id": "523e4567-e89b-12d3-a456-426614174004",
    "event_type": "task.created",
    "event_version": "1.0.0",
    "timestamp": "2026-01-11T17:00:00Z",
    "user_id": "user-123",
    "data": {
      "task_id": "750e8400-e29b-41d4-a716-446655440002",
      "title": "Test task"
    }
  }
}
```

**Response** (200 OK):
```json
{
  "valid": true,
  "schema_version": "1.0.0",
  "validation_errors": []
}
```

**Response** (400 Bad Request - Invalid):
```json
{
  "valid": false,
  "schema_version": "1.0.0",
  "validation_errors": [
    {
      "field": "data.status",
      "error": "Required field missing"
    }
  ]
}
```

## Event Type Definitions

### Available Event Types

| Event Type | Description | Version |
|------------|-------------|---------|
| `task.created` | New task created | 1.0.0 |
| `task.updated` | Task modified | 1.0.0 |
| `task.deleted` | Task deleted | 1.0.0 |
| `task.completed` | Task marked complete | 1.0.0 |
| `task.status.changed` | Task status changed | 1.0.0 |
| `task.priority.changed` | Task priority changed | 1.0.0 |
| `task.recurring.scheduled` | Recurring pattern set | 1.0.0 |
| `task.recurring.generated` | Recurring instance created | 1.0.0 |
| `task.recurring.stopped` | Recurring pattern removed | 1.0.0 |
| `reminder.scheduled` | Reminder scheduled | 1.0.0 |
| `reminder.due` | Reminder triggered | 1.0.0 |
| `reminder.cancelled` | Reminder cancelled | 1.0.0 |
| `reminder.snoozed` | Reminder snoozed | 1.0.0 |
| `tag.created` | Tag created | 1.0.0 |
| `tag.deleted` | Tag deleted | 1.0.0 |
| `task.tags.updated` | Task tags modified | 1.0.0 |

## Rate Limiting

All event-related endpoints are rate-limited:

- **Event History**: 100 requests per minute per user
- **Activity Stream**: 50 requests per minute per user
- **WebSocket**: 1 connection per user
- **Event Replay**: 5 requests per hour per user
- **Statistics**: 20 requests per minute per user

**Rate Limit Headers**:
```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1641902400
```

## Error Responses

### Standard Error Format

```json
{
  "error": {
    "code": "INVALID_EVENT_TYPE",
    "message": "The specified event type is not supported",
    "details": {
      "event_type": "task.invalid",
      "supported_types": ["task.created", "task.updated", ...]
    },
    "request_id": "req-123",
    "timestamp": "2026-01-11T18:00:00Z"
  }
}
```

### Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `INVALID_EVENT_TYPE` | 400 | Unsupported event type |
| `INVALID_EVENT_VERSION` | 400 | Unsupported event version |
| `INVALID_EVENT_PAYLOAD` | 400 | Event payload validation failed |
| `UNAUTHORIZED` | 401 | Missing or invalid authentication |
| `FORBIDDEN` | 403 | User doesn't have access |
| `NOT_FOUND` | 404 | Resource not found |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `INTERNAL_ERROR` | 500 | Server error |

## Client SDKs

### JavaScript/TypeScript SDK

```typescript
import { TodoEventClient } from '@todo-app/event-client';

const client = new TodoEventClient({
  apiKey: 'your-api-key',
  baseUrl: 'https://api.todo-app.com'
});

// Get task event history
const events = await client.getTaskEvents('task-id', {
  limit: 50,
  eventType: 'task.updated'
});

// Subscribe to real-time events
const stream = client.streamEvents(['task.created', 'reminder.due']);
stream.on('event', (event) => {
  console.log('Event received:', event);
});

// Get event statistics
const stats = await client.getEventStats({
  fromDate: '2026-01-01',
  toDate: '2026-01-11'
});
```

### Python SDK

```python
from todo_event_client import TodoEventClient

client = TodoEventClient(
    api_key='your-api-key',
    base_url='https://api.todo-app.com'
)

# Get task event history
events = client.get_task_events(
    task_id='task-id',
    limit=50,
    event_type='task.updated'
)

# Subscribe to real-time events
@client.on_event(['task.created', 'reminder.due'])
def handle_event(event):
    print(f'Event received: {event}')

client.start_stream()

# Get event statistics
stats = client.get_event_stats(
    from_date='2026-01-01',
    to_date='2026-01-11'
)
```

## Testing

### Event API Test Suite

```python
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_get_task_events():
    """Test retrieving task event history"""
    async with AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/api/v1/tasks/{task_id}/events",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "events" in data
        assert len(data["events"]) > 0
        assert data["events"][0]["event_type"] == "task.created"

@pytest.mark.asyncio
async def test_event_stream_websocket():
    """Test WebSocket event streaming"""
    async with websockets.connect(
        f"wss://api.todo-app.com/api/v1/stream"
    ) as ws:
        # Authenticate
        await ws.send(json.dumps({
            "type": "auth",
            "token": token
        }))

        # Subscribe
        await ws.send(json.dumps({
            "type": "subscribe",
            "events": ["task.created"]
        }))

        # Wait for event
        message = await ws.recv()
        event = json.loads(message)

        assert event["type"] == "event"
        assert event["event_type"] == "task.created"
```

## Performance Considerations

### Caching Strategy

- Event history cached for 5 minutes
- Statistics cached for 1 hour
- WebSocket connections pooled and reused

### Pagination

- Default page size: 50 events
- Maximum page size: 100 events
- Use cursor-based pagination for large datasets

### Query Optimization

- Indexed by: `user_id`, `task_id`, `event_type`, `timestamp`
- Materialized views for statistics
- Read replicas for event history queries

## Security

### Authentication

- JWT tokens with 1-hour expiration
- Refresh tokens for long-lived sessions
- API keys for server-to-server communication

### Authorization

- Users can only access their own events
- Admin users can access all events (with audit logging)
- Webhook signatures prevent tampering

### Data Privacy

- Event payloads sanitized (no sensitive data)
- PII redacted in logs
- GDPR-compliant data retention (90 days)

## References

- [Event-Driven Specification](../features/event-driven.md)
- [Architecture Specification](../architecture.md)
- [Advanced Features Specification](../features/advanced.md)
- [REST API Best Practices](https://restfulapi.net/)
- [WebSocket Protocol](https://datatracker.ietf.org/doc/html/rfc6455)
