"""
Reminder service for Phase V
Implements reminder management with Dapr cron binding support
"""

from typing import List, Optional
from datetime import datetime, timedelta
from sqlmodel import Session, select
from ..models.reminder import (
    Reminder, ReminderCreate, ReminderUpdate, ReminderRead,
    ReminderType, ReminderStatus
)
from ..models.task import Task
import uuid


class ReminderService:
    """
    Service for managing task reminders
    """

    @staticmethod
    async def create_reminder(
        session: Session,
        user_id: str,
        reminder_data: ReminderCreate
    ) -> Reminder:
        """Create a new reminder"""
        # Verify task exists and belongs to user
        task = session.get(Task, reminder_data.task_id)
        if not task or task.user_id != user_id:
            raise ValueError("Task not found or access denied")

        reminder = Reminder(
            id=str(uuid.uuid4()),
            user_id=user_id,
            **reminder_data.model_dump(exclude_unset=True)
        )

        # Set next reminder time for recurring reminders
        if reminder.is_recurring and reminder.recurrence_pattern:
            reminder.next_reminder_time = reminder.reminder_time

        session.add(reminder)
        session.commit()
        session.refresh(reminder)
        return reminder

    @staticmethod
    async def get_reminder(
        session: Session,
        reminder_id: str,
        user_id: str
    ) -> Optional[Reminder]:
        """Get a specific reminder by ID"""
        statement = select(Reminder).where(
            Reminder.id == reminder_id,
            Reminder.user_id == user_id,
            Reminder.is_deleted == False
        )
        result = session.exec(statement)
        return result.first()

    @staticmethod
    async def update_reminder(
        session: Session,
        reminder_id: str,
        user_id: str,
        reminder_data: ReminderUpdate
    ) -> Optional[Reminder]:
        """Update a reminder"""
        reminder = await ReminderService.get_reminder(session, reminder_id, user_id)
        if not reminder:
            return None

        # Update fields
        update_data = reminder_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(reminder, key, value)

        reminder.updated_at = datetime.utcnow()
        session.add(reminder)
        session.commit()
        session.refresh(reminder)
        return reminder

    @staticmethod
    async def delete_reminder(
        session: Session,
        reminder_id: str,
        user_id: str
    ) -> bool:
        """Soft delete a reminder"""
        reminder = await ReminderService.get_reminder(session, reminder_id, user_id)
        if not reminder:
            return False

        reminder.is_deleted = True
        reminder.deleted_at = datetime.utcnow()
        session.add(reminder)
        session.commit()
        return True

    @staticmethod
    async def get_task_reminders(
        session: Session,
        task_id: str,
        user_id: str
    ) -> List[Reminder]:
        """Get all reminders for a specific task"""
        statement = select(Reminder).where(
            Reminder.task_id == task_id,
            Reminder.user_id == user_id,
            Reminder.is_deleted == False
        ).order_by(Reminder.reminder_time.asc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_user_reminders(
        session: Session,
        user_id: str,
        status: Optional[ReminderStatus] = None,
        limit: int = 50,
        offset: int = 0
    ) -> List[Reminder]:
        """Get all reminders for a user"""
        statement = select(Reminder).where(
            Reminder.user_id == user_id,
            Reminder.is_deleted == False
        )

        if status:
            statement = statement.where(Reminder.status == status)

        statement = statement.order_by(Reminder.reminder_time.asc())
        statement = statement.offset(offset).limit(limit)

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_pending_reminders(
        session: Session,
        user_id: Optional[str] = None,
        before_time: Optional[datetime] = None
    ) -> List[Reminder]:
        """
        Get pending reminders that need to be sent
        Used by the reminder processor/cron job
        """
        if not before_time:
            before_time = datetime.utcnow()

        statement = select(Reminder).where(
            Reminder.is_deleted == False,
            Reminder.status == ReminderStatus.PENDING,
            Reminder.reminder_time <= before_time
        )

        if user_id:
            statement = statement.where(Reminder.user_id == user_id)

        statement = statement.order_by(Reminder.reminder_time.asc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def mark_reminder_sent(
        session: Session,
        reminder_id: str
    ) -> Optional[Reminder]:
        """Mark a reminder as sent"""
        reminder = session.get(Reminder, reminder_id)
        if not reminder:
            return None

        reminder.status = ReminderStatus.SENT
        reminder.sent_at = datetime.utcnow()
        reminder.updated_at = datetime.utcnow()

        # Handle recurring reminders
        if reminder.is_recurring and reminder.recurrence_pattern:
            # Create next reminder instance
            await ReminderService._create_next_recurring_reminder(session, reminder)

        session.add(reminder)
        session.commit()
        session.refresh(reminder)
        return reminder

    @staticmethod
    async def mark_reminder_failed(
        session: Session,
        reminder_id: str,
        reason: str
    ) -> Optional[Reminder]:
        """Mark a reminder as failed"""
        reminder = session.get(Reminder, reminder_id)
        if not reminder:
            return None

        reminder.status = ReminderStatus.FAILED
        reminder.failed_reason = reason
        reminder.updated_at = datetime.utcnow()

        session.add(reminder)
        session.commit()
        session.refresh(reminder)
        return reminder

    @staticmethod
    async def cancel_reminder(
        session: Session,
        reminder_id: str,
        user_id: str
    ) -> Optional[Reminder]:
        """Cancel a pending reminder"""
        reminder = await ReminderService.get_reminder(session, reminder_id, user_id)
        if not reminder:
            return None

        reminder.status = ReminderStatus.CANCELLED
        reminder.updated_at = datetime.utcnow()

        session.add(reminder)
        session.commit()
        session.refresh(reminder)
        return reminder

    @staticmethod
    async def get_upcoming_reminders(
        session: Session,
        user_id: str,
        hours: int = 24
    ) -> List[Reminder]:
        """Get reminders due in the next N hours"""
        now = datetime.utcnow()
        future = now + timedelta(hours=hours)

        statement = select(Reminder).where(
            Reminder.user_id == user_id,
            Reminder.is_deleted == False,
            Reminder.status == ReminderStatus.PENDING,
            Reminder.reminder_time >= now,
            Reminder.reminder_time <= future
        ).order_by(Reminder.reminder_time.asc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def _create_next_recurring_reminder(
        session: Session,
        sent_reminder: Reminder
    ) -> Optional[Reminder]:
        """Create the next instance of a recurring reminder"""
        if not sent_reminder.is_recurring or not sent_reminder.recurrence_pattern:
            return None

        # Parse cron expression or calculate next time
        # For simplicity, we'll use basic patterns
        next_time = ReminderService._calculate_next_reminder_time(
            sent_reminder.reminder_time,
            sent_reminder.recurrence_pattern
        )

        # Create new reminder instance
        new_reminder = Reminder(
            id=str(uuid.uuid4()),
            task_id=sent_reminder.task_id,
            user_id=sent_reminder.user_id,
            reminder_type=sent_reminder.reminder_type,
            reminder_time=next_time,
            message=sent_reminder.message,
            status=ReminderStatus.PENDING,
            is_recurring=True,
            recurrence_pattern=sent_reminder.recurrence_pattern,
            next_reminder_time=next_time
        )

        session.add(new_reminder)
        session.commit()
        session.refresh(new_reminder)
        return new_reminder

    @staticmethod
    def _calculate_next_reminder_time(
        current_time: datetime,
        pattern: str
    ) -> datetime:
        """
        Calculate next reminder time based on pattern
        Pattern can be: 'daily', 'weekly', 'monthly', or a cron expression
        """
        if pattern == "daily":
            return current_time + timedelta(days=1)
        elif pattern == "weekly":
            return current_time + timedelta(weeks=1)
        elif pattern == "monthly":
            return current_time + timedelta(days=30)
        else:
            # For cron expressions, you'd use a library like croniter
            # For now, default to daily
            return current_time + timedelta(days=1)

    @staticmethod
    async def process_due_reminders(session: Session) -> int:
        """
        Process all due reminders
        This method would be called by a Dapr cron binding
        Returns the number of reminders processed
        """
        pending_reminders = await ReminderService.get_pending_reminders(session)
        processed_count = 0

        for reminder in pending_reminders:
            try:
                # Here you would integrate with notification services
                # For now, we'll just mark as sent
                await ReminderService.mark_reminder_sent(session, reminder.id)
                processed_count += 1
            except Exception as e:
                await ReminderService.mark_reminder_failed(
                    session,
                    reminder.id,
                    str(e)
                )

        return processed_count
