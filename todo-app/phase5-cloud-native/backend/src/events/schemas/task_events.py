"""Task-related event schemas."""

from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import Field
from .base_event import BaseEvent


class TaskCreatedEvent(BaseEvent):
    """Event emitted when a task is created."""
    
    event_type: str = Field(default="task.created", const=True)
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])
    
    @property
    def title(self) -> str:
        return self.data["title"]


class TaskUpdatedEvent(BaseEvent):
    """Event emitted when a task is updated."""
    
    event_type: str = Field(default="task.updated", const=True)
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])
    
    @property
    def changes(self) -> Dict[str, Any]:
        return self.data.get("changes", {})


class TaskDeletedEvent(BaseEvent):
    """Event emitted when a task is deleted."""
    
    event_type: str = Field(default="task.deleted", const=True)
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])


class TaskCompletedEvent(BaseEvent):
    """Event emitted when a task is marked as completed."""
    
    event_type: str = Field(default="task.completed", const=True)
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])
    
    @property
    def completed_at(self) -> datetime:
        return datetime.fromisoformat(self.data["completed_at"])


class TaskPriorityChangedEvent(BaseEvent):
    """Event emitted when a task's priority is changed."""
    
    event_type: str = Field(default="task.priority.changed", const=True)
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])
    
    @property
    def old_priority(self) -> Optional[str]:
        return self.data.get("old_priority")
    
    @property
    def new_priority(self) -> str:
        return self.data["new_priority"]


class TaskTagsUpdatedEvent(BaseEvent):
    """Event emitted when a task's tags are updated."""
    
    event_type: str = Field(default="task.tags.updated", const=True)
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])
    
    @property
    def added_tags(self) -> List[str]:
        return self.data.get("added_tags", [])
    
    @property
    def removed_tags(self) -> List[str]:
        return self.data.get("removed_tags", [])
    
    @property
    def current_tags(self) -> List[str]:
        return self.data.get("current_tags", [])


class TaskRecurringScheduledEvent(BaseEvent):
    """Event emitted when a recurring task is scheduled."""
    
    event_type: str = Field(default="task.recurring.scheduled", const=True)
    
    @property
    def task_id(self) -> UUID:
        return UUID(self.data["task_id"])
    
    @property
    def recurring_pattern(self) -> Dict[str, Any]:
        return self.data["recurring_pattern"]
    
    @property
    def next_occurrence(self) -> datetime:
        return datetime.fromisoformat(self.data["next_occurrence"])


class TaskRecurringGeneratedEvent(BaseEvent):
    """Event emitted when a new instance of a recurring task is generated."""
    
    event_type: str = Field(default="task.recurring.generated", const=True)
    
    @property
    def parent_task_id(self) -> UUID:
        return UUID(self.data["parent_task_id"])
    
    @property
    def new_task_id(self) -> UUID:
        return UUID(self.data["new_task_id"])
    
    @property
    def occurrence_date(self) -> datetime:
        return datetime.fromisoformat(self.data["occurrence_date"])
