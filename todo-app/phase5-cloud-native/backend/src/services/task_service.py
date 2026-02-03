"""
Task service for Phase V with advanced features
Implements search, filter, sort, and recurring task management
"""

from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from sqlmodel import Session, select, or_, and_, col
from ..models.task import (
    Task, TaskCreate, TaskUpdate, TaskRead, TaskSearchQuery,
    TaskStatus, TaskPriority, RecurrencePattern
)
from ..models.tag import TaskTag
import uuid


class TaskService:
    """
    Service for managing tasks with advanced features
    """

    @staticmethod
    async def create_task(session: Session, user_id: str, task_data: TaskCreate) -> Task:
        """Create a new task"""
        task = Task(
            id=str(uuid.uuid4()),
            user_id=user_id,
            **task_data.model_dump(exclude_unset=True)
        )
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    async def get_task(session: Session, task_id: str, user_id: str) -> Optional[Task]:
        """Get a specific task by ID"""
        statement = select(Task).where(
            Task.id == task_id,
            Task.user_id == user_id,
            Task.is_deleted == False
        )
        result = session.exec(statement)
        return result.first()

    @staticmethod
    async def update_task(
        session: Session,
        task_id: str,
        user_id: str,
        task_data: TaskUpdate
    ) -> Optional[Task]:
        """Update a task"""
        task = await TaskService.get_task(session, task_id, user_id)
        if not task:
            return None

        # Update fields
        update_data = task_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(task, key, value)

        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    async def delete_task(session: Session, task_id: str, user_id: str) -> bool:
        """Soft delete a task"""
        task = await TaskService.get_task(session, task_id, user_id)
        if not task:
            return False

        task.is_deleted = True
        task.deleted_at = datetime.utcnow()
        session.add(task)
        session.commit()
        return True

    @staticmethod
    async def complete_task(session: Session, task_id: str, user_id: str) -> Optional[Task]:
        """Mark a task as completed"""
        task = await TaskService.get_task(session, task_id, user_id)
        if not task:
            return None

        task.status = TaskStatus.COMPLETED
        task.completed_at = datetime.utcnow()
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)

        # If recurring, create next instance
        if task.is_recurring and task.recurrence_pattern != RecurrencePattern.NONE:
            await TaskService._create_next_recurring_task(session, task)

        return task

    @staticmethod
    async def search_tasks(
        session: Session,
        user_id: str,
        search_query: TaskSearchQuery
    ) -> List[Task]:
        """
        Advanced search with filters and sorting
        """
        # Build base query
        statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False
        )

        # Apply text search
        if search_query.query:
            search_term = f"%{search_query.query}%"
            statement = statement.where(
                or_(
                    col(Task.title).ilike(search_term),
                    col(Task.description).ilike(search_term),
                    col(Task.notes).ilike(search_term)
                )
            )

        # Apply status filter
        if search_query.status:
            statement = statement.where(Task.status == search_query.status)

        # Apply priority filter
        if search_query.priority:
            statement = statement.where(Task.priority == search_query.priority)

        # Apply category filter
        if search_query.category:
            statement = statement.where(Task.category == search_query.category)

        # Apply tags filter
        if search_query.tags:
            tags_list = [tag.strip() for tag in search_query.tags.split(',')]
            for tag in tags_list:
                statement = statement.where(col(Task.tags).ilike(f"%{tag}%"))

        # Apply due date range filter
        if search_query.due_date_from:
            statement = statement.where(Task.due_date >= search_query.due_date_from)
        if search_query.due_date_to:
            statement = statement.where(Task.due_date <= search_query.due_date_to)

        # Apply recurring filter
        if search_query.is_recurring is not None:
            statement = statement.where(Task.is_recurring == search_query.is_recurring)

        # Apply sorting
        sort_field = getattr(Task, search_query.sort_by, Task.created_at)
        if search_query.sort_order == "asc":
            statement = statement.order_by(sort_field.asc())
        else:
            statement = statement.order_by(sort_field.desc())

        # Apply pagination
        statement = statement.offset(search_query.offset).limit(search_query.limit)

        # Execute query
        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_user_tasks(
        session: Session,
        user_id: str,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
        limit: int = 50,
        offset: int = 0
    ) -> List[Task]:
        """Get all tasks for a user with optional filters"""
        statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False
        )

        if status:
            statement = statement.where(Task.status == status)
        if priority:
            statement = statement.where(Task.priority == priority)

        statement = statement.order_by(Task.created_at.desc())
        statement = statement.offset(offset).limit(limit)

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_overdue_tasks(session: Session, user_id: str) -> List[Task]:
        """Get all overdue tasks for a user"""
        now = datetime.utcnow()
        statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False,
            Task.status != TaskStatus.COMPLETED,
            Task.due_date < now
        ).order_by(Task.due_date.asc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_upcoming_tasks(
        session: Session,
        user_id: str,
        days: int = 7
    ) -> List[Task]:
        """Get tasks due in the next N days"""
        now = datetime.utcnow()
        future = now + timedelta(days=days)

        statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False,
            Task.status != TaskStatus.COMPLETED,
            Task.due_date >= now,
            Task.due_date <= future
        ).order_by(Task.due_date.asc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_tasks_by_tag(
        session: Session,
        user_id: str,
        tag: str
    ) -> List[Task]:
        """Get all tasks with a specific tag"""
        statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False,
            col(Task.tags).ilike(f"%{tag}%")
        ).order_by(Task.created_at.desc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_recurring_tasks(session: Session, user_id: str) -> List[Task]:
        """Get all recurring tasks for a user"""
        statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False,
            Task.is_recurring == True
        ).order_by(Task.created_at.desc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def _create_next_recurring_task(session: Session, completed_task: Task) -> Optional[Task]:
        """Create the next instance of a recurring task"""
        if not completed_task.is_recurring:
            return None

        # Calculate next due date based on recurrence pattern
        next_due_date = TaskService._calculate_next_due_date(
            completed_task.due_date,
            completed_task.recurrence_pattern,
            completed_task.recurrence_interval or 1
        )

        # Check if we've reached the end date
        if completed_task.recurrence_end_date and next_due_date > completed_task.recurrence_end_date:
            return None

        # Create new task instance
        new_task = Task(
            id=str(uuid.uuid4()),
            user_id=completed_task.user_id,
            title=completed_task.title,
            description=completed_task.description,
            status=TaskStatus.PENDING,
            priority=completed_task.priority,
            due_date=next_due_date,
            is_recurring=True,
            recurrence_pattern=completed_task.recurrence_pattern,
            recurrence_interval=completed_task.recurrence_interval,
            recurrence_end_date=completed_task.recurrence_end_date,
            parent_task_id=completed_task.id,
            tags=completed_task.tags,
            category=completed_task.category,
            estimated_duration=completed_task.estimated_duration,
            notes=completed_task.notes
        )

        session.add(new_task)
        session.commit()
        session.refresh(new_task)
        return new_task

    @staticmethod
    def _calculate_next_due_date(
        current_due_date: Optional[datetime],
        pattern: RecurrencePattern,
        interval: int
    ) -> datetime:
        """Calculate the next due date based on recurrence pattern"""
        if not current_due_date:
            current_due_date = datetime.utcnow()

        if pattern == RecurrencePattern.DAILY:
            return current_due_date + timedelta(days=interval)
        elif pattern == RecurrencePattern.WEEKLY:
            return current_due_date + timedelta(weeks=interval)
        elif pattern == RecurrencePattern.MONTHLY:
            # Approximate month as 30 days
            return current_due_date + timedelta(days=30 * interval)
        elif pattern == RecurrencePattern.YEARLY:
            # Approximate year as 365 days
            return current_due_date + timedelta(days=365 * interval)
        else:
            return current_due_date + timedelta(days=1)

    @staticmethod
    async def get_task_statistics(session: Session, user_id: str) -> Dict[str, Any]:
        """Get task statistics for a user"""
        # Total tasks
        total_statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False
        )
        total_tasks = len(session.exec(total_statement).all())

        # Completed tasks
        completed_statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False,
            Task.status == TaskStatus.COMPLETED
        )
        completed_tasks = len(session.exec(completed_statement).all())

        # Pending tasks
        pending_statement = select(Task).where(
            Task.user_id == user_id,
            Task.is_deleted == False,
            Task.status == TaskStatus.PENDING
        )
        pending_tasks = len(session.exec(pending_statement).all())

        # Overdue tasks
        overdue_tasks = len(await TaskService.get_overdue_tasks(session, user_id))

        # Tasks by priority
        high_priority = len(session.exec(
            select(Task).where(
                Task.user_id == user_id,
                Task.is_deleted == False,
                Task.priority == TaskPriority.HIGH
            )
        ).all())

        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": pending_tasks,
            "overdue_tasks": overdue_tasks,
            "high_priority_tasks": high_priority,
            "completion_rate": (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        }
