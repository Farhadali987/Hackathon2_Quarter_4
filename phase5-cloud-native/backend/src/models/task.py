"""
Task model with advanced features for Phase V.
Includes priority, due dates, tags, and recurring patterns.
"""
from datetime import datetime
from typing import Optional, List
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship, JSON, Column
from sqlalchemy import Text
from uuid import UUID, uuid4


class TaskStatus(str, Enum):
    """Task status enumeration."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TaskPriority(str, Enum):
    """Task priority enumeration."""
    NONE = "none"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class RecurringFrequency(str, Enum):
    """Recurring task frequency."""
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    CUSTOM = "custom"


class RecurringPattern(SQLModel):
    """Recurring pattern configuration (stored as JSON)."""
    frequency: RecurringFrequency
    interval: int = 1  # Every N days/weeks/months
    days_of_week: Optional[List[int]] = None  # [0-6] for weekly
    day_of_month: Optional[int] = None  # [1-31] for monthly
    start_date: datetime
    end_date: Optional[datetime] = None
    timezone: str = "UTC"


class Task(SQLModel, table=True):
    """
    Task model with event sourcing support.
    This is the write model - events are the source of truth.
    """
    __tablename__ = "tasks"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(index=True, nullable=False)
    title: str = Field(max_length=500, nullable=False)
    description: Optional[str] = Field(sa_column=Column(Text), default=None)
    status: TaskStatus = Field(default=TaskStatus.PENDING, index=True)

    # Phase V: New fields
    priority: Optional[TaskPriority] = Field(default=None, index=True)
    due_date: Optional[datetime] = Field(default=None, index=True)
    recurring_pattern: Optional[RecurringPattern] = Field(
        default=None,
        sa_column=Column(JSON)
    )
    parent_recurring_id: Optional[UUID] = Field(default=None, index=True)

    # Timestamps
    completed_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    tags: List["TaskTag"] = Relationship(back_populates="task")
    reminders: List["Reminder"] = Relationship(back_populates="task")


class TaskRead(SQLModel, table=True):
    """
    Optimized read model for queries (CQRS pattern).
    Updated via event subscriptions from Command Service.
    """
    __tablename__ = "tasks_read"

    id: UUID = Field(primary_key=True)
    user_id: UUID = Field(index=True, nullable=False)
    title: str = Field(max_length=500, nullable=False)
    description: Optional[str] = Field(sa_column=Column(Text), default=None)
    status: TaskStatus = Field(index=True)

    # Phase V: Advanced features
    priority: Optional[TaskPriority] = Field(default=None, index=True)
    due_date: Optional[datetime] = Field(default=None, index=True)
    tags: List[str] = Field(default=[], sa_column=Column(JSON))  # Denormalized for fast queries
    recurring_pattern: Optional[dict] = Field(default=None, sa_column=Column(JSON))
    parent_recurring_id: Optional[UUID] = Field(default=None, index=True)

    # Computed fields
    is_overdue: bool = Field(default=False)

    # Timestamps
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    # Full-text search vector (PostgreSQL specific)
    # search_vector: Optional[str] = Field(sa_column=Column(TSVECTOR))


class Tag(SQLModel, table=True):
    """Tag model for task organization."""
    __tablename__ = "tags"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(index=True, nullable=False)
    name: str = Field(max_length=50, nullable=False)
    color: str = Field(max_length=7, default="#3B82F6")  # Hex color
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    task_tags: List["TaskTag"] = Relationship(back_populates="tag")


class TaskTag(SQLModel, table=True):
    """Junction table for many-to-many task-tag relationship."""
    __tablename__ = "task_tags"

    task_id: UUID = Field(foreign_key="tasks.id", primary_key=True)
    tag_id: UUID = Field(foreign_key="tags.id", primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    task: Task = Relationship(back_populates="tags")
    tag: Tag = Relationship(back_populates="task_tags")


class Reminder(SQLModel, table=True):
    """Reminder model for due date notifications."""
    __tablename__ = "reminders"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    task_id: UUID = Field(foreign_key="tasks.id", index=True, nullable=False)
    user_id: UUID = Field(index=True, nullable=False)
    remind_at: datetime = Field(index=True, nullable=False)
    status: str = Field(default="pending", index=True)  # pending, sent, cancelled, snoozed
    snooze_until: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    task: Task = Relationship(back_populates="reminders")


class Event(SQLModel, table=True):
    """
    Event store for event sourcing.
    All state changes are captured as immutable events.
    """
    __tablename__ = "events"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    aggregate_id: UUID = Field(index=True, nullable=False)  # Task ID
    aggregate_type: str = Field(max_length=50, nullable=False)  # "task"
    event_type: str = Field(max_length=100, nullable=False, index=True)  # "task.created"
    event_data: dict = Field(sa_column=Column(JSON), nullable=False)
    metadata: Optional[dict] = Field(sa_column=Column(JSON), default=None)
    version: int = Field(nullable=False)  # Optimistic locking
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    user_id: UUID = Field(index=True, nullable=False)
    correlation_id: Optional[UUID] = None  # For distributed tracing
