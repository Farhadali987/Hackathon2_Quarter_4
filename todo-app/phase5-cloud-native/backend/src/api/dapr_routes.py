"""
Dapr cron binding handler for automated reminders
Processes due reminders every 5 minutes
"""

from fastapi import APIRouter, Request, Depends
from sqlmodel import Session
from datetime import datetime
import logging

from ..database import get_session
from ..services.reminder_service import ReminderService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/dapr", tags=["dapr"])


@router.post("/reminder-cron")
async def process_reminders_cron(
    request: Request,
    session: Session = Depends(get_session)
):
    """
    Dapr cron binding handler for processing due reminders
    This endpoint is called by Dapr every 5 minutes based on the cron schedule
    """
    try:
        logger.info("Reminder cron job triggered")

        # Process all due reminders
        processed_count = await ReminderService.process_due_reminders(session)

        logger.info(f"Processed {processed_count} reminders")

        return {
            "status": "success",
            "processed_count": processed_count,
            "timestamp": datetime.utcnow().isoformat()
        }

    except Exception as e:
        logger.error(f"Error processing reminders: {str(e)}")
        return {
            "status": "error",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


@router.get("/dapr/config")
async def get_dapr_config():
    """
    Get Dapr configuration information
    """
    return {
        "app_id": "todo-backend",
        "bindings": [
            {
                "name": "reminder-cron",
                "type": "cron",
                "schedule": "*/5 * * * *",
                "endpoint": "/dapr/reminder-cron"
            }
        ],
        "pubsub": {
            "name": "todo-pubsub",
            "type": "kafka"
        },
        "statestore": {
            "name": "todo-statestore",
            "type": "redis"
        }
    }
