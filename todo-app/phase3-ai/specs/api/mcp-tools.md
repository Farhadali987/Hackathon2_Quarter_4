# MCP Tools Specification

## Overview

This specification defines the MCP (Model Context Protocol) tools that the OpenAI agents will use to interact with the todo application's functionality. These tools enable the AI to perform specific actions like adding, listing, updating, completing, and deleting tasks.

## Tool: add_task

### Description
Creates a new task in the user's todo list.

### Parameters Schema
```json
{
  "type": "object",
  "properties": {
    "title": {
      "type": "string",
      "description": "The title of the task"
    },
    "description": {
      "type": "string",
      "description": "Optional detailed description of the task"
    },
    "due_date": {
      "type": "string",
      "description": "Optional due date in ISO 8601 format (YYYY-MM-DDTHH:MM:SSZ)"
    },
    "priority": {
      "type": "string",
      "enum": ["low", "medium", "high"],
      "description": "Optional priority level of the task"
    }
  },
  "required": ["title"]
}
```

### Example Usage
```json
{
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, and fruits",
  "due_date": "2026-01-05T18:00:00Z",
  "priority": "medium"
}
```

### Response Schema
```json
{
  "task_id": "string",
  "title": "string",
  "description": "string",
  "due_date": "string",
  "priority": "string",
  "status": "string",
  "created_at": "string"
}
```

## Tool: list_tasks

### Description
Retrieves the list of tasks for the current user.

### Parameters Schema
```json
{
  "type": "object",
  "properties": {
    "status": {
      "type": "string",
      "enum": ["all", "pending", "completed"],
      "description": "Filter tasks by status (default: all)"
    },
    "limit": {
      "type": "integer",
      "description": "Maximum number of tasks to return (default: 10, max: 50)"
    },
    "offset": {
      "type": "integer",
      "description": "Number of tasks to skip (for pagination)"
    }
  }
}
```

### Example Usage
```json
{
  "status": "pending",
  "limit": 10
}
```

### Response Schema
```json
{
  "tasks": [
    {
      "task_id": "string",
      "title": "string",
      "description": "string",
      "due_date": "string",
      "priority": "string",
      "status": "string",
      "created_at": "string",
      "updated_at": "string"
    }
  ],
  "total_count": "integer"
}
```

## Tool: complete_task

### Description
Marks a specific task as completed.

### Parameters Schema
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "string",
      "description": "The ID of the task to mark as completed"
    }
  },
  "required": ["task_id"]
}
```

### Example Usage
```json
{
  "task_id": "task_67890"
}
```

### Response Schema
```json
{
  "task_id": "string",
  "title": "string",
  "status": "string",
  "completed_at": "string"
}
```

## Tool: delete_task

### Description
Removes a specific task from the user's todo list.

### Parameters Schema
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "string",
      "description": "The ID of the task to delete"
    }
  },
  "required": ["task_id"]
}
```

### Example Usage
```json
{
  "task_id": "task_67890"
}
```

### Response Schema
```json
{
  "task_id": "string",
  "title": "string",
  "status": "string",
  "deleted_at": "string"
}
```

## Tool: update_task

### Description
Updates the details of an existing task.

### Parameters Schema
```json
{
  "type": "object",
  "properties": {
    "task_id": {
      "type": "string",
      "description": "The ID of the task to update"
    },
    "title": {
      "type": "string",
      "description": "New title for the task (optional)"
    },
    "description": {
      "type": "string",
      "description": "New description for the task (optional)"
    },
    "due_date": {
      "type": "string",
      "description": "New due date in ISO 8601 format (optional)"
    },
    "priority": {
      "type": "string",
      "enum": ["low", "medium", "high"],
      "description": "New priority level (optional)"
    },
    "status": {
      "type": "string",
      "enum": ["pending", "completed"],
      "description": "New status (optional)"
    }
  },
  "required": ["task_id"]
}
```

### Example Usage
```json
{
  "task_id": "task_67890",
  "due_date": "2026-01-10T18:00:00Z",
  "priority": "high"
}
```

### Response Schema
```json
{
  "task_id": "string",
  "title": "string",
  "description": "string",
  "due_date": "string",
  "priority": "string",
  "status": "string",
  "updated_at": "string"
}
```

## Error Handling

### Common Error Responses

| Error Code | Description |
|------------|-------------|
| INVALID_INPUT | Provided parameters don't match the schema |
| TASK_NOT_FOUND | The specified task ID does not exist |
| UNAUTHORIZED | User trying to access another user's tasks |
| INTERNAL_ERROR | Internal server error occurred during operation |

### Example Error Response
```json
{
  "error": {
    "code": "TASK_NOT_FOUND",
    "message": "The specified task ID does not exist"
  }
}
```