# Basic Features Specification

## Overview

This document defines the basic features required for the Phase I console-based todo application. These features form the foundation of the entire Evolution of Todo project and must be implemented before advancing to more complex phases.

## Core Features

### 1. Add a New Task
- **Functionality**: Allow users to create new tasks with a title and optional description
- **Input**: Task title (required), task description (optional)
- **Validation**: 
  - Title must not be empty
  - Title length should be between 1-200 characters
  - Description length should be between 0-1000 characters
- **Output**: Confirmation message with assigned task ID
- **Error Handling**: Display appropriate error message if validation fails

### 2. List All Tasks
- **Functionality**: Display all tasks with their details in a readable format
- **Output Format**:
  ```
  ID | Title | Description | Status
  ---|-------|-------------|--------
  1  | Buy groceries | Milk, bread, eggs | Pending
  2  | Finish report | Complete quarterly report | Completed
  ```
- **Sorting**: Tasks listed in chronological order (oldest first)
- **Pagination**: If more than 50 tasks, implement pagination (20 per page)

### 3. Update a Task
- **Functionality**: Modify the title or description of an existing task
- **Input**: Task ID, new title (optional), new description (optional)
- **Validation**:
  - Task ID must exist
  - At least one field (title or description) must be provided
  - Title length should be between 1-200 characters if provided
  - Description length should be between 0-1000 characters if provided
- **Output**: Confirmation message of successful update
- **Error Handling**: Display appropriate error if task ID doesn't exist or validation fails

### 4. Delete a Task
- **Functionality**: Remove a task from the system by its ID
- **Input**: Task ID
- **Validation**: Task ID must exist
- **Output**: Confirmation message of successful deletion
- **Error Handling**: Display appropriate error if task ID doesn't exist
- **Confirmation**: Require user confirmation before deletion

### 5. Mark Task as Complete/Incomplete
- **Functionality**: Toggle the completion status of a task
- **Input**: Task ID, desired status (complete/incomplete)
- **Validation**: Task ID must exist
- **Output**: Confirmation message of status change
- **Error Handling**: Display appropriate error if task ID doesn't exist
- **Toggle Option**: Allow toggling between statuses without specifying target status

## Data Model

### Task Entity
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | Integer | Auto-increment, Primary Key | Unique identifier for the task |
| title | String | Not null, Length: 1-200 chars | Brief description of the task |
| description | String | Nullable, Length: 0-1000 chars | Detailed information about the task |
| completed | Boolean | Not null, Default: false | Completion status of the task |
| created_at | DateTime | Not null | Timestamp when the task was created |

## Command-Line Interface Specification

### Commands
```
todo add "Title" ["Description"]     # Add a new task
todo list                          # List all tasks
todo update <id> ["New Title"] ["New Description"]  # Update a task
todo delete <id>                   # Delete a task
todo mark <id> [complete|incomplete|toggle]  # Mark task status
```

### Examples
```
todo add "Buy groceries" "Milk, bread, eggs"
todo list
todo update 1 "Buy weekly groceries" "Milk, bread, eggs, fruits"
todo delete 1
todo mark 2 complete
todo mark 3 toggle
```

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| E001 | Empty title provided | Title cannot be empty |
| E002 | Invalid task ID | Task with given ID does not exist |
| E003 | No fields to update | At least one field must be provided for update |
| E004 | Invalid status | Status must be 'complete', 'incomplete', or 'toggle' |
| E005 | Invalid command | Command not recognized |

## Success Criteria

- All five basic features are implemented and functional
- Command-line interface accepts all specified commands
- Proper error handling for all edge cases
- Data persistence (even if in-memory for Phase I)
- User-friendly output formatting
- Consistent behavior across all operations