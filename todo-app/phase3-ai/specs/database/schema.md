# Database Schema Specification

## Overview

This specification defines the updated database schema to support the chatbot functionality, including tables for tasks, conversations, and messages with proper foreign key relationships to user_id.

## Entity Relationship Diagram

```
Users
┌─────────────────┐
│ user_id (PK)    │
│ username        │
│ email           │
│ password_hash   │
│ created_at      │
│ updated_at      │
└─────────────────┘
         │
         │ 1
         │
         │ *
┌─────────────────┐
│ Conversations   │
├─────────────────┤
│ conversation_id │ (PK)
│ user_id (FK)    │
│ title           │
│ created_at      │
│ updated_at      │
└─────────────────┘
         │
         │ 1
         │
         │ *
┌─────────────────┐
│ Messages        │
├─────────────────┤
│ message_id (PK) │
│ conversation_id │ (FK)
│ sender_type     │
│ content         │
│ timestamp       │
│ action_performed│
│ task_details    │
└─────────────────┘
         │
         │ 1
         │
         │ *
┌─────────────────┐
│ Tasks           │
├─────────────────┤
│ task_id (PK)    │
│ user_id (FK)    │
│ title           │
│ description     │
│ due_date        │
│ priority        │
│ status          │
│ created_at      │
│ updated_at      │
└─────────────────┘
```

## Table: Users (existing, referenced)

This table is inherited from previous phases and contains user account information.

## Table: Tasks

### Description
Stores the user's todo tasks with their details and status.

### Schema
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| task_id | UUID | PRIMARY KEY | Unique identifier for the task |
| user_id | UUID | FOREIGN KEY (users.user_id) | Reference to the user who owns the task |
| title | VARCHAR(255) | NOT NULL | Title of the task |
| description | TEXT | | Detailed description of the task |
| due_date | TIMESTAMP | | Due date of the task |
| priority | VARCHAR(20) | CHECK (priority IN ('low', 'medium', 'high')) | Priority level of the task |
| status | VARCHAR(20) | CHECK (status IN ('pending', 'completed')) DEFAULT 'pending' | Current status of the task |
| created_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the task was created |
| updated_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the task was last updated |

### Indexes
- `idx_tasks_user_id`: Index on user_id for efficient user-specific queries
- `idx_tasks_status`: Index on status for filtering by task status
- `idx_tasks_due_date`: Index on due_date for date-based queries

## Table: Conversations

### Description
Stores conversation sessions between users and the chatbot.

### Schema
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| conversation_id | UUID | PRIMARY KEY | Unique identifier for the conversation |
| user_id | UUID | FOREIGN KEY (users.user_id) | Reference to the user who owns the conversation |
| title | VARCHAR(255) | | Title of the conversation (auto-generated from first message if not provided) |
| created_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the conversation was created |
| updated_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the conversation was last updated |

### Indexes
- `idx_conversations_user_id`: Index on user_id for efficient user-specific queries
- `idx_conversations_updated_at`: Index on updated_at for chronological ordering

## Table: Messages

### Description
Stores individual messages within conversations, including both user inputs and bot responses.

### Schema
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| message_id | UUID | PRIMARY KEY | Unique identifier for the message |
| conversation_id | UUID | FOREIGN KEY (conversations.conversation_id) | Reference to the conversation this message belongs to |
| sender_type | VARCHAR(20) | NOT NULL CHECK (sender_type IN ('user', 'bot')) | Type of sender (user or bot) |
| content | TEXT | NOT NULL | Content of the message |
| timestamp | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the message was sent |
| action_performed | VARCHAR(50) | | The action performed by the bot (e.g., 'add_task', 'list_tasks') |
| task_details | JSONB | | JSON object containing details of the task affected by the action (if applicable) |

### Indexes
- `idx_messages_conversation_id`: Index on conversation_id for efficient conversation-specific queries
- `idx_messages_timestamp`: Index on timestamp for chronological ordering

## Foreign Key Constraints

1. `conversations.user_id` references `users.user_id`
2. `messages.conversation_id` references `conversations.conversation_id`
3. `tasks.user_id` references `users.user_id`

## Additional Constraints

1. A user can only access their own conversations and tasks
2. Messages must belong to a valid conversation
3. Tasks must belong to a valid user
4. Conversation and task timestamps are automatically updated on changes

## Sample Queries

### Get all tasks for a user
```sql
SELECT * FROM tasks WHERE user_id = $1;
```

### Get conversation history
```sql
SELECT m.* 
FROM messages m
JOIN conversations c ON m.conversation_id = c.conversation_id
WHERE c.conversation_id = $1
ORDER BY m.timestamp;
```

### Get recent conversations for a user
```sql
SELECT * FROM conversations 
WHERE user_id = $1 
ORDER BY updated_at DESC 
LIMIT 10;
```