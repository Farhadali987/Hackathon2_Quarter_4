# Intermediate Features Specification

## Overview

This document defines the intermediate features required for the todo application, building upon the basic features. These features enhance the functionality with priorities, tags, and advanced search/filtering capabilities.

## Enhanced Features

### 1. Task Priorities
- **Functionality**: Assign priority levels to tasks to indicate importance
- **Priority Levels**:
  - Low (L)
  - Medium (M) 
  - High (H)
  - Critical (C)
- **Default**: Medium priority if not specified
- **Assignment**: Set priority during creation or update
- **Display**: Show priority indicators in task listings
- **Sorting**: Sort by priority when viewing tasks

### 2. Task Tags
- **Functionality**: Associate tags with tasks for categorization and grouping
- **Format**: Comma-separated tags (e.g., "work, urgent, meeting")
- **Constraints**: 
  - Tag names: alphanumeric, hyphens, underscores only
  - Max 10 tags per task
  - Max 20 characters per tag
- **Operations**:
  - Add tags during creation or update
  - Remove individual tags
  - Replace all tags
- **Validation**: Prevent duplicate tags on same task

### 3. Advanced Search
- **Functionality**: Find tasks based on various criteria
- **Search Fields**:
  - Title (partial match, case-insensitive)
  - Description (partial match, case-insensitive)
  - Tags (exact match)
  - Priority level
  - Completion status
- **Search Syntax**:
  ```
  todo search --title "groceries" --tag "urgent" --priority H
  todo search --completed=false --tag "work"
  ```
- **Wildcards**: Support for wildcard searches (* for multiple chars, ? for single char)

### 4. Filtering
- **Functionality**: Filter task lists based on criteria
- **Filter Options**:
  - By priority: `--priority L,M,H,C`
  - By tags: `--tag work,home`
  - By completion status: `--completed true/false/all`
  - By date range: `--created-after YYYY-MM-DD --created-before YYYY-MM-DD`
- **Combination**: Support combining multiple filters
- **Syntax**:
  ```
  todo list --priority H,C --tag urgent --completed false
  ```

### 5. Sorting
- **Functionality**: Order task lists based on different criteria
- **Sort Options**:
  - By ID (default): `--sort id`
  - By creation date: `--sort created`
  - By priority: `--sort priority`
  - By title: `--sort title`
  - Reverse order: `--reverse`
- **Syntax**:
  ```
  todo list --sort priority --reverse
  todo list --sort created
  ```

## Data Model Extensions

### Extended Task Entity
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | Integer | Auto-increment, Primary Key | Unique identifier for the task |
| title | String | Not null, Length: 1-200 chars | Brief description of the task |
| description | String | Nullable, Length: 0-1000 chars | Detailed information about the task |
| completed | Boolean | Not null, Default: false | Completion status of the task |
| priority | String | Not null, Default: "M", Values: L/M/H/C | Priority level of the task |
| tags | Array<String> | Max 10 elements, Max 20 chars each | Associated tags for categorization |
| created_at | DateTime | Not null | Timestamp when the task was created |
| updated_at | DateTime | Nullable | Timestamp when the task was last updated |

## Command-Line Interface Extension

### Extended Commands
```
todo add "Title" ["Description"] --priority [L/M/H/C] --tags "tag1,tag2,tag3"
todo list --priority [L/M/H/C,...] --tag ["tag1,tag2"] --completed [true/false/all] --sort [id/created/priority/title] --reverse
todo search --title "pattern" --description "pattern" --tag ["tag1,tag2"] --priority [L/M/H/C,...] --completed [true/false]
todo update <id> ["New Title"] ["New Description"] --priority [L/M/H/C] --tags "tag1,tag2,tag3" --add-tag "newtag" --remove-tag "oldtage"
todo mark <id> [complete|incomplete|toggle]
todo delete <id>
```

### Examples
```
todo add "Complete project proposal" "Finish the Q4 project proposal for client" --priority H --tags "work,urgent,client"
todo list --priority H,C --tag urgent --completed false --sort priority --reverse
todo search --title "report" --tag "monthly"
todo update 5 --priority C --add-tag "review-needed"
todo update 5 --remove-tag "work" --tags "personal,low-priority"
```

## Validation Rules

### Priority Validation
- Only valid priority levels (L, M, H, C) accepted
- Case-insensitive input (h, H, High, HIGH all treated as H)

### Tag Validation
- Tags must be alphanumeric with hyphens and underscores only
- No duplicate tags per task
- Maximum 10 tags per task
- Maximum 20 characters per tag
- Tags converted to lowercase for consistency

### Date Validation
- Valid ISO 8601 date format (YYYY-MM-DD)
- Dates in the past or future accepted
- Proper error message for invalid date formats

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| E101 | Invalid priority level | Priority must be L, M, H, or C |
| E102 | Invalid tag format | Tags must be alphanumeric with hyphens/underscores only |
| E103 | Too many tags | Maximum 10 tags per task allowed |
| E104 | Tag too long | Maximum 20 characters per tag allowed |
| E105 | Invalid date format | Date must be in YYYY-MM-DD format |
| E106 | Invalid sort option | Sort must be id, created, priority, or title |
| E107 | Invalid filter value | Filter value does not match expected format |

## Success Criteria

- All intermediate features are implemented and functional
- Priority assignment and display working correctly
- Tagging system supports all required operations
- Search functionality works across all specified fields
- Filtering works with all specified options
- Sorting works with all specified criteria
- Command-line interface accepts all extended commands
- Proper validation and error handling for all new features
- Backward compatibility maintained with basic features