"""
Task API routes for Phase V
Implements RESTful endpoints for task management with advanced features
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List, Optional
from datetime import datetime

from ..models.task import (
    Task, TaskCreate, TaskUpdate, TaskRead, TaskSearchQuery,
    TaskStatus, TaskPriority
)
from ..services.task_service import TaskService
from ..database import get_session
from ..auth import get_current_user

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=TaskRead, status_code=201)
async def create_task(
    task_data: TaskCreate,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Create a new task"""
    try:
        task = await TaskService.create_task(
            session,
            current_user["id"],
            task_data
        )
        return task
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[TaskRead])
async def get_tasks(
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None,
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all tasks for the current user with optional filters"""
    tasks = await TaskService.get_user_tasks(
        session,
        current_user["id"],
        status=status,
        priority=priority,
        limit=limit,
        offset=offset
    )
    return tasks


@router.get("/search", response_model=List[TaskRead])
async def search_tasks(
    query: Optional[str] = None,
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None,
    category: Optional[str] = None,
    tags: Optional[str] = None,
    due_date_from: Optional[datetime] = None,
    due_date_to: Optional[datetime] = None,
    is_recurring: Optional[bool] = None,
    sort_by: str = Query("created_at"),
    sort_order: str = Query("desc", regex="^(asc|desc)$"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Advanced search for tasks with filters and sorting"""
    search_query = TaskSearchQuery(
        query=query,
        status=status,
        priority=priority,
        category=category,
        tags=tags,
        due_date_from=due_date_from,
        due_date_to=due_date_to,
        is_recurring=is_recurring,
        sort_by=sort_by,
        sort_order=sort_order,
        limit=limit,
        offset=offset
    )

    tasks = await TaskService.search_tasks(
        session,
        current_user["id"],
        search_query
    )
    return tasks


@router.get("/overdue", response_model=List[TaskRead])
async def get_overdue_tasks(
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all overdue tasks"""
    tasks = await TaskService.get_overdue_tasks(
        session,
        current_user["id"]
    )
    return tasks


@router.get("/upcoming", response_model=List[TaskRead])
async def get_upcoming_tasks(
    days: int = Query(7, ge=1, le=30),
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get tasks due in the next N days"""
    tasks = await TaskService.get_upcoming_tasks(
        session,
        current_user["id"],
        days=days
    )
    return tasks


@router.get("/recurring", response_model=List[TaskRead])
async def get_recurring_tasks(
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all recurring tasks"""
    tasks = await TaskService.get_recurring_tasks(
        session,
        current_user["id"]
    )
    return tasks


@router.get("/statistics")
async def get_task_statistics(
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get task statistics for the current user"""
    stats = await TaskService.get_task_statistics(
        session,
        current_user["id"]
    )
    return stats


@router.get("/by-tag/{tag}")
async def get_tasks_by_tag(
    tag: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all tasks with a specific tag"""
    tasks = await TaskService.get_tasks_by_tag(
        session,
        current_user["id"],
        tag
    )
    return tasks


@router.get("/{task_id}", response_model=TaskRead)
async def get_task(
    task_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get a specific task by ID"""
    task = await TaskService.get_task(
        session,
        task_id,
        current_user["id"]
    )
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=TaskRead)
async def update_task(
    task_id: str,
    task_data: TaskUpdate,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Update a task"""
    task = await TaskService.update_task(
        session,
        task_id,
        current_user["id"],
        task_data
    )
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.post("/{task_id}/complete", response_model=TaskRead)
async def complete_task(
    task_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Mark a task as completed"""
    task = await TaskService.complete_task(
        session,
        task_id,
        current_user["id"]
    )
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=204)
async def delete_task(
    task_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Delete a task"""
    success = await TaskService.delete_task(
        session,
        task_id,
        current_user["id"]
    )
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return None
