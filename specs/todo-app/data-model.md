# Evolution of Todo Application - Data Models

## Overview

This document defines the data models for the Evolution of Todo Application. The models evolve through each phase of the project, starting with simple in-memory structures and progressing to complex, normalized database schemas with event sourcing.

## Phase I: In-Memory Console App Data Models

### Todo Entity (In-Memory)

```python
from enum import Enum
from datetime import datetime
from typing import List, Optional

class TodoStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"

class TodoPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class Todo:
    def __init__(
        self,
        id: str,
        title: str,
        description: Optional[str] = None,
        status: TodoStatus = TodoStatus.PENDING,
        priority: TodoPriority = TodoPriority.MEDIUM,
        due_date: Optional[datetime] = None,
        completed_at: Optional[datetime] = None,
        created_at: datetime = datetime.now(),
        updated_at: datetime = datetime.now(),
        tags: List[str] = None
    ):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.due_date = due_date
        self.completed_at = completed_at
        self.created_at = created_at
        self.updated_at = updated_at
        self.tags = tags or []
```

### In-Memory Storage Structure

```python
from typing import Dict, List

# In-memory storage using Python dictionaries
todos_storage: Dict[str, Todo] = {}
```

## Phase II: Full-Stack Web App Data Models

### SQLModel Database Models

```python
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
import uuid
from enum import Enum

class TodoStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"

class TodoPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class User(SQLModel, table=True):
    __tablename__ = "users"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(unique=True, nullable=False, max_length=255)
    name: str = Field(nullable=False, max_length=255)
    password_hash: str = Field(nullable=False, max_length=255)
    role: str = Field(default="user", max_length=50)
    created_at: datetime = Field(default=datetime.now())
    updated_at: datetime = Field(default=datetime.now())
    last_login_at: Optional[datetime] = Field(default=None)
    
    # Relationship
    todos: List["Todo"] = Relationship(back_populates="user")

class TodoTagLink(SQLModel, table=True):
    __tablename__ = "todo_tags"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    todo_id: uuid.UUID = Field(foreign_key="todo.id", ondelete="CASCADE")
    tag_name: str = Field(max_length=50, nullable=False)
    created_at: datetime = Field(default=datetime.now())

class Todo(SQLModel, table=True):
    __tablename__ = "todos"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(max_length=255, nullable=False)
    description: Optional[str] = Field(default=None)
    status: TodoStatus = Field(default=TodoStatus.PENDING)
    priority: TodoPriority = Field(default=TodoPriority.MEDIUM)
    due_date: Optional[datetime] = Field(default=None)
    completed_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default=datetime.now())
    updated_at: datetime = Field(default=datetime.now())
    user_id: uuid.UUID = Field(foreign_key="user.id")
    metadata: Optional[dict] = Field(default=None)  # JSON field
    
    # Relationships
    user: User = Relationship(back_populates="todos")
    tags: List[TodoTagLink] = Relationship()
```

### Pydantic Request/Response Models

```python
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID

# Request models
class TodoCreateRequest(BaseModel):
    title: str
    description: Optional[str] = None
    priority: TodoPriority = TodoPriority.MEDIUM
    due_date: Optional[datetime] = None
    tags: Optional[List[str]] = []

class TodoUpdateRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[TodoPriority] = None
    due_date: Optional[datetime] = None
    status: Optional[TodoStatus] = None
    tags: Optional[List[str]] = None

class UserCreateRequest(BaseModel):
    email: str
    name: str
    password: str

class UserLoginRequest(BaseModel):
    email: str
    password: str

# Response models
class TodoResponse(BaseModel):
    id: UUID
    title: str
    description: Optional[str]
    status: TodoStatus
    priority: TodoPriority
    due_date: Optional[datetime]
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    user_id: UUID
    tags: List[str]

class UserResponse(BaseModel):
    id: UUID
    email: str
    name: str
    role: str
    created_at: datetime
    updated_at: datetime
    last_login_at: Optional[datetime]

class TodoListResponse(BaseModel):
    items: List[TodoResponse]
    pagination: dict
```

## Phase III: AI Todo Chatbot Data Models

### AI-Specific Database Models

```python
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
import uuid
from enum import Enum

class AIInteractionType(str, Enum):
    COMMAND = "command"
    SUGGESTION = "suggestion"
    CORRECTION = "correction"
    FEEDBACK = "feedback"

class AITodoSuggestionType(str, Enum):
    PRIORITY = "priority"
    CATEGORY = "category"
    DUE_DATE = "due_date"
    TAG = "tag"

class AIInteraction(SQLModel, table=True):
    __tablename__ = "ai_interactions"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    interaction_type: AIInteractionType
    input_text: str
    processed_command: Optional[dict] = Field(default=None)  # JSON
    response_text: str
    confidence_score: Optional[float] = Field(default=None)
    created_at: datetime = Field(default=datetime.now())
    
    # Relationships
    user: "User" = Relationship()

class AITodoSuggestion(SQLModel, table=True):
    __tablename__ = "ai_todo_suggestions"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    todo_id: uuid.UUID = Field(foreign_key="todo.id")
    suggestion_type: AITodoSuggestionType
    suggested_value: str
    confidence_score: float
    applied: bool = Field(default=False)
    created_at: datetime = Field(default=datetime.now())
    
    # Relationships
    todo: "Todo" = Relationship()
```

### AI Processing Models

```python
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID

class AICommandParseResult(BaseModel):
    action: str  # create, update, complete, delete, search
    parameters: Dict[str, Any]
    confidence: float
    explanation: str

class AIResponse(BaseModel):
    action: str
    todo: Optional[Dict[str, Any]]
    message: str
    suggestions: Optional[List[Dict[str, Any]]]

class AITodoSuggestionRequest(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    user_context: Optional[Dict[str, Any]] = None

class AIVoiceCommandRequest(BaseModel):
    audio_data: str  # base64 encoded
    language: str = "en"  # "en" for English, "ur" for Urdu
```

## Phase IV: Local Kubernetes Deployment Data Models

### No additional data models needed for this phase

This phase focuses on deployment and orchestration rather than data model changes.

## Phase V: Cloud-Native Event-Driven System Data Models

### Event Sourcing Models

```python
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
import uuid
from enum import Enum

class EventType(str, Enum):
    TODO_CREATED = "todo.created"
    TODO_UPDATED = "todo.updated"
    TODO_COMPLETED = "todo.completed"
    TODO_DELETED = "todo.deleted"
    TODO_REOPENED = "todo.reopened"

class Event(SQLModel, table=True):
    __tablename__ = "events"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    event_type: str  # EventType enum value
    payload: dict = Field(default=None)  # JSON payload
    user_id: Optional[uuid.UUID] = Field(default=None, foreign_key="user.id")
    source_service: str
    timestamp: datetime = Field(default=datetime.now())
    correlation_id: Optional[uuid.UUID] = Field(default=None)
    causation_id: Optional[uuid.UUID] = Field(default=None)
    
    # Relationships
    user: Optional["User"] = Relationship()
```

### CQRS Read Models

```python
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid
from enum import Enum

class TodoStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"

class TodoPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class TodoReadModel(SQLModel, table=True):
    __tablename__ = "todo_read_models"
    
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str
    description: Optional[str]
    status: TodoStatus
    priority: TodoPriority
    due_date: Optional[datetime]
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    user_id: uuid.UUID
    tags: Optional[str] = Field(default=None)  # JSON string
    version: int = Field(default=0)  # For optimistic locking
```

## Validation Rules

### Todo Entity Validation

1. **Title**: Required, 1-255 characters
2. **Description**: Optional, 0-1000 characters
3. **Priority**: Required, one of ["low", "medium", "high", "urgent"]
4. **Due Date**: Optional, must be in the future
5. **Tags**: Optional, max 10 tags, 20 chars each
6. **Status**: One of ["pending", "in-progress", "completed"]

### User Entity Validation

1. **Email**: Required, valid email format, unique
2. **Name**: Required, 2-50 characters
3. **Password**: Required, minimum 8 characters with complexity
4. **Role**: Default "user", can be "admin"

### Event Entity Validation

1. **Event Type**: Required, one of defined event types
2. **Payload**: Required, valid JSON
3. **Timestamp**: Auto-generated
4. **Source Service**: Required, identifies the service that generated the event

## State Transitions

### Todo Status Transitions

```
PENDING → IN_PROGRESS → COMPLETED
    ↓           ↓           ↑
COMPLETED ← IN_PROGRESS ← PENDING
```

Additional transitions:
- COMPLETED → PENDING (reopening)
- IN_PROGRESS → PENDING (reverting)

### Event State Transitions

Each event represents a state change in the system:
- TODO_CREATED → Initial state of a todo
- TODO_UPDATED → Changes to todo properties
- TODO_COMPLETED → Todo marked as completed
- TODO_REOPENED → Completed todo marked as pending again
- TODO_DELETED → Todo removed from system

## Indexing Strategy

### Primary Indexes
- All primary keys are automatically indexed
- Foreign key columns are indexed for join performance

### Query-Optimized Indexes
- User-specific queries: `idx_todos_user_id`
- Status filtering: `idx_todos_status`
- Priority sorting: `idx_todos_priority`
- Date-based queries: `idx_todos_due_date`
- Chronological sorting: `idx_todos_created_at`, `idx_todos_updated_at`

### Search Indexes
- Full-text search: GIN index on title + description for search operations
- Tag-based search: `idx_todo_tags_tag_name`

## Migration Path

### From Phase I to Phase II
- In-memory storage → Persistent database (Neon PostgreSQL)
- Simple Python objects → SQLModel database models
- No authentication → JWT-based auth
- Procedural code → REST API architecture

### From Phase II to Phase III
- Basic database → Extended with AI-specific tables
- Manual API calls → AI-processed commands
- Single language → Multi-language support
- Direct API calls → NLP-processed commands

### From Phase III to Phase IV
- Single deployment → Microservices in containers
- Direct database access → Service mesh communication
- No orchestration → Kubernetes orchestration
- Monolithic deployment → Helm-managed deployments

### From Phase IV to Phase V
- Synchronous APIs → Event-driven architecture
- Direct service calls → Message-based communication
- Simple scaling → Intelligent autoscaling
- Basic monitoring → Comprehensive observability