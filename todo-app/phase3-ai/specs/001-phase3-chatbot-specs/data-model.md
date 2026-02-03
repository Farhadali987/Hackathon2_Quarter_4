# Data Model: Phase III - Chatbot Interface for Todo App

## Overview
This document defines the data models for the chatbot interface, including entities, their attributes, relationships, and validation rules.

## Entity: Task

### Description
Represents a user's todo item with attributes like title, description, status, and due date.

### Attributes
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| task_id | UUID | PRIMARY KEY | Unique identifier for the task |
| user_id | UUID | FOREIGN KEY (users.user_id) | Reference to the user who owns the task |
| title | VARCHAR(255) | NOT NULL | Title of the task |
| description | TEXT | | Detailed description of the task |
| due_date | TIMESTAMP | | Due date of the task |
| priority | VARCHAR(20) | CHECK (priority IN ('low', 'medium', 'high')) | Priority level of the task |
| status | VARCHAR(20) | CHECK (status IN ('pending', 'completed')) DEFAULT 'pending' | Current status of the task |
| created_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the task was created |
| updated_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the task was last updated |

### Relationships
- Belongs to: User (user_id → users.user_id)
- Belongs to: Conversation (via messages that reference tasks)

### Validation Rules
- Title must not be empty
- Priority must be one of 'low', 'medium', or 'high'
- Status must be one of 'pending' or 'completed'
- Due date must be a valid future date (optional)

## Entity: Conversation

### Description
Represents a session of interaction between user and chatbot.

### Attributes
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| conversation_id | UUID | PRIMARY KEY | Unique identifier for the conversation |
| user_id | UUID | FOREIGN KEY (users.user_id) | Reference to the user who owns the conversation |
| title | VARCHAR(255) | | Title of the conversation (auto-generated from first message if not provided) |
| created_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the conversation was created |
| updated_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the conversation was last updated |

### Relationships
- Belongs to: User (user_id → users.user_id)
- Has many: Messages (conversation_id → messages.conversation_id)

### Validation Rules
- User_id must reference an existing user
- Title can be auto-generated if not provided

## Entity: Message

### Description
Represents an individual exchange within a conversation (user input or bot response).

### Attributes
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| message_id | UUID | PRIMARY KEY | Unique identifier for the message |
| conversation_id | UUID | FOREIGN KEY (conversations.conversation_id) | Reference to the conversation this message belongs to |
| sender_type | VARCHAR(20) | NOT NULL CHECK (sender_type IN ('user', 'bot')) | Type of sender (user or bot) |
| content | TEXT | NOT NULL | Content of the message |
| timestamp | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the message was sent |
| action_performed | VARCHAR(50) | | The action performed by the bot (e.g., 'add_task', 'list_tasks') |
| task_details | JSONB | | JSON object containing details of the task affected by the action (if applicable) |

### Relationships
- Belongs to: Conversation (conversation_id → conversations.conversation_id)

### Validation Rules
- Sender_type must be either 'user' or 'bot'
- Content must not be empty
- Action_performed must be a valid action if present
- Task_details must be valid JSON if present

## State Transitions

### Task State Transitions
- `pending` → `completed`: When a task is marked as done
- `completed` → `pending`: When a completed task is reopened

### Message State Transitions
- `sent` → `delivered`: When the message is successfully delivered to the recipient
- `sent` → `error`: When there's an issue delivering the message

## Indexes

### Task Indexes
- `idx_tasks_user_id`: Index on user_id for efficient user-specific queries
- `idx_tasks_status`: Index on status for filtering by task status
- `idx_tasks_due_date`: Index on due_date for date-based queries

### Conversation Indexes
- `idx_conversations_user_id`: Index on user_id for efficient user-specific queries
- `idx_conversations_updated_at`: Index on updated_at for chronological ordering

### Message Indexes
- `idx_messages_conversation_id`: Index on conversation_id for efficient conversation-specific queries
- `idx_messages_timestamp`: Index on timestamp for chronological ordering