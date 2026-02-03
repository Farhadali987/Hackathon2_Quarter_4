"""Base event schema for all events in the system."""

from datetime import datetime
from typing import Any, Dict, Optional
from uuid import UUID, uuid4
from pydantic import BaseModel, Field


class BaseEvent(BaseModel):
    """Base event structure for all domain events."""

    event_id: UUID = Field(default_factory=uuid4, description="Unique event identifier")
    event_type: str = Field(..., description="Type of event (e.g., 'task.created')")
    event_version: str = Field(default="1.0.0", description="Event schema version")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Event timestamp")
    correlation_id: Optional[UUID] = Field(default=None, description="Correlation ID for tracing")
    user_id: UUID = Field(..., description="User who triggered the event")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    data: Dict[str, Any] = Field(..., description="Event payload")

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            UUID: lambda v: str(v),
        }
        schema_extra = {
            "example": {
                "event_id": "123e4567-e89b-12d3-a456-426614174000",
                "event_type": "task.created",
                "event_version": "1.0.0",
                "timestamp": "2024-01-01T12:00:00Z",
                "user_id": "123e4567-e89b-12d3-a456-426614174001",
                "data": {"task_id": "123e4567-e89b-12d3-a456-426614174002"},
            }
        }
