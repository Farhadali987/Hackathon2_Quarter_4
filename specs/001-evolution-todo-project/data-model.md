# Data Model: Evolution of Todo Project

## Overview
This document defines the data models for the Evolution of Todo project, spanning all five phases. The models are designed to evolve from simple in-memory structures to complex distributed entities while maintaining backward compatibility and consistency.

## Core Entities

### 1. Task Entity
The Task entity is central to the application and evolves significantly across phases.

#### Phase I (Console) Schema
```python
class Task:
    id: int              # Unique identifier
    title: str           # Task title (required, 1-200 chars)
    description: str     # Task description (optional, 0-1000 chars)
    completed: bool      # Completion status (default: False)
    created_at: datetime # Creation timestamp
```

#### Phase II (Web) Schema
```python
class Task(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=1000)
    completed: bool = Field(default=False)
    priority: str = Field(default="M", regex=r"^[LMHC]$")  # L/M/H/C
    tags: List[str] = Field(default=[])
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=True)
    due_date: datetime = Field(nullable=True)
    user_id: int = Field(foreign_key="user.id")
    
    # Relationships
    user: User = Relationship(back_populates="tasks")
```

#### Phase III (AI) Schema
```python
class Task(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=1000)
    completed: bool = Field(default=False)
    priority: str = Field(default="M", regex=r"^[LMHC]$")  # L/M/H/C
    tags: List[str] = Field(default=[])
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=True)
    due_date: datetime = Field(nullable=True)
    reminder_times: List[datetime] = Field(default=[])
    recurrence_pattern: str = Field(nullable=True, regex=r"^(daily|weekly|monthly|yearly|custom)$")
    recurrence_interval: int = Field(default=1, nullable=True)
    recurrence_end: datetime = Field(nullable=True)
    parent_task_id: int = Field(foreign_key="task.id", nullable=True)
    category: str = Field(max_length=50, nullable=True)
    project_id: int = Field(foreign_key="project.id", nullable=True)
    dependencies: List[int] = Field(default=[])  # List of dependent task IDs
    estimated_duration: int = Field(nullable=True)  # In minutes
    
    # Relationships
    user: User = Relationship(back_populates="tasks")
    project: Project = Relationship(back_populates="tasks")
    parent_task: Task = Relationship(back_populates="subtasks")
    subtasks: List[Task] = Relationship(back_populates="parent_task")
```

### 2. User Entity
Introduced in Phase II with authentication.

```python
class User(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    email: str = Field(unique=True, nullable=False)
    username: str = Field(max_length=50, unique=True, nullable=False)
    hashed_password: str = Field(nullable=False)
    is_active: bool = Field(default=True)
    is_verified: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=True)
    
    # Relationships
    tasks: List[Task] = Relationship(back_populates="user")
    projects: List[Project] = Relationship(back_populates="owner")
    conversations: List[Conversation] = Relationship(back_populates="user")
```

### 3. Project Entity
Organizational structure for grouping related tasks.

```python
class Project(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str = Field(max_length=100, nullable=False)
    description: str = Field(default="", max_length=500)
    start_date: datetime = Field(nullable=True)
    end_date: datetime = Field(nullable=True)
    status: str = Field(default="active", regex=r"^(active|completed|cancelled)$")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=True)
    owner_id: int = Field(foreign_key="user.id")
    parent_project_id: int = Field(foreign_key="project.id", nullable=True)
    
    # Relationships
    owner: User = Relationship(back_populates="projects")
    tasks: List[Task] = Relationship(back_populates="project")
    parent_project: Project = Relationship(back_populates="subprojects")
    subprojects: List[Project] = Relationship(back_populates="parent_project")
```

### 4. Conversation Entity (Phase III)
For AI chatbot interactions.

```python
class Conversation(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(max_length=200, nullable=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    user_id: int = Field(foreign_key="user.id")
    status: str = Field(default="active", regex=r"^(active|completed|archived)$")
    
    # Relationships
    user: User = Relationship(back_populates="conversations")
    messages: List[Message] = Relationship(back_populates="conversation")
```

### 5. Message Entity (Phase III)
Individual messages in a conversation.

```python
class Message(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    content: str = Field(nullable=False)
    role: str = Field(regex=r"^(user|assistant|system)$")  # Who sent the message
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    conversation_id: int = Field(foreign_key="conversation.id")
    metadata: Dict = Field(default={})  # Additional context data
    
    # Relationships
    conversation: Conversation = Relationship(back_populates="messages")
```

### 6. RecurringTaskTemplate Entity (Phase III)
Template for recurring tasks.

```python
class RecurringTaskTemplate(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=1000)
    priority: str = Field(default="M", regex=r"^[LMHC]$")
    tags: List[str] = Field(default=[])
    due_time_offset: int = Field(default=0)  # Minutes from start of day
    recurrence_pattern: str = Field(regex=r"^(daily|weekly|monthly|yearly|custom)$")
    recurrence_interval: int = Field(default=1)
    recurrence_start: datetime = Field(default_factory=datetime.utcnow)
    recurrence_end: datetime = Field(nullable=True)
    recurrence_count_limit: int = Field(nullable=True)
    active: bool = Field(default=True)
    created_by_user_id: int = Field(foreign_key="user.id")
    assigned_to_user_id: int = Field(foreign_key="user.id")
    
    # Relationships
    creator: User = Relationship(sa_relationship_kwargs={"foreign_keys": "[RecurringTaskTemplate.created_by_user_id]"})
    assignee: User = Relationship(sa_relationship_kwargs={"foreign_keys": "[RecurringTaskTemplate.assigned_to_user_id]"})
```

## State Transitions

### Task State Transitions
```
Pending → Completed
Pending → Deleted
Completed → Pending (reopened)
```

### Project State Transitions
```
Active → Completed
Active → Cancelled
Cancelled → Active (reopened)
```

### Conversation State Transitions
```
Active → Completed
Active → Archived
Completed → Active (reopened)
```

## Validation Rules

### Task Validation
- Title: Required, 1-200 characters
- Description: Optional, 0-1000 characters
- Priority: Must be one of L/M/H/C
- Tags: Maximum 10 tags, each 1-20 characters
- Due date: Must be a valid future date if provided
- Dependencies: Cannot create circular dependencies

### User Validation
- Email: Must be valid email format and unique
- Username: 3-50 characters, alphanumeric with underscores/hyphens
- Password: Minimum 8 characters with mixed case, numbers, and special chars

### Project Validation
- Name: Required, 1-100 characters
- Owner: Must be an existing user
- Date range: End date must be after start date if both specified

## Indexes and Performance

### Primary Indexes
- Task.id (primary key)
- User.id (primary key)
- Project.id (primary key)
- Conversation.id (primary key)

### Secondary Indexes
- Task.user_id (foreign key)
- Task.project_id (foreign key)
- Task.due_date (for sorting/filtering)
- Task.created_at (for chronological ordering)
- User.email (unique index for login)
- Conversation.user_id (foreign key)

### Composite Indexes
- Task (user_id, completed) - for user task lists
- Task (user_id, due_date) - for upcoming tasks
- Task (user_id, priority) - for priority sorting

## Evolvability Considerations

### Forward Compatibility
- All new fields added as optional with sensible defaults
- Enum values extendable without breaking existing clients
- Metadata fields for storing phase-specific data

### Backward Compatibility
- Phase I console app works with Phase V database schema
- API responses include only fields relevant to the requesting client
- Clear migration paths between schema versions

## Dapr State Store Representation

For Phase V, entities are also represented in Dapr state stores:

```json
{
  "taskId": {
    "id": 123,
    "title": "Sample Task",
    "description": "Task description",
    "completed": false,
    "userId": 456,
    "timestamp": "2026-01-12T10:00:00Z",
    "version": "1.0"
  }
}
```

## Event Schema for Kafka/Redpanda

### Task Created Event
```json
{
  "eventId": "uuid",
  "eventType": "task.created",
  "timestamp": "2026-01-12T10:00:00Z",
  "data": {
    "taskId": 123,
    "userId": 456,
    "title": "Sample Task",
    "description": "Task description",
    "createdAt": "2026-01-12T10:00:00Z"
  }
}
```

### Task Updated Event
```json
{
  "eventId": "uuid",
  "eventType": "task.updated",
  "timestamp": "2026-01-12T10:05:00Z",
  "data": {
    "taskId": 123,
    "userId": 456,
    "updates": {
      "title": "Updated Task Title",
      "completed": true
    },
    "updatedAt": "2026-01-12T10:05:00Z"
  }
}
```

### Task Deleted Event
```json
{
  "eventId": "uuid",
  "eventType": "task.deleted",
  "timestamp": "2026-01-12T10:10:00Z",
  "data": {
    "taskId": 123,
    "userId": 456,
    "deletedAt": "2026-01-12T10:10:00Z"
  }
}
```

This data model provides a robust foundation that can evolve from a simple console application to a complex, distributed, cloud-native system while maintaining consistency and compatibility across all phases of the Evolution of Todo project.