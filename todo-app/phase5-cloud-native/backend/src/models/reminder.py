"""
Reminder model for Phase V
Implements automated reminders for tasks with Dapr cron binding support
"""

from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum
import uuid


class ReminderType(str, Enum):
    """Reminder type enumeration"""
    EMAIL = "email"
    PUSH = "push"
    SMS = "sms"
    IN_APP = "in_app"


class ReminderStatus(str, Enum):
    """Reminder status enumeration"""
    PENDING = "pending"
    SENT = "sent"
    FAILED = "failed"
    CANCELLED = "cancelled"


class Reminder(SQLModel, table=True):
    """
    Reminder model for task notifications
    """
    __tablename__ = "reminders"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    task_id: str = Field(foreign_key="tasks.id", index=True)
    user_id: str = Field(foreign_key="users.id", index=True)

    # Reminder configuration
    reminder_type: ReminderType = Field(default=ReminderType.IN_APP)
    reminder_time: datetime = Field(index=True)
    message: Optional[str] = Field(default=None, max_length=500)

    # Status tracking
    status: ReminderStatus = Field(default=ReminderStatus.PENDING, index=True)
    sent_at: Optional[datetime] = Field(default=None)
    failed_reason: Optional[str] = Field(default=None, max_length=500)

    # Recurring reminders
    is_recurring: bool = Field(default=False)
    recurrence_pattern: Optional[str] = Field(default=None)  # cron expression
    next_reminder_time: Optional[datetime] = Field(default=None)

    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Soft delete
    is_deleted: bool = Field(default=False, index=True)
    deleted_at: Optional[datetime] = Field(default=None)

    class Config:
        json_schema_extra = {
            "example": {
                "task_id": "123e4567-e89b-12d3-a456-426614174000",
                "reminder_type": "email",
                "reminder_time": "2024-12-31T09:00:00",
                "message": "Don't forget to complete your task!",
                "is_recurring": False
            }
        }


class ReminderCreate(SQLModel):
    """Schema for creating a new reminder"""
    task_id: str
    reminder_type: ReminderType = Field(default=ReminderType.IN_APP)
    reminder_time: datetime
    message: Optional[str] = Field(default=None, max_length=500)
    is_recurring: Optional[bool] = Field(default=False)
    recurrence_pattern: Optional[str] = Field(default=None)


class ReminderUpdate(SQLModel):
    """Schema for updating a reminder"""
    reminder_type: Optional[ReminderType] = Field(default=None)
    reminder_time: Optional[datetime] = Field(default=None)
    message: Optional[str] = Field(default=None, max_length=500)
    status: Optional[ReminderStatus] = Field(default=None)
    is_recurring: Optional[bool] = Field(default=None)
    recurrence_pattern: Optional[str] = Field(default=None)


class ReminderRead(SQLModel):
    """Schema for reading a reminder"""
    id: str
    task_id: str
    user_id: str
    reminder_type: ReminderType
    reminder_time: datetime
    message: Optional[str]
    status: ReminderStatus
    sent_at: Optional[datetime]
    failed_reason: Optional[str]
    is_recurring: bool
    recurrence_pattern: Optional[str]
    next_reminder_time: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    is_deleted: bool
