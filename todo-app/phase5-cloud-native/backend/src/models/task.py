"""
Enhanced Task model for Phase V with advanced features
Includes recurring tasks, due dates, priorities, tags, and search capabilities
"""

from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from enum import Enum
import uuid


class TaskStatus(str, Enum):
    """Task status enumeration"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TaskPriority(str, Enum):
    """Task priority enumeration"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class RecurrencePattern(str, Enum):
    """Recurrence pattern enumeration"""
    NONE = "none"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"
    CUSTOM = "custom"


class Task(SQLModel, table=True):
    """
    Enhanced Task model with advanced features
    """
    __tablename__ = "tasks"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)

    # Basic fields
    title: str = Field(max_length=255, index=True)
    description: Optional[str] = Field(default=None, max_length=2000)
    status: TaskStatus = Field(default=TaskStatus.PENDING, index=True)
    priority: TaskPriority = Field(default=TaskPriority.MEDIUM, index=True)

    # Date fields
    due_date: Optional[datetime] = Field(default=None, index=True)
    completed_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Recurring task fields
    is_recurring: bool = Field(default=False, index=True)
    recurrence_pattern: RecurrencePattern = Field(default=RecurrencePattern.NONE)
    recurrence_interval: Optional[int] = Field(default=None)  # e.g., every 2 days
    recurrence_end_date: Optional[datetime] = Field(default=None)
    parent_task_id: Optional[str] = Field(default=None, foreign_key="tasks.id")

    # Search and organization
    tags: Optional[str] = Field(default=None)  # Comma-separated tag IDs
    category: Optional[str] = Field(default=None, max_length=100, index=True)

    # Additional metadata
    estimated_duration: Optional[int] = Field(default=None)  # in minutes
    actual_duration: Optional[int] = Field(default=None)  # in minutes
    notes: Optional[str] = Field(default=None, max_length=5000)

    # Soft delete
    is_deleted: bool = Field(default=False, index=True)
    deleted_at: Optional[datetime] = Field(default=None)

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Complete project documentation",
                "description": "Write comprehensive documentation for the Phase V implementation",
                "status": "pending",
                "priority": "high",
                "due_date": "2024-12-31T23:59:59",
                "is_recurring": False,
                "tags": "documentation,phase5",
                "category": "work"
            }
        }


class TaskCreate(SQLModel):
    """Schema for creating a new task"""
    title: str = Field(max_length=255)
    description: Optional[str] = Field(default=None, max_length=2000)
    status: Optional[TaskStatus] = Field(default=TaskStatus.PENDING)
    priority: Optional[TaskPriority] = Field(default=TaskPriority.MEDIUM)
    due_date: Optional[datetime] = Field(default=None)
    is_recurring: Optional[bool] = Field(default=False)
    recurrence_pattern: Optional[RecurrencePattern] = Field(default=RecurrencePattern.NONE)
    recurrence_interval: Optional[int] = Field(default=None)
    recurrence_end_date: Optional[datetime] = Field(default=None)
    tags: Optional[str] = Field(default=None)
    category: Optional[str] = Field(default=None, max_length=100)
    estimated_duration: Optional[int] = Field(default=None)
    notes: Optional[str] = Field(default=None, max_length=5000)


class TaskUpdate(SQLModel):
    """Schema for updating a task"""
    title: Optional[str] = Field(default=None, max_length=255)
    description: Optional[str] = Field(default=None, max_length=2000)
    status: Optional[TaskStatus] = Field(default=None)
    priority: Optional[TaskPriority] = Field(default=None)
    due_date: Optional[datetime] = Field(default=None)
    is_recurring: Optional[bool] = Field(default=None)
    recurrence_pattern: Optional[RecurrencePattern] = Field(default=None)
    recurrence_interval: Optional[int] = Field(default=None)
    recurrence_end_date: Optional[datetime] = Field(default=None)
    tags: Optional[str] = Field(default=None)
    category: Optional[str] = Field(default=None, max_length=100)
    estimated_duration: Optional[int] = Field(default=None)
    actual_duration: Optional[int] = Field(default=None)
    notes: Optional[str] = Field(default=None, max_length=5000)
    completed_at: Optional[datetime] = Field(default=None)


class TaskRead(SQLModel):
    """Schema for reading a task"""
    id: str
    user_id: str
    title: str
    description: Optional[str]
    status: TaskStatus
    priority: TaskPriority
    due_date: Optional[datetime]
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    is_recurring: bool
    recurrence_pattern: RecurrencePattern
    recurrence_interval: Optional[int]
    recurrence_end_date: Optional[datetime]
    parent_task_id: Optional[str]
    tags: Optional[str]
    category: Optional[str]
    estimated_duration: Optional[int]
    actual_duration: Optional[int]
    notes: Optional[str]
    is_deleted: bool


class TaskSearchQuery(SQLModel):
    """Schema for searching tasks"""
    query: Optional[str] = Field(default=None, description="Search query for title, description, or notes")
    status: Optional[TaskStatus] = Field(default=None)
    priority: Optional[TaskPriority] = Field(default=None)
    category: Optional[str] = Field(default=None)
    tags: Optional[str] = Field(default=None, description="Comma-separated tags")
    due_date_from: Optional[datetime] = Field(default=None)
    due_date_to: Optional[datetime] = Field(default=None)
    is_recurring: Optional[bool] = Field(default=None)
    sort_by: Optional[str] = Field(default="created_at", description="Field to sort by")
    sort_order: Optional[str] = Field(default="desc", description="Sort order: asc or desc")
    limit: Optional[int] = Field(default=50, ge=1, le=100)
    offset: Optional[int] = Field(default=0, ge=0)
