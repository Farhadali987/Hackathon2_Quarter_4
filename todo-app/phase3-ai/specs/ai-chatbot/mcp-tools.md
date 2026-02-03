# MCP Tools: Task Management

## Overview
MCP tools for managing tasks through natural language commands. These tools are called by the AI agent based on user intent.

## add_task

### Description
Creates a new task in the database.

### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | integer | Yes | The ID of the user creating the task |
| title | string | Yes | The title of the task |
| description | string | No | Optional description of the task |
| priority | string | No | Priority level (low, medium, high) - defaults to medium |
| due_date | string | No | Due date in ISO 8601 format |

### Returns
| Field | Type | Description |
|-------|------|-------------|
| task_id | integer | The ID of the newly created task |
| title | string | The title of the task |
| description | string | The description of the task |
| status | string | Current status of the task (pending) |
| created_at | string | Creation timestamp in ISO 8601 format |

### Example
```json
{
  "user_id": 123,
  "title": "buy milk",
  "description": "Get 2% milk from the grocery store",
  "priority": "medium"
}
```

## list_tasks

### Description
Retrieves a list of tasks for a user, with optional filtering.

### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | integer | Yes | The ID of the user whose tasks to retrieve |
| status | string | No | Filter by status (pending, completed, all) - defaults to all |
| priority | string | No | Filter by priority (low, medium, high) - optional |
| limit | integer | No | Maximum number of tasks to return - optional, defaults to 50 |
| offset | integer | No | Number of tasks to skip - optional, defaults to 0 |

### Returns
| Field | Type | Description |
|-------|------|-------------|
| tasks | array | Array of task objects |
| total_count | integer | Total number of tasks matching the criteria |

### Task Object
| Field | Type | Description |
|-------|------|-------------|
| task_id | integer | The ID of the task |
| title | string | The title of the task |
| description | string | The description of the task |
| status | string | Current status of the task (pending, completed) |
| priority | string | Priority level of the task |
| due_date | string | Due date in ISO 8601 format (null if not set) |
| created_at | string | Creation timestamp in ISO 8601 format |

### Example
```json
{
  "user_id": 123,
  "status": "pending",
  "limit": 10
}
```

## complete_task

### Description
Marks a task as completed.

### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | integer | Yes | The ID of the user who owns the task |
| task_id | integer | Yes | The ID of the task to mark as completed |

### Returns
| Field | Type | Description |
|-------|------|-------------|
| task_id | integer | The ID of the task |
| title | string | The title of the task |
| status | string | Updated status of the task (completed) |
| completed_at | string | Completion timestamp in ISO 8601 format |

### Example
```json
{
  "user_id": 123,
  "task_id": 456
}
```

## delete_task

### Description
Deletes a task from the database.

### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | integer | Yes | The ID of the user who owns the task |
| task_id | integer | Yes | The ID of the task to delete |

### Returns
| Field | Type | Description |
|-------|------|-------------|
| success | boolean | Whether the deletion was successful |
| message | string | Confirmation message |

### Example
```json
{
  "user_id": 123,
  "task_id": 456
}
```

## update_task

### Description
Updates an existing task's properties.

### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| user_id | integer | Yes | The ID of the user who owns the task |
| task_id | integer | Yes | The ID of the task to update |
| title | string | No | New title for the task |
| description | string | No | New description for the task |
| status | string | No | New status for the task (pending, completed) |
| priority | string | No | New priority level (low, medium, high) |
| due_date | string | No | New due date in ISO 8601 format |

### Returns
| Field | Type | Description |
|-------|------|-------------|
| task_id | integer | The ID of the updated task |
| title | string | The updated title of the task |
| description | string | The updated description of the task |
| status | string | The updated status of the task |
| priority | string | The updated priority level |
| due_date | string | The updated due date in ISO 8601 format |

### Example
```json
{
  "user_id": 123,
  "task_id": 456,
  "title": "buy almond milk",
  "priority": "high"
}
```