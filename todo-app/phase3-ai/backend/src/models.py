"""
Database models for Phase III with AI integration
Extending the models with AI-specific components
"""

from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, TYPE_CHECKING
from enum import Enum
import uuid

if TYPE_CHECKING:
    from .models import Todo

# Re-define enums and base models to avoid import issues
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
    """
    User model representing application users
    """
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(unique=True, nullable=False, max_length=255)
    name: str = Field(nullable=False, max_length=255)
    password_hash: str = Field(nullable=False, max_length=255)
    role: str = Field(default="user", max_length=50)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_login_at: Optional[datetime] = Field(default=None)
    
    # Relationship to todos
    todos: list["Todo"] = Relationship(back_populates="user")
    # Relationship to AI interactions
    ai_interactions: list["AIInteraction"] = Relationship(back_populates="user")
    ai_suggestions: list["AITodoSuggestion"] = Relationship(back_populates="user")


class TodoTagLink(SQLModel, table=True):
    """
    Junction table for many-to-many relationship between Todo and tags
    """
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    todo_id: uuid.UUID = Field(foreign_key="todo.id", nullable=False)
    tag_name: str = Field(nullable=False, max_length=50)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Todo(SQLModel, table=True):
    """
    Todo model representing individual todo items
    """
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(nullable=False, max_length=255)
    description: Optional[str] = Field(default=None)
    status: TodoStatus = Field(default=TodoStatus.PENDING)
    priority: TodoPriority = Field(default=TodoPriority.MEDIUM)
    due_date: Optional[datetime] = Field(default=None)
    completed_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    # metadata field to store additional properties as JSON
    metadata: Optional[dict] = Field(default=None, sa_column_kwargs={"server_default": "'{}'"})

    # Relationship to user
    user: User = Relationship(back_populates="todos")
    
    # Relationship to tags (using the junction table)
    tags: list[TodoTagLink] = Relationship(back_populates="todo")
    # Relationship to AI suggestions
    ai_suggestions: list["AITodoSuggestion"] = Relationship(back_populates="todo")


# AI-specific models
class AIInteraction(SQLModel, table=True):
    """
    Model to track AI interactions for analytics and improvement
    """
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    interaction_type: str = Field(max_length=50, nullable=False)  # "voice", "text", "command", etc.
    input_text: str = Field(nullable=False)  # The original input
    processed_command: Optional[str] = Field(default=None)  # JSON string of processed command
    response: Optional[str] = Field(default=None)  # The response generated
    confidence: Optional[float] = Field(default=None)  # Confidence score of the AI
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to user
    user: User = Relationship(back_populates="ai_interactions")


class AITodoSuggestion(SQLModel, table=True):
    """
    Model to track AI-generated suggestions for todos
    """
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    todo_id: Optional[uuid.UUID] = Field(foreign_key="todo.id", default=None)  # Optional - could be for new todo
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    suggestion_type: str = Field(max_length=50, nullable=False)  # "priority", "time", "category", etc.
    suggested_value: str = Field(nullable=False)
    confidence: float = Field(nullable=False)
    rationale: Optional[str] = Field(default=None)
    applied: bool = Field(default=False)  # Whether the user applied this suggestion
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    user: User = Relationship(back_populates="ai_suggestions")
    todo: Optional[Todo] = Relationship(back_populates="ai_suggestions")