"""
Command Service - Write operations with event sourcing.
Publishes events via Dapr Pub/Sub to Redpanda.
"""
from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID, uuid4
import httpx
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Todo Command Service",
    description="Write operations with event sourcing",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dapr configuration
DAPR_HTTP_PORT = os.getenv("DAPR_HTTP_PORT", "3500")
DAPR_PUBSUB_NAME = "pubsub"
TASK_EVENTS_TOPIC = "task-events"


# Request/Response Models
class CreateTaskRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=500)
    description: Optional[str] = None
    priority: Optional[str] = Field(None, pattern="^(low|medium|high|urgent)$")
    due_date: Optional[datetime] = None
    tags: List[str] = Field(default_factory=list)
    recurring_pattern: Optional[dict] = None


class UpdateTaskRequest(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=500)
    description: Optional[str] = None
    priority: Optional[str] = Field(None, pattern="^(low|medium|high|urgent)$")
    due_date: Optional[datetime] = None
    status: Optional[str] = Field(None, pattern="^(pending|in_progress|completed|cancelled)$")


class TaskResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: Optional[str]
    status: str
    priority: Optional[str]
    due_date: Optional[datetime]
    tags: List[str]
    created_at: datetime
    updated_at: datetime


# Event Publishing
async def publish_event(event_type: str, event_data: dict, user_id: UUID):
    """Publish event to Dapr Pub/Sub (Redpanda)."""
    event = {
        "event_id": str(uuid4()),
        "event_type": event_type,
        "event_version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": str(user_id),
        "correlation_id": str(uuid4()),
        "data": event_data,
        "metadata": {
            "source_service": "command-service"
        }
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"http://localhost:{DAPR_HTTP_PORT}/v1.0/publish/{DAPR_PUBSUB_NAME}/{TASK_EVENTS_TOPIC}",
                json=event,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            logger.info(f"Published event: {event_type} for user {user_id}")
    except Exception as e:
        logger.error(f"Failed to publish event: {e}")
        raise HTTPException(status_code=500, detail="Failed to publish event")


# JWT Authentication (simplified - use proper JWT validation in production)
async def get_current_user(authorization: str = Header(None)) -> UUID:
    """Extract user ID from JWT token."""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid authorization header")

    # In production, validate JWT and extract user_id
    # For demo, return a mock user ID
    return UUID("550e8400-e29b-41d4-a716-446655440000")


# Endpoints
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "command-service"}


@app.post("/api/v1/tasks", response_model=TaskResponse, status_code=201)
async def create_task(
    request: CreateTaskRequest,
    user_id: UUID = Depends(get_current_user)
):
    """Create a new task and publish task.created event."""
    task_id = uuid4()
    now = datetime.utcnow()

    # Publish task.created event
    event_data = {
        "task_id": str(task_id),
        "user_id": str(user_id),
        "title": request.title,
        "description": request.description,
        "status": "pending",
        "priority": request.priority,
        "due_date": request.due_date.isoformat() if request.due_date else None,
        "tags": request.tags,
        "recurring_pattern": request.recurring_pattern,
        "created_at": now.isoformat()
    }

    await publish_event("task.created", event_data, user_id)

    # Return response (Query Service will handle read model)
    return TaskResponse(
        id=task_id,
        user_id=user_id,
        title=request.title,
        description=request.description,
        status="pending",
        priority=request.priority,
        due_date=request.due_date,
        tags=request.tags,
        created_at=now,
        updated_at=now
    )


@app.put("/api/v1/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: UUID,
    request: UpdateTaskRequest,
    user_id: UUID = Depends(get_current_user)
):
    """Update a task and publish task.updated event."""
    now = datetime.utcnow()

    # Build changes list
    changes = []
    if request.title is not None:
        changes.append({"field": "title", "new_value": request.title})
    if request.description is not None:
        changes.append({"field": "description", "new_value": request.description})
    if request.priority is not None:
        changes.append({"field": "priority", "new_value": request.priority})
    if request.due_date is not None:
        changes.append({"field": "due_date", "new_value": request.due_date.isoformat()})
    if request.status is not None:
        changes.append({"field": "status", "new_value": request.status})

    # Publish task.updated event
    event_data = {
        "task_id": str(task_id),
        "user_id": str(user_id),
        "changes": changes,
        "updated_at": now.isoformat()
    }

    await publish_event("task.updated", event_data, user_id)

    # If status changed to completed, publish task.completed event
    if request.status == "completed":
        completed_event_data = {
            "task_id": str(task_id),
            "user_id": str(user_id),
            "completed_at": now.isoformat()
        }
        await publish_event("task.completed", completed_event_data, user_id)

    return TaskResponse(
        id=task_id,
        user_id=user_id,
        title=request.title or "Task",
        description=request.description,
        status=request.status or "pending",
        priority=request.priority,
        due_date=request.due_date,
        tags=[],
        created_at=now,
        updated_at=now
    )


@app.delete("/api/v1/tasks/{task_id}", status_code=204)
async def delete_task(
    task_id: UUID,
    user_id: UUID = Depends(get_current_user)
):
    """Delete a task and publish task.deleted event."""
    now = datetime.utcnow()

    # Publish task.deleted event
    event_data = {
        "task_id": str(task_id),
        "user_id": str(user_id),
        "deleted_at": now.isoformat(),
        "soft_delete": True
    }

    await publish_event("task.deleted", event_data, user_id)

    return None


@app.post("/api/v1/tasks/{task_id}/tags")
async def add_tags_to_task(
    task_id: UUID,
    tags: List[str],
    user_id: UUID = Depends(get_current_user)
):
    """Add tags to a task and publish task.tags.updated event."""
    now = datetime.utcnow()

    # Publish task.tags.updated event
    event_data = {
        "task_id": str(task_id),
        "user_id": str(user_id),
        "added_tags": tags,
        "removed_tags": [],
        "current_tags": tags,
        "updated_at": now.isoformat()
    }

    await publish_event("task.tags.updated", event_data, user_id)

    return {"message": "Tags added successfully"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
