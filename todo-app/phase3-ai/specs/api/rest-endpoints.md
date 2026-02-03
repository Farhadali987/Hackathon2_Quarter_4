# REST API Endpoints Specification

## Overview

This specification defines the REST API endpoints for the chatbot functionality, including request/response schemas and conversation handling.

## Endpoint: POST /api/{user_id}/chat

### Description
Processes natural language input from the user and returns an appropriate response with task operations.

### Request Schema

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| message | string | Yes | The natural language message from the user |
| conversation_id | string | No | ID of the existing conversation (optional, creates new if not provided) |
| timestamp | string | No | Timestamp of the message (defaults to current time if not provided) |

**Example Request:**
```json
{
  "message": "Add a task to buy groceries",
  "conversation_id": "conv_12345",
  "timestamp": "2026-01-01T10:00:00Z"
}
```

### Response Schema

| Field | Type | Description |
|-------|------|-------------|
| conversation_id | string | ID of the conversation |
| response | string | Natural language response from the chatbot |
| action_performed | string | The action that was performed (e.g., "add_task", "list_tasks") |
| task_details | object | Details of the task affected by the action (if applicable) |
| timestamp | string | Timestamp of the response |

**Example Response:**
```json
{
  "conversation_id": "conv_12345",
  "response": "I've added 'buy groceries' to your tasks.",
  "action_performed": "add_task",
  "task_details": {
    "task_id": "task_67890",
    "title": "buy groceries",
    "status": "pending",
    "created_at": "2026-01-01T10:00:00Z"
  },
  "timestamp": "2026-01-01T10:00:05Z"
}
```

### Error Responses

| Status Code | Error Code | Description |
|-------------|------------|-------------|
| 400 | INVALID_REQUEST | Request body is malformed or missing required fields |
| 401 | UNAUTHORIZED | Invalid or missing authentication token |
| 403 | FORBIDDEN | User trying to access another user's data |
| 429 | RATE_LIMITED | Too many requests from the same user |
| 500 | INTERNAL_ERROR | Internal server error occurred |

## Endpoint: GET /api/{user_id}/conversations

### Description
Retrieves a list of conversation IDs for the specified user.

### Request Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| limit | integer | No | Maximum number of conversations to return (default: 10, max: 50) |
| offset | integer | No | Number of conversations to skip (for pagination) |

### Response Schema

| Field | Type | Description |
|-------|------|-------------|
| conversations | array | List of conversation objects |
| total_count | integer | Total number of conversations for the user |

**Example Response:**
```json
{
  "conversations": [
    {
      "conversation_id": "conv_12345",
      "title": "Task management session",
      "created_at": "2026-01-01T09:00:00Z",
      "updated_at": "2026-01-01T10:00:00Z"
    },
    {
      "conversation_id": "conv_67890",
      "title": "Weekly planning",
      "created_at": "2025-12-28T14:30:00Z",
      "updated_at": "2025-12-28T15:45:00Z"
    }
  ],
  "total_count": 2
}
```

## Endpoint: GET /api/{user_id}/conversation/{conversation_id}

### Description
Retrieves the full conversation history for a specific conversation ID.

### Response Schema

| Field | Type | Description |
|-------|------|-------------|
| conversation_id | string | ID of the conversation |
| title | string | Title of the conversation |
| messages | array | List of messages in the conversation |
| created_at | string | Timestamp when the conversation was created |
| updated_at | string | Timestamp when the conversation was last updated |

**Example Response:**
```json
{
  "conversation_id": "conv_12345",
  "title": "Task management session",
  "messages": [
    {
      "message_id": "msg_001",
      "sender": "user",
      "content": "Add a task to buy groceries",
      "timestamp": "2026-01-01T10:00:00Z"
    },
    {
      "message_id": "msg_002",
      "sender": "bot",
      "content": "I've added 'buy groceries' to your tasks.",
      "timestamp": "2026-01-01T10:00:05Z",
      "action_performed": "add_task",
      "task_details": {
        "task_id": "task_67890",
        "title": "buy groceries",
        "status": "pending"
      }
    }
  ],
  "created_at": "2026-01-01T09:00:00Z",
  "updated_at": "2026-01-01T10:00:00Z"
}
```

## Conversation ID Handling

- If no conversation_id is provided in the POST request, a new conversation is created
- Conversation IDs are unique per user
- Conversations are tied to user accounts and cannot be accessed by other users
- Each conversation maintains its own context for natural language processing