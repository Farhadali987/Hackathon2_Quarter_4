# MCP Tools Contract: Todo Task Management

**Feature**: AI-Powered Todo Chatbot
**Date**: 2026-01-27
**Version**: 1.0.0

## Overview

This document defines the contract for MCP (Model Context Protocol) tools used by the OpenAI Agents SDK to perform task management operations. All tools are stateless, accept user_id for user isolation, and return structured JSON responses.

## Tool Specifications

### 1. add_task

**Purpose**: Create a new task for the authenticated user

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "format": "uuid",
      "description": "User identifier (from JWT token)"
    },
    "title": {
      "type": "string",
      "minLength": 1,
      "maxLength": 200,
      "description": "Task title (required)"
    },
    "description": {
      "type": "string",
      "description": "Optional detailed description"
    },
    "priority": {
      "type": "string",
      "enum": ["low", "medium", "high"],
      "description": "Task priority level (optional)"
    },
    "due_date": {
      "type": "string",
      "format": "date-time",
      "description": "Optional due date (ISO 8601 format)"
    },
    "tags": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Optional array of tag strings"
    }
  },
  "required": ["user_id", "title"]
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "string",
      "format": "uuid",
      "description": "Unique identifier for the created task"
    },
    "title": {
      "type": "string",
      "description": "Task title (echoed back)"
    },
    "status": {
      "type": "string",
      "enum": ["created"],
      "description": "Operation status"
    },
    "message": {
      "type": "string",
      "description": "User-friendly confirmation message"
    }
  },
  "required": ["task_id", "title", "status", "message"]
}
```

**Example Input**:
```json
{
  "user_id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Buy milk",
  "description": "Get 2% milk from the grocery store",
  "priority": "medium",
  "due_date": "2026-01-28T18:00:00Z",
  "tags": ["shopping", "groceries"]
}
```

**Example Output**:
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy milk",
  "status": "created",
  "message": "Task 'Buy milk' created successfully with medium priority"
}
```

**Error Cases**:
- Empty title: `{"error": "title_required", "message": "Task title cannot be empty"}`
- Invalid priority: `{"error": "invalid_priority", "message": "Priority must be 'low', 'medium', or 'high'"}`
- Invalid due_date format: `{"error": "invalid_date", "message": "Due date must be in ISO 8601 format"}`
- Database error: `{"error": "database_error", "message": "Failed to create task"}`

---

### 2. list_tasks

**Purpose**: Retrieve tasks for the authenticated user with optional filters

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "format": "uuid",
      "description": "User identifier (from JWT token)"
    },
    "status": {
      "type": "string",
      "enum": ["pending", "completed", "all"],
      "default": "all",
      "description": "Filter by completion status"
    },
    "priority": {
      "type": "string",
      "enum": ["low", "medium", "high"],
      "description": "Filter by priority level (optional)"
    },
    "due_date_from": {
      "type": "string",
      "format": "date-time",
      "description": "Filter tasks due after this date (optional)"
    },
    "due_date_to": {
      "type": "string",
      "format": "date-time",
      "description": "Filter tasks due before this date (optional)"
    },
    "limit": {
      "type": "integer",
      "minimum": 1,
      "maximum": 100,
      "default": 50,
      "description": "Maximum number of tasks to return"
    },
    "offset": {
      "type": "integer",
      "minimum": 0,
      "default": 0,
      "description": "Number of tasks to skip (for pagination)"
    }
  },
  "required": ["user_id"]
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "tasks": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "task_id": {"type": "string", "format": "uuid"},
          "title": {"type": "string"},
          "description": {"type": "string"},
          "completed": {"type": "boolean"},
          "priority": {"type": "string", "enum": ["low", "medium", "high"]},
          "due_date": {"type": "string", "format": "date-time"},
          "tags": {"type": "array", "items": {"type": "string"}},
          "created_at": {"type": "string", "format": "date-time"},
          "updated_at": {"type": "string", "format": "date-time"}
        }
      }
    },
    "total_count": {
      "type": "integer",
      "description": "Total number of tasks matching filters"
    },
    "message": {
      "type": "string",
      "description": "Summary message for the user"
    }
  },
  "required": ["tasks", "total_count", "message"]
}
```

**Example Input**:
```json
{
  "user_id": "123e4567-e89b-12d3-a456-426614174000",
  "status": "pending",
  "priority": "high",
  "limit": 10,
  "offset": 0
}
```

**Example Output**:
```json
{
  "tasks": [
    {
      "task_id": "550e8400-e29b-41d4-a716-446655440000",
      "title": "Fix production bug",
      "description": "Critical bug in payment processing",
      "completed": false,
      "priority": "high",
      "due_date": "2026-01-27T23:59:59Z",
      "tags": ["urgent", "bug"],
      "created_at": "2026-01-27T10:00:00Z",
      "updated_at": "2026-01-27T10:00:00Z"
    }
  ],
  "total_count": 1,
  "message": "Found 1 pending high-priority task"
}
```

**Error Cases**:
- Invalid status: `{"error": "invalid_status", "message": "Status must be 'pending', 'completed', or 'all'"}`
- Invalid date range: `{"error": "invalid_date_range", "message": "due_date_from must be before due_date_to"}`
- Database error: `{"error": "database_error", "message": "Failed to retrieve tasks"}`

---

### 3. complete_task

**Purpose**: Mark a task as complete or incomplete

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "format": "uuid",
      "description": "User identifier (from JWT token)"
    },
    "task_id": {
      "type": "string",
      "format": "uuid",
      "description": "Task identifier to update"
    },
    "completed": {
      "type": "boolean",
      "default": true,
      "description": "Completion status (true=complete, false=incomplete)"
    }
  },
  "required": ["user_id", "task_id"]
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "string",
      "format": "uuid",
      "description": "Task identifier"
    },
    "completed": {
      "type": "boolean",
      "description": "New completion status"
    },
    "status": {
      "type": "string",
      "enum": ["updated"],
      "description": "Operation status"
    },
    "message": {
      "type": "string",
      "description": "User-friendly confirmation message"
    }
  },
  "required": ["task_id", "completed", "status", "message"]
}
```

**Example Input**:
```json
{
  "user_id": "123e4567-e89b-12d3-a456-426614174000",
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "completed": true
}
```

**Example Output**:
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "completed": true,
  "status": "updated",
  "message": "Task marked as complete"
}
```

**Error Cases**:
- Task not found: `{"error": "task_not_found", "message": "Task not found or does not belong to user"}`
- Already completed: `{"error": "already_completed", "message": "Task is already marked as complete"}`
- Database error: `{"error": "database_error", "message": "Failed to update task"}`

---

### 4. delete_task

**Purpose**: Delete a task permanently

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "format": "uuid",
      "description": "User identifier (from JWT token)"
    },
    "task_id": {
      "type": "string",
      "format": "uuid",
      "description": "Task identifier to delete"
    }
  },
  "required": ["user_id", "task_id"]
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "string",
      "format": "uuid",
      "description": "Deleted task identifier"
    },
    "status": {
      "type": "string",
      "enum": ["deleted"],
      "description": "Operation status"
    },
    "message": {
      "type": "string",
      "description": "User-friendly confirmation message"
    }
  },
  "required": ["task_id", "status", "message"]
}
```

**Example Input**:
```json
{
  "user_id": "123e4567-e89b-12d3-a456-426614174000",
  "task_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

**Example Output**:
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "deleted",
  "message": "Task deleted successfully"
}
```

**Error Cases**:
- Task not found: `{"error": "task_not_found", "message": "Task not found or does not belong to user"}`
- Database error: `{"error": "database_error", "message": "Failed to delete task"}`

---

### 5. update_task

**Purpose**: Update one or more fields of an existing task

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "user_id": {
      "type": "string",
      "format": "uuid",
      "description": "User identifier (from JWT token)"
    },
    "task_id": {
      "type": "string",
      "format": "uuid",
      "description": "Task identifier to update"
    },
    "title": {
      "type": "string",
      "minLength": 1,
      "maxLength": 200,
      "description": "New task title (optional)"
    },
    "description": {
      "type": "string",
      "description": "New description (optional)"
    },
    "priority": {
      "type": "string",
      "enum": ["low", "medium", "high"],
      "description": "New priority level (optional)"
    },
    "due_date": {
      "type": "string",
      "format": "date-time",
      "description": "New due date (optional)"
    },
    "tags": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "New tags array (optional)"
    },
    "completed": {
      "type": "boolean",
      "description": "New completion status (optional)"
    }
  },
  "required": ["user_id", "task_id"]
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "string",
      "format": "uuid",
      "description": "Task identifier"
    },
    "updated_fields": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "List of fields that were updated"
    },
    "status": {
      "type": "string",
      "enum": ["updated"],
      "description": "Operation status"
    },
    "message": {
      "type": "string",
      "description": "User-friendly confirmation with changes summary"
    }
  },
  "required": ["task_id", "updated_fields", "status", "message"]
}
```

**Example Input**:
```json
{
  "user_id": "123e4567-e89b-12d3-a456-426614174000",
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Buy groceries",
  "priority": "high",
  "due_date": "2026-01-28T18:00:00Z"
}
```

**Example Output**:
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "updated_fields": ["title", "priority", "due_date"],
  "status": "updated",
  "message": "Task updated: title changed to 'Buy groceries', priority set to high, due date set to Jan 28, 2026"
}
```

**Error Cases**:
- Task not found: `{"error": "task_not_found", "message": "Task not found or does not belong to user"}`
- No fields to update: `{"error": "no_updates", "message": "No fields provided for update"}`
- Invalid field value: `{"error": "invalid_value", "message": "Invalid value for field 'priority'"}`
- Database error: `{"error": "database_error", "message": "Failed to update task"}`

---

## Common Patterns

### User Isolation
All tools require `user_id` as the first parameter. Database queries MUST filter by `user_id` to ensure users can only access their own data.

### Stateless Design
Tools maintain no internal state between calls. All necessary context is passed in the input parameters.

### Error Handling
All tools return structured error responses with:
- `error`: Machine-readable error code
- `message`: Human-readable error message
- Optional `details`: Additional context for debugging

### Idempotency
Where applicable, tools are idempotent:
- Completing an already-completed task returns success
- Deleting a non-existent task returns task_not_found error
- Creating duplicate tasks is allowed (no uniqueness constraint on title)

### Response Format
All successful responses include:
- Operation-specific data (task_id, tasks array, etc.)
- `status`: Operation result ("created", "updated", "deleted")
- `message`: User-friendly confirmation message

## Testing

### Unit Tests
- Input validation for all parameters
- User isolation enforcement
- Error handling for all error cases
- Output schema validation

### Integration Tests
- End-to-end tool execution through MCP server
- Database transaction handling
- Concurrent tool execution
- Tool composition (multiple tools in sequence)

### Contract Tests
- Input schema validation
- Output schema validation
- Error response format validation

## Implementation Notes

### Database Transactions
All tools use database transactions to ensure data consistency. Failed operations are rolled back automatically.

### Logging
All tool executions are logged with:
- Tool name
- Input parameters (excluding sensitive data)
- Execution duration
- Result status (success/error)
- User ID for audit trail

### Performance
- Tools use prepared statements for database queries
- Indexes ensure fast lookups by user_id and task_id
- Connection pooling minimizes database overhead
- Query timeouts prevent long-running operations

## Next Steps

1. Implement MCP tools in `mcp/tools/` directory
2. Create unit tests for each tool
3. Integrate tools with OpenAI Agents SDK
4. Test end-to-end conversation flow with tool execution
