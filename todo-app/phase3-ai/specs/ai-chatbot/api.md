# REST API Endpoints: AI Chatbot

## POST /api/{user_id}/chat

### Description
Handles natural language chat requests from the frontend and processes them through the AI agent.

### Request Schema

```json
{
  "message": "string (required) - The user's natural language message",
  "conversation_id": "string (optional) - The conversation identifier to continue an existing conversation",
  "metadata": {
    "timestamp": "string (optional) - ISO 8601 timestamp of the message",
    "message_type": "string (optional) - Type of message (text, command, etc.)"
  }
}
```

### Response Schema

```json
{
  "response": "string - The AI agent's natural language response",
  "conversation_id": "string - The conversation identifier (new or existing)",
  "tool_calls": [
    {
      "tool_name": "string - Name of the MCP tool called",
      "parameters": "object - Parameters passed to the tool",
      "result": "object - Result from the tool execution"
    }
  ],
  "error": {
    "code": "string - Error code if applicable",
    "message": "string - Error message if applicable"
  }
}
```

### Authentication
- JWT token must be provided in the Authorization header: `Authorization: Bearer <jwt_token>`
- System returns 401 Unauthorized if JWT is invalid or expired
- System returns 403 Forbidden if user doesn't have access to the specified user_id

### Conversation ID Handling
- If conversation_id is provided, the system continues the existing conversation
- If conversation_id is not provided, the system creates a new conversation
- Conversation context is retrieved from the database for each request

### Example Request

```
POST /api/123/chat
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "message": "Add buy milk to my tasks",
  "conversation_id": "conv_abc123"
}
```

### Example Response

```
{
  "response": "I've added 'buy milk' to your tasks.",
  "conversation_id": "conv_abc123",
  "tool_calls": [
    {
      "tool_name": "add_task",
      "parameters": {
        "title": "buy milk",
        "user_id": 123
      },
      "result": {
        "task_id": 456,
        "title": "buy milk",
        "status": "pending"
      }
    }
  ]
}
```

### Error Responses

- **401 Unauthorized**: Invalid or expired JWT token
- **403 Forbidden**: User doesn't have access to the specified user_id
- **400 Bad Request**: Invalid request format or missing required fields
- **500 Internal Server Error**: Unexpected server error during processing