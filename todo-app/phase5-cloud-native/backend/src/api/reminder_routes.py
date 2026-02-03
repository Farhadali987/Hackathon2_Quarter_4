"""
Reminder API routes for Phase V
Implements RESTful endpoints for reminder management
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List, Optional

from ..models.reminder import (
    Reminder, ReminderCreate, ReminderUpdate, ReminderRead,
    ReminderStatus
)
from ..services.reminder_service import ReminderService
from ..database import get_session
from ..auth import get_current_user

router = APIRouter(prefix="/reminders", tags=["reminders"])


@router.post("/", response_model=ReminderRead, status_code=201)
async def create_reminder(
    reminder_data: ReminderCreate,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Create a new reminder"""
    try:
        reminder = await ReminderService.create_reminder(
            session,
            current_user["id"],
            reminder_data
        )
        return reminder
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=List[ReminderRead])
async def get_reminders(
    status: Optional[ReminderStatus] = None,
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all reminders for the current user"""
    reminders = await ReminderService.get_user_reminders(
        session,
        current_user["id"],
        status=status,
        limit=limit,
        offset=offset
    )
    return reminders


@router.get("/upcoming", response_model=List[ReminderRead])
async def get_upcoming_reminders(
    hours: int = Query(24, ge=1, le=168),
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get reminders due in the next N hours"""
    reminders = await ReminderService.get_upcoming_reminders(
        session,
        current_user["id"],
        hours=hours
    )
    return reminders


@router.get("/task/{task_id}", response_model=List[ReminderRead])
async def get_task_reminders(
    task_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all reminders for a specific task"""
    reminders = await ReminderService.get_task_reminders(
        session,
        task_id,
        current_user["id"]
    )
    return reminders


@router.get("/{reminder_id}", response_model=ReminderRead)
async def get_reminder(
    reminder_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get a specific reminder by ID"""
    reminder = await ReminderService.get_reminder(
        session,
        reminder_id,
        current_user["id"]
    )
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return reminder


@router.put("/{reminder_id}", response_model=ReminderRead)
async def update_reminder(
    reminder_id: str,
    reminder_data: ReminderUpdate,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Update a reminder"""
    reminder = await ReminderService.update_reminder(
        session,
        reminder_id,
        current_user["id"],
        reminder_data
    )
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return reminder


@router.post("/{reminder_id}/cancel", response_model=ReminderRead)
async def cancel_reminder(
    reminder_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Cancel a pending reminder"""
    reminder = await ReminderService.cancel_reminder(
        session,
        reminder_id,
        current_user["id"]
    )
    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return reminder


@router.delete("/{reminder_id}", status_code=204)
async def delete_reminder(
    reminder_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Delete a reminder"""
    success = await ReminderService.delete_reminder(
        session,
        reminder_id,
        current_user["id"]
    )
    if not success:
        raise HTTPException(status_code=404, detail="Reminder not found")
    return None
