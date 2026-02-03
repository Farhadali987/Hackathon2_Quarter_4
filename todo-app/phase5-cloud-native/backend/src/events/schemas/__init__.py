"""Event schemas package."""

from .base_event import BaseEvent
from .task_events import (
    TaskCreatedEvent,
    TaskUpdatedEvent,
    TaskDeletedEvent,
    TaskCompletedEvent,
    TaskPriorityChangedEvent,
    TaskTagsUpdatedEvent,
    TaskRecurringScheduledEvent,
    TaskRecurringGeneratedEvent,
)
from .reminder_events import (
    ReminderScheduledEvent,
    ReminderDueEvent,
    ReminderCancelledEvent,
    ReminderSnoozedEvent,
)

__all__ = [
    "BaseEvent",
    "TaskCreatedEvent",
    "TaskUpdatedEvent",
    "TaskDeletedEvent",
    "TaskCompletedEvent",
    "TaskPriorityChangedEvent",
    "TaskTagsUpdatedEvent",
    "TaskRecurringScheduledEvent",
    "TaskRecurringGeneratedEvent",
    "ReminderScheduledEvent",
    "ReminderDueEvent",
    "ReminderCancelledEvent",
    "ReminderSnoozedEvent",
]
