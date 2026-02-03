# Data Model: AI-Powered Todo Chatbot

**Feature**: AI-Powered Todo Chatbot
**Date**: 2026-01-27
**Status**: Complete

## Overview

This document defines the database schema for the Phase III Todo AI Chatbot. The data model supports stateless architecture with user isolation, conversation persistence, and task management through natural language.

## Database: Neon PostgreSQL

**Version**: PostgreSQL 15+
**Driver**: psycopg3 (async)
**ORM**: SQLAlchemy 2.0 with async support

## Entity Relationship Diagram

```text
┌─────────────┐
│    User     │ (Managed by Better Auth)
│─────────────│
│ id (UUID)   │
│ email       │
│ ...         │
└──────┬──────┘
       │
       │ 1:N
       │
       ├──────────────────────────────┐
       │                              │
       │                              │
┌──────▼──────┐              ┌───────▼────────┐
│    Task     │              │ Conversation   │
│─────────────│              │────────────────│
│ id (UUID)   │              │ id (UUID)      │
│ user_id     │              │ user_id        │
│ title       │              │ created_at     │
│ description │              │ updated_at     │
│ completed   │              └────────┬───────┘
│ priority    │                       │
│ due_date    │                       │ 1:N
│ tags        │                       │
│ created_at  │              ┌────────▼────────┐
│ updated_at  │              │    Message      │
└─────────────┘              │─────────────────│
                             │ id (UUID)       │
                             │ conversation_id │
                             │ user_id         │
                             │ role            │
                             │ content         │
                             │ created_at      │
                             └─────────────────┘
```

## Entity Definitions

### 1. Task

**Purpose**: Represents a user's todo item with title, description, status, priority, due date, and tags.

**Table Name**: `tasks`

**Columns**:

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique task identifier |
| user_id | UUID | NOT NULL, FOREIGN KEY → users(id) | Owner of the task |
| title | VARCHAR(200) | NOT NULL | Task title (max 200 chars) |
| description | TEXT | NULL | Optional detailed description |
| completed | BOOLEAN | NOT NULL, DEFAULT false | Completion status |
| priority | VARCHAR(10) | NULL, CHECK IN ('low', 'medium', 'high') | Task priority level |
| due_date | TIMESTAMP WITH TIME ZONE | NULL | Optional due date |
| tags | TEXT[] | NULL, DEFAULT '{}' | Array of tag strings |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Creation timestamp |
| updated_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Last update timestamp |

**Indexes**:
```sql
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_user_completed ON tasks(user_id, completed);
CREATE INDEX idx_tasks_user_priority ON tasks(user_id, priority) WHERE priority IS NOT NULL;
CREATE INDEX idx_tasks_due_date ON tasks(due_date) WHERE due_date IS NOT NULL;
CREATE INDEX idx_tasks_created_at ON tasks(created_at);
```

**Constraints**:
```sql
ALTER TABLE tasks ADD CONSTRAINT fk_tasks_user
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE;

ALTER TABLE tasks ADD CONSTRAINT chk_tasks_title_not_empty
  CHECK (LENGTH(TRIM(title)) > 0);

ALTER TABLE tasks ADD CONSTRAINT chk_tasks_priority_valid
  CHECK (priority IS NULL OR priority IN ('low', 'medium', 'high'));
```

**Triggers**:
```sql
-- Auto-update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_tasks_updated_at
  BEFORE UPDATE ON tasks
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

**SQLAlchemy Model**:
```python
from sqlalchemy import Column, String, Boolean, DateTime, ARRAY, Text, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

class Task(Base):
    __tablename__ = "tasks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, nullable=False, default=False, index=True)
    priority = Column(String(10), nullable=True, index=True)
    due_date = Column(DateTime(timezone=True), nullable=True, index=True)
    tags = Column(ARRAY(String), nullable=True, default=[])
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="tasks")

    # Constraints
    __table_args__ = (
        CheckConstraint("LENGTH(TRIM(title)) > 0", name="chk_tasks_title_not_empty"),
        CheckConstraint("priority IS NULL OR priority IN ('low', 'medium', 'high')", name="chk_tasks_priority_valid"),
    )
```

**Validation Rules**:
- title: Required, non-empty after trimming, max 200 characters
- user_id: Required, must reference existing user
- completed: Required, defaults to false
- priority: Optional, must be 'low', 'medium', or 'high' if provided
- due_date: Optional, must be valid timestamp with timezone
- tags: Optional, array of strings, defaults to empty array

**State Transitions**:
- New task: completed = false
- Complete task: completed = true
- Uncomplete task: completed = false (allowed)
- Delete task: Hard delete (CASCADE on user deletion)

---

### 2. Conversation

**Purpose**: Represents a conversation thread between a user and the AI assistant.

**Table Name**: `conversations`

**Columns**:

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique conversation identifier |
| user_id | UUID | NOT NULL, FOREIGN KEY → users(id) | Owner of the conversation |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Creation timestamp |
| updated_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Last message timestamp |

**Indexes**:
```sql
CREATE INDEX idx_conversations_user_id ON conversations(user_id);
CREATE INDEX idx_conversations_created_at ON conversations(created_at);
CREATE INDEX idx_conversations_updated_at ON conversations(updated_at);
```

**Constraints**:
```sql
ALTER TABLE conversations ADD CONSTRAINT fk_conversations_user
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE;
```

**Triggers**:
```sql
-- Auto-update updated_at timestamp
CREATE TRIGGER update_conversations_updated_at
  BEFORE UPDATE ON conversations
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

**SQLAlchemy Model**:
```python
class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow, index=True)

    # Relationships
    user = relationship("User", back_populates="conversations")
    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan", order_by="Message.created_at")
```

**Validation Rules**:
- user_id: Required, must reference existing user
- created_at: Auto-generated on creation
- updated_at: Auto-updated on any change

**Lifecycle**:
- Created when user starts new conversation
- Updated when new message is added
- Deleted when user is deleted (CASCADE)
- Archived after 30 days of inactivity (future enhancement)

---

### 3. Message

**Purpose**: Represents individual messages exchanged in a conversation (user or assistant).

**Table Name**: `messages`

**Columns**:

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique message identifier |
| conversation_id | UUID | NOT NULL, FOREIGN KEY → conversations(id) | Parent conversation |
| user_id | UUID | NOT NULL, FOREIGN KEY → users(id) | Owner of the conversation |
| role | VARCHAR(20) | NOT NULL, CHECK IN ('user', 'assistant') | Message sender role |
| content | TEXT | NOT NULL | Message content |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Message timestamp |

**Indexes**:
```sql
CREATE INDEX idx_messages_conversation_id ON messages(conversation_id);
CREATE INDEX idx_messages_user_id ON messages(user_id);
CREATE INDEX idx_messages_created_at ON messages(created_at);
CREATE INDEX idx_messages_conversation_created ON messages(conversation_id, created_at);
```

**Constraints**:
```sql
ALTER TABLE messages ADD CONSTRAINT fk_messages_conversation
  FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE;

ALTER TABLE messages ADD CONSTRAINT fk_messages_user
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE;

ALTER TABLE messages ADD CONSTRAINT chk_messages_role_valid
  CHECK (role IN ('user', 'assistant'));

ALTER TABLE messages ADD CONSTRAINT chk_messages_content_not_empty
  CHECK (LENGTH(TRIM(content)) > 0);
```

**SQLAlchemy Model**:
```python
class Message(Base):
    __tablename__ = "messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    conversation_id = Column(UUID(as_uuid=True), ForeignKey("conversations.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    role = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, index=True)

    # Relationships
    conversation = relationship("Conversation", back_populates="messages")
    user = relationship("User", back_populates="messages")

    # Constraints
    __table_args__ = (
        CheckConstraint("role IN ('user', 'assistant')", name="chk_messages_role_valid"),
        CheckConstraint("LENGTH(TRIM(content)) > 0", name="chk_messages_content_not_empty"),
    )
```

**Validation Rules**:
- conversation_id: Required, must reference existing conversation
- user_id: Required, must reference existing user
- role: Required, must be 'user' or 'assistant'
- content: Required, non-empty after trimming
- created_at: Auto-generated on creation

**Message Flow**:
1. User sends message → role='user', content=user input
2. AI processes and responds → role='assistant', content=AI response
3. Messages ordered chronologically by created_at
4. Last 20 messages retrieved for conversation context

---

## Database Migrations

**Tool**: Alembic

**Migration Files**:
```
alembic/versions/
├── 001_create_tasks_table.py
├── 002_create_conversations_table.py
├── 003_create_messages_table.py
├── 004_add_indexes.py
└── 005_add_triggers.py
```

**Initial Migration**:
```bash
alembic revision --autogenerate -m "Initial schema: tasks, conversations, messages"
alembic upgrade head
```

## Query Patterns

### Common Queries

**1. Get user's tasks (with filters)**:
```sql
SELECT * FROM tasks
WHERE user_id = $1
  AND completed = $2
  AND (priority = $3 OR $3 IS NULL)
  AND (due_date >= $4 OR $4 IS NULL)
  AND (due_date <= $5 OR $5 IS NULL)
ORDER BY created_at DESC
LIMIT $6 OFFSET $7;
```

**2. Get conversation history (last 20 messages)**:
```sql
SELECT * FROM messages
WHERE conversation_id = $1 AND user_id = $2
ORDER BY created_at DESC
LIMIT 20;
```

**3. Create task**:
```sql
INSERT INTO tasks (user_id, title, description, priority, due_date, tags)
VALUES ($1, $2, $3, $4, $5, $6)
RETURNING *;
```

**4. Update task**:
```sql
UPDATE tasks
SET title = COALESCE($2, title),
    description = COALESCE($3, description),
    priority = COALESCE($4, priority),
    due_date = COALESCE($5, due_date),
    tags = COALESCE($6, tags),
    completed = COALESCE($7, completed)
WHERE id = $1 AND user_id = $8
RETURNING *;
```

**5. Delete task**:
```sql
DELETE FROM tasks
WHERE id = $1 AND user_id = $2
RETURNING id;
```

## Performance Considerations

### Indexing Strategy
- All foreign keys indexed for join performance
- Composite indexes for common filter combinations (user_id + completed, user_id + priority)
- Partial indexes for optional fields (due_date, priority)
- Conversation history queries optimized with (conversation_id, created_at) composite index

### Connection Pooling
- Min connections: 5
- Max connections: 20
- Connection timeout: 30 seconds
- Pool recycle: 3600 seconds (1 hour)

### Query Optimization
- Use prepared statements for parameterized queries
- Limit conversation history to 20 messages (pagination for UI)
- Archive old conversations (>30 days) to separate table
- Use EXPLAIN ANALYZE for slow query debugging

## Data Retention

### Active Data
- Tasks: Retained indefinitely (user-managed)
- Conversations: Retained for 30 days of inactivity
- Messages: Retained with parent conversation

### Archival Strategy
- Archive conversations older than 30 days to `conversations_archive` table
- Archive messages with archived conversations to `messages_archive` table
- Provide user export functionality before archival
- Implement soft delete for tasks (add `deleted_at` column in future)

## Security

### User Isolation
- All queries filtered by user_id
- Foreign key constraints enforce referential integrity
- CASCADE delete ensures data cleanup on user deletion

### Data Protection
- No sensitive data stored in plain text
- Database connection encrypted (Neon PostgreSQL SSL)
- Parameterized queries prevent SQL injection
- Row-level security policies (future enhancement)

## Testing

### Unit Tests
- Model validation (constraints, defaults)
- Relationship integrity (foreign keys, cascades)
- Trigger functionality (updated_at auto-update)

### Integration Tests
- CRUD operations for all entities
- User isolation verification
- Cascade delete behavior
- Index performance validation

## Next Steps

1. Generate API contracts in contracts/ directory
2. Generate quickstart.md with database setup instructions
3. Implement Alembic migrations
4. Create seed data for development/testing
