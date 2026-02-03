"""
Database models for the Todo Application - Phase II
Using SQLModel as specified in the project requirements
"""

from __future__ import annotations
from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy import JSON
from sqlalchemy.orm import Mapped
from sqlalchemy.dialects.postgresql import UUID as PostgreSQL_UUID
from datetime import datetime
from typing import Optional, TYPE_CHECKING, List
from enum import Enum
import uuid

if TYPE_CHECKING:
    from .models import User, Todo, Project


# Define enums for status and priority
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
    __tablename__ = "users"  # Explicitly define table name
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        sa_type=PostgreSQL_UUID(as_uuid=True)
    )
    email: str = Field(unique=True, nullable=False, max_length=255)
    name: str = Field(nullable=False, max_length=255)
    password_hash: str = Field(nullable=False, max_length=255)
    role: str = Field(default="user", max_length=50)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_login_at: Optional[datetime] = Field(default=None)

    # Note: Relationship to todos removed to avoid SQLModel compatibility issues
    # The foreign key relationship from Todo to User is sufficient for queries


class Project(SQLModel, table=True):
    """
    Project model representing collections of related tasks
    """
    __tablename__ = "projects"  # Explicitly define table name
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(nullable=False, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    status: str = Field(default="active", max_length=20)  # active, completed, cancelled
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    start_date: Optional[datetime] = Field(default=None)
    end_date: Optional[datetime] = Field(default=None)
    owner_id: uuid.UUID = Field(foreign_key="users.id", nullable=False)
    parent_project_id: Optional[uuid.UUID] = Field(foreign_key="projects.id", default=None)

    # Note: Relationships removed to avoid SQLModel compatibility issues
    # Use foreign keys (owner_id, parent_project_id) for queries


class TodoTagLink(SQLModel, table=True):
    """
    Junction table for many-to-many relationship between Todo and tags
    """
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    todo_id: uuid.UUID = Field(foreign_key="todos.id", nullable=False)  # Fixed: referencing the Todo table with correct table name
    tag_name: str = Field(nullable=False, max_length=50)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Todo(SQLModel, table=True):
    """
    Todo model representing individual todo items
    """
    __tablename__ = "todos"  # Explicitly define table name
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(nullable=False, max_length=255)
    description: Optional[str] = Field(default=None)
    status: TodoStatus = Field(default=TodoStatus.PENDING)
    priority: TodoPriority = Field(default=TodoPriority.MEDIUM)
    due_date: Optional[datetime] = Field(default=None)
    completed_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    user_id: uuid.UUID = Field(foreign_key="users.id", nullable=False)
    project_id: Optional[uuid.UUID] = Field(foreign_key="projects.id", default=None)
    # extra_data field to store additional properties as JSON
    extra_data: Optional[dict] = Field(default=None, sa_column=Column(JSON))

    # Note: Relationships removed to avoid SQLModel compatibility issues
    # Use foreign keys (user_id, project_id) for queries