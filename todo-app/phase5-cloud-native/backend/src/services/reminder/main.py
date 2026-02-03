"""
Reminder Service - Handles recurring tasks and due date reminders.
Subscribes to task events and manages scheduled notifications.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, timedelta
from uuid import UUID, uuid4
import httpx
import os
import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Todo Reminder Service",
    description="Recurring tasks and reminder notifications",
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
DAPR_PUBSUB_NAME = "pubsub"
TASK_EVENTS_TOPIC = "task-events"
REMINDER_EVENTS_TOPIC = "reminder-events"

# Scheduler for background tasks
scheduler = AsyncIOScheduler()

# In-memory storage (replace with Redis/PostgreSQL in production)
reminders_db = {}
recurring_tasks_db = {}


# Event Publishing
async def publish_event(event_type: str, event_data: dict, user_id: UUID):
    """Publish event to Dapr Pub/Sub."""
    event = {
        "event_id": str(uuid4()),
        "event_type": event_type,
        "event_version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": str(user_id),
        "correlation_id": str(uuid4()),
        "data": event_data,
        "metadata": {
            "source_service": "reminder-service"
        }
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"http://localhost:{DAPR_HTTP_PORT}/v1.0/publish/{DAPR_PUBSUB_NAME}/{REMINDER_EVENTS_TOPIC}",
                json=event,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            logger.info(f"Published event: {event_type}")
    except Exception as e:
        logger.error(f"Failed to publish event: {e}")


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
        elif event_type == "task.completed":
            await handle_task_completed(event_data)
        elif event_type == "task.deleted":
            await handle_task_deleted(event_data)
        elif event_type == "task.recurring.scheduled":
            await handle_recurring_scheduled(event_data)

        return {"status": "SUCCESS"}
    except Exception as e:
        logger.error(f"Error handling event: {e}")
        return {"status": "RETRY"}


async def handle_task_created(data: dict):
    """Handle task.created event - schedule reminders if due date set."""
    task_id = data["task_id"]
    user_id = data["user_id"]
    due_date_str = data.get("due_date")

    if due_date_str:
        due_date = datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
        # Schedule reminder 1 hour before due date
        remind_at = due_date - timedelta(hours=1)

        if remind_at > datetime.utcnow():
            reminder_id = str(uuid4())
            reminders_db[reminder_id] = {
                "reminder_id": reminder_id,
                "task_id": task_id,
                "user_id": user_id,
                "remind_at": remind_at,
                "status": "pending"
            }

            # Publish reminder.scheduled event
            await publish_event("reminder.scheduled", {
                "reminder_id": reminder_id,
                "task_id": task_id,
                "user_id": user_id,
                "remind_at": remind_at.isoformat(),
                "reminder_type": "due_date"
            }, UUID(user_id))

            logger.info(f"Scheduled reminder for task {task_id} at {remind_at}")


async def handle_task_completed(data: dict):
    """Handle task.completed event - cancel reminders."""
    task_id = data["task_id"]
    user_id = data["user_id"]

    # Cancel all reminders for this task
    cancelled_count = 0
    for reminder_id, reminder in list(reminders_db.items()):
        if reminder["task_id"] == task_id:
            reminder["status"] = "cancelled"
            cancelled_count += 1

            # Publish reminder.cancelled event
            await publish_event("reminder.cancelled", {
                "reminder_id": reminder_id,
                "task_id": task_id,
                "user_id": user_id,
                "cancellation_reason": "task_completed"
            }, UUID(user_id))

    logger.info(f"Cancelled {cancelled_count} reminders for completed task {task_id}")


async def handle_task_deleted(data: dict):
    """Handle task.deleted event - cancel reminders."""
    task_id = data["task_id"]
    user_id = data["user_id"]

    # Cancel all reminders for this task
    for reminder_id, reminder in list(reminders_db.items()):
        if reminder["task_id"] == task_id:
            reminder["status"] = "cancelled"

            # Publish reminder.cancelled event
            await publish_event("reminder.cancelled", {
                "reminder_id": reminder_id,
                "task_id": task_id,
                "user_id": user_id,
                "cancellation_reason": "task_deleted"
            }, UUID(user_id))


async def handle_recurring_scheduled(data: dict):
    """Handle task.recurring.scheduled event - set up recurring task generation."""
    task_id = data["task_id"]
    user_id = data["user_id"]
    recurring_pattern = data["recurring_pattern"]

    recurring_tasks_db[task_id] = {
        "task_id": task_id,
        "user_id": user_id,
        "pattern": recurring_pattern,
        "last_generated": datetime.utcnow()
    }

    logger.info(f"Registered recurring task {task_id} with pattern {recurring_pattern}")


# Cron Handler (triggered by Dapr cron binding)
@app.post("/cron/reminder")
async def check_due_reminders():
    """Check for due reminders (triggered every minute by Dapr cron)."""
    now = datetime.utcnow()
    due_count = 0

    for reminder_id, reminder in list(reminders_db.items()):
        if reminder["status"] == "pending" and reminder["remind_at"] <= now:
            # Publish reminder.due event
            await publish_event("reminder.due", {
                "reminder_id": reminder_id,
                "task_id": reminder["task_id"],
                "user_id": reminder["user_id"],
                "task_title": "Task",  # Would fetch from database in production
                "reminder_message": "Your task is due soon!",
                "triggered_at": now.isoformat()
            }, UUID(reminder["user_id"]))

            reminder["status"] = "sent"
            due_count += 1

    if due_count > 0:
        logger.info(f"Sent {due_count} due reminders")

    return {"status": "success", "reminders_sent": due_count}


@app.post("/cron/recurring-tasks")
async def generate_recurring_tasks():
    """Generate recurring task instances (triggered every 5 minutes by Dapr cron)."""
    now = datetime.utcnow()
    generated_count = 0

    for task_id, recurring_task in list(recurring_tasks_db.items()):
        pattern = recurring_task["pattern"]
        last_generated = recurring_task["last_generated"]

        # Check if it's time to generate next instance
        if pattern["frequency"] == "daily":
            next_generation = last_generated + timedelta(days=pattern.get("interval", 1))
        elif pattern["frequency"] == "weekly":
            next_generation = last_generated + timedelta(weeks=pattern.get("interval", 1))
        elif pattern["frequency"] == "monthly":
            next_generation = last_generated + timedelta(days=30 * pattern.get("interval", 1))
        else:
            continue

        if now >= next_generation:
            # Publish task.recurring.generated event
            new_task_id = str(uuid4())
            await publish_event("task.recurring.generated", {
                "new_task_id": new_task_id,
                "parent_recurring_id": task_id,
                "user_id": recurring_task["user_id"],
                "occurrence_date": now.isoformat(),
                "generated_at": now.isoformat()
            }, UUID(recurring_task["user_id"]))

            recurring_task["last_generated"] = now
            generated_count += 1

    if generated_count > 0:
        logger.info(f"Generated {generated_count} recurring task instances")

    return {"status": "success", "tasks_generated": generated_count}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "reminder-service"}


@app.on_event("startup")
async def startup_event():
    """Start the scheduler on application startup."""
    scheduler.start()
    logger.info("Reminder Service started")


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown the scheduler."""
    scheduler.shutdown()
    logger.info("Reminder Service stopped")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
