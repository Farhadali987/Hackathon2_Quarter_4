# Data Model: AI-Powered Todo Chatbot

## Overview
Data models for the AI-powered todo chatbot, extending the existing task management system with conversation and message tracking capabilities.

## Entity Definitions

### Task
Extends the existing Task model with additional fields for AI interactions.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the task |
| user_id | INTEGER | FOREIGN KEY (users.id), NOT NULL | ID of the user who owns the task |
| title | VARCHAR(255) | NOT NULL | Title of the task |
| description | TEXT | NULL | Detailed description of the task |
| status | VARCHAR(20) | DEFAULT 'pending', NOT NULL | Status of the task (pending, completed) |
| priority | VARCHAR(20) | DEFAULT 'medium', NOT NULL | Priority level (low, medium, high) |
| due_date | TIMESTAMP | NULL | Due date for the task |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp when the task was created |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | Timestamp when the task was last updated |
| completed_at | TIMESTAMP | NULL | Timestamp when the task was marked as completed |
| ai_context | JSON | NULL | Additional context for AI interactions |

### Conversation
Tracks conversation threads between users and the AI assistant.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | VARCHAR(36) | PRIMARY KEY | UUID for the conversation |
| user_id | INTEGER | FOREIGN KEY (users.id), NOT NULL | ID of the user participating in the conversation |
| title | VARCHAR(255) | NULL | Auto-generated title for the conversation |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp when the conversation was started |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | Timestamp when the conversation was last updated |
| metadata | JSON | NULL | Additional metadata about the conversation |

### Message
Stores individual messages within conversations.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the message |
| conversation_id | VARCHAR(36) | FOREIGN KEY (conversations.id), NOT NULL | ID of the conversation this message belongs to |
| user_id | INTEGER | FOREIGN KEY (users.id), NOT NULL | ID of the user who sent the message |
| role | VARCHAR(20) | NOT NULL | Role of the message sender (user, assistant, system) |
| content | TEXT | NOT NULL | Content of the message |
| timestamp | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp when the message was sent |
| metadata | JSON | NULL | Additional metadata about the message (tool calls, etc.) |

## Relationships

- `tasks.user_id` → `users.id` (many-to-one)
- `conversations.user_id` → `users.id` (many-to-one)
- `messages.conversation_id` → `conversations.id` (many-to-one)
- `messages.user_id` → `users.id` (many-to-one)

## Validation Rules

### Task Validation
- Title must not be empty
- Status must be one of: 'pending', 'completed'
- Priority must be one of: 'low', 'medium', 'high'
- Due date must be in the future if provided

### Conversation Validation
- User ID must exist in users table
- Conversation ID must be a valid UUID

### Message Validation
- Conversation ID must exist in conversations table
- User ID must exist in users table
- Role must be one of: 'user', 'assistant', 'system'
- Content must not be empty

## State Transitions

### Task State Transitions
- `pending` → `completed`: When task is marked as done
- `completed` → `pending`: When task is reopened (optional feature)

### Conversation State Transitions
- New conversation starts with `created_at` timestamp
- Updated whenever a new message is added to the conversation

## Indexes

### Task Indexes
- `idx_user_id`: Index on user_id for efficient user-specific queries
- `idx_status`: Index on status for filtering by task status
- `idx_due_date`: Index on due_date for date-based queries
- `idx_user_status`: Composite index on (user_id, status) for common user-status queries

### Conversation Indexes
- `idx_user_id`: Index on user_id for efficient user-specific queries
- `idx_created_at`: Index on created_at for chronological ordering

### Message Indexes
- `idx_conversation_id`: Index on conversation_id for efficient conversation queries
- `idx_timestamp`: Index on timestamp for chronological ordering
- `idx_user_id`: Index on user_id for user-specific queries
- `idx_conversation_timestamp`: Composite index on (conversation_id, timestamp) for ordered message retrieval