"""Reminder-related event schemas."""

from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import Field
from .base_event import BaseEvent


class ReminderScheduledEvent(BaseEvent):
    """Event emitted when a reminder is scheduled."""
    
    event_type: str = Field(default="reminder.scheduled", const=True)
    
    @property
    def reminder_id(self) -> UUID:
        return UUID(self.data["reminder_id"])
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])
    
    @property
    def remind_at(self) -> datetime:
        return datetime.fromisoformat(self.data["remind_at"])


class ReminderDueEvent(BaseEvent):
    """Event emitted when a reminder is due."""
    
    event_type: str = Field(default="reminder.due", const=True)
    
    @property
    def reminder_id(self) -> UUID:
        return UUID(self.data["reminder_id"])
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])
    
    @property
    def task_title(self) -> str:
        return self.data["task_title"]


class ReminderCancelledEvent(BaseEvent):
    """Event emitted when a reminder is cancelled."""
    
    event_type: str = Field(default="reminder.cancelled", const=True)
    
    @property
    def reminder_id(self) -> UUID:
        return UUID(self.data["reminder_id"])
    
    @property
    def reason(self) -> Optional[str]:
        return self.data.get("reason")


class ReminderSnoozedEvent(BaseEvent):
    """Event emitted when a reminder is snoozed."""
    
    event_type: str = Field(default="reminder.snoozed", const=True)
    
    @property
    def reminder_id(self) -> UUID:
        return UUID(self.data["reminder_id"])
    
    @property
    def snooze_until(self) -> datetime:
        return datetime.fromisoformat(self.data["snooze_until"])
