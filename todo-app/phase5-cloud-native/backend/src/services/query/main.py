"""
Query Service - Read operations with CQRS pattern.
Subscribes to events via Dapr and updates read models.
"""
from fastapi import FastAPI, HTTPException, Depends, Header, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID
import httpx
import os
import logging
import asyncio
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Todo Query Service",
    description="Read operations with CQRS pattern",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dapr configuration
DAPR_HTTP_PORT = os.getenv("DAPR_HTTP_PORT", "3500")

# WebSocket connection manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"WebSocket connected. Total connections: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        logger.info(f"WebSocket disconnected. Total connections: {len(self.active_connections)}")

    async def broadcast(self, message: dict):
        """Broadcast message to all connected clients."""
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Error broadcasting to WebSocket: {e}")

manager = ConnectionManager()


# Response Models
class TaskResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: Optional[str]
    status: str
    priority: Optional[str]
    due_date: Optional[datetime]
    tags: List[str]
    is_overdue: bool
    created_at: datetime
    updated_at: datetime


# In-memory read model (replace with PostgreSQL in production)
tasks_db = {}


# JWT Authentication
async def get_current_user(authorization: str = Header(None)) -> UUID:
    """Extract user ID from JWT token."""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid authorization header")
    return UUID("550e8400-e29b-41d4-a716-446655440000")


# Dapr Subscription Endpoint
@app.get("/dapr/subscribe")
async def subscribe():
    """Dapr subscription endpoint."""
    return [
        {
            "pubsubname": "pubsub",
            "topic": "task-events",
            "route": "/events/task"
        }
    ]


# Event Handlers
@app.post("/events/task")
async def handle_task_event(event: dict):
    """Handle task events from Dapr Pub/Sub."""
    try:
        event_type = event.get("event_type")
        event_data = event.get("data", {})

        logger.info(f"Received event: {event_type}")

        if event_type == "task.created":
            await handle_task_created(event_data)
        elif event_type == "task.updated":
            await handle_task_updated(event_data)
        elif event_type == "task.deleted":
            await handle_task_deleted(event_data)
        elif event_type == "task.completed":
            await handle_task_completed(event_data)
        elif event_type == "task.tags.updated":
            await handle_task_tags_updated(event_data)

        # Broadcast event to WebSocket clients
        await manager.broadcast({
            "type": "event",
            "event_type": event_type,
            "data": event_data
        })

        return {"status": "SUCCESS"}
    except Exception as e:
        logger.error(f"Error handling event: {e}")
        return {"status": "RETRY"}


async def handle_task_created(data: dict):
    """Handle task.created event."""
    task_id = data["task_id"]
    tasks_db[task_id] = {
        "id": task_id,
        "user_id": data["user_id"],
        "title": data["title"],
        "description": data.get("description"),
        "status": data["status"],
        "priority": data.get("priority"),
        "due_date": data.get("due_date"),
        "tags": data.get("tags", []),
        "is_overdue": False,
        "created_at": data["created_at"],
        "updated_at": data["created_at"]
    }
    logger.info(f"Task created in read model: {task_id}")


async def handle_task_updated(data: dict):
    """Handle task.updated event."""
    task_id = data["task_id"]
    if task_id in tasks_db:
        for change in data.get("changes", []):
            field = change["field"]
            new_value = change["new_value"]
            tasks_db[task_id][field] = new_value
        tasks_db[task_id]["updated_at"] = data["updated_at"]
        logger.info(f"Task updated in read model: {task_id}")


async def handle_task_deleted(data: dict):
    """Handle task.deleted event."""
    task_id = data["task_id"]
    if task_id in tasks_db:
        del tasks_db[task_id]
        logger.info(f"Task deleted from read model: {task_id}")


async def handle_task_completed(data: dict):
    """Handle task.completed event."""
    task_id = data["task_id"]
    if task_id in tasks_db:
        tasks_db[task_id]["status"] = "completed"
        tasks_db[task_id]["completed_at"] = data["completed_at"]
        logger.info(f"Task completed in read model: {task_id}")


async def handle_task_tags_updated(data: dict):
    """Handle task.tags.updated event."""
    task_id = data["task_id"]
    if task_id in tasks_db:
        tasks_db[task_id]["tags"] = data["current_tags"]
        logger.info(f"Task tags updated in read model: {task_id}")


# Query Endpoints
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "query-service"}


@app.get("/api/v1/tasks", response_model=List[TaskResponse])
async def get_tasks(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    tags: Optional[str] = None,
    user_id: UUID = Depends(get_current_user)
):
    """Get tasks with optional filters."""
    filtered_tasks = []

    for task in tasks_db.values():
        if task["user_id"] != str(user_id):
            continue

        if status and task["status"] != status:
            continue

        if priority and task.get("priority") != priority:
            continue

        if tags:
            tag_list = tags.split(",")
            if not any(tag in task.get("tags", []) for tag in tag_list):
                continue

        filtered_tasks.append(TaskResponse(**task))

    return filtered_tasks


@app.get("/api/v1/tasks/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: UUID,
    user_id: UUID = Depends(get_current_user)
):
    """Get a specific task."""
    task_id_str = str(task_id)

    if task_id_str not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")

    task = tasks_db[task_id_str]

    if task["user_id"] != str(user_id):
        raise HTTPException(status_code=403, detail="Access denied")

    return TaskResponse(**task)


# WebSocket Endpoint for Real-Time Updates
@app.websocket("/api/v1/stream")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time task updates."""
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive
            data = await websocket.receive_text()
            # Echo back for heartbeat
            await websocket.send_text(f"pong: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
