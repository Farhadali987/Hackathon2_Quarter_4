"""
Event models for the Todo Application Phase V
Implements event sourcing and CQRS patterns with Dapr and Kafka
"""

from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime
from enum import Enum
import uuid


class EventType(str, Enum):
    TODO_CREATED = "todo.created"
    TODO_UPDATED = "todo.updated"
    TODO_DELETED = "todo.deleted"
    TODO_COMPLETED = "todo.completed"
    TODO_REOPENED = "todo.reopened"


class Event(BaseModel):
    """Base event model"""
    id: str
    type: EventType
    source: str
    subject: Optional[str] = None
    data: Optional[Dict[str, Any]] = None
    datacontenttype: Optional[str] = "application/json"
    dataschema: Optional[str] = None
    cloudeventsversion: str = "1.0"
    time: datetime
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class TodoEvent(Event):
    """Specific event for todo operations"""
    user_id: str
    todo_id: str


class TodoCreatedEvent(TodoEvent):
    """Event representing a todo creation"""
    type: EventType = EventType.TODO_CREATED
    data: Dict[str, Any]


class TodoUpdatedEvent(TodoEvent):
    """Event representing a todo update"""
    type: EventType = EventType.TODO_UPDATED
    data: Dict[str, Any]


class TodoDeletedEvent(TodoEvent):
    """Event representing a todo deletion"""
    type: EventType = EventType.TODO_DELETED


class TodoCompletedEvent(TodoEvent):
    """Event representing a todo completion"""
    type: EventType = EventType.TODO_COMPLETED


class TodoReopenedEvent(TodoEvent):
    """Event representing a todo reopening"""
    type: EventType = EventType.TODO_REOPENED


class Command(BaseModel):
    """Base command model for CQRS pattern"""
    id: str
    type: str
    aggregate_id: str
    data: Dict[str, Any]
    user_id: str
    timestamp: datetime