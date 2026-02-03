"""
Models package for Phase V
Exports all model classes
"""

from .user import (
    User, UserCreate, UserRead
)
from .task import (
    Task, TaskCreate, TaskUpdate, TaskRead, TaskSearchQuery,
    TaskStatus, TaskPriority, RecurrencePattern
)
from .reminder import (
    Reminder, ReminderCreate, ReminderUpdate, ReminderRead,
    ReminderType, ReminderStatus
)
from .tag import (
    Tag, TaskTag, TagCreate, TagUpdate, TagRead
)

__all__ = [
    # User models
    "User",
    "UserCreate",
    "UserRead",

    # Task models
    "Task",
    "TaskCreate",
    "TaskUpdate",
    "TaskRead",
    "TaskSearchQuery",
    "TaskStatus",
    "TaskPriority",
    "RecurrencePattern",

    # Reminder models
    "Reminder",
    "ReminderCreate",
    "ReminderUpdate",
    "ReminderRead",
    "ReminderType",
    "ReminderStatus",

    # Tag models
    "Tag",
    "TaskTag",
    "TagCreate",
    "TagUpdate",
    "TagRead",
]
