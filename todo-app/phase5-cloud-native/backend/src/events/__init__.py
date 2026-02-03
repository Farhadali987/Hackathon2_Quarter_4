"""Event schemas and utilities for event-driven architecture."""

from .schemas.base_event import BaseEvent
from .schemas.task_events import (
    TaskCreatedEvent,
    TaskUpdatedEvent,
    TaskDeletedEvent,
    TaskCompletedEvent,
    TaskPriorityChangedEvent,
    TaskTagsUpdatedEvent,
    TaskRecurringScheduledEvent,
    TaskRecurringGeneratedEvent,
)
from .schemas.reminder_events import (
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
