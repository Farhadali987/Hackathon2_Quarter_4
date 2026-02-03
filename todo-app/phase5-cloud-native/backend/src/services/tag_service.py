"""
Tag service for Phase V
Implements tag management and task-tag relationships
"""

from typing import List, Optional
from datetime import datetime
from sqlmodel import Session, select, func
from ..models.tag import Tag, TaskTag, TagCreate, TagUpdate, TagRead
from ..models.task import Task
import uuid


class TagService:
    """
    Service for managing tags and task-tag relationships
    """

    @staticmethod
    async def create_tag(
        session: Session,
        user_id: str,
        tag_data: TagCreate
    ) -> Tag:
        """Create a new tag"""
        # Check if tag with same name already exists for user
        existing_tag = await TagService.get_tag_by_name(session, user_id, tag_data.name)
        if existing_tag:
            raise ValueError(f"Tag '{tag_data.name}' already exists")

        tag = Tag(
            id=str(uuid.uuid4()),
            user_id=user_id,
            **tag_data.model_dump(exclude_unset=True)
        )

        session.add(tag)
        session.commit()
        session.refresh(tag)
        return tag

    @staticmethod
    async def get_tag(
        session: Session,
        tag_id: str,
        user_id: str
    ) -> Optional[Tag]:
        """Get a specific tag by ID"""
        statement = select(Tag).where(
            Tag.id == tag_id,
            Tag.user_id == user_id,
            Tag.is_deleted == False
        )
        result = session.exec(statement)
        return result.first()

    @staticmethod
    async def get_tag_by_name(
        session: Session,
        user_id: str,
        name: str
    ) -> Optional[Tag]:
        """Get a tag by name"""
        statement = select(Tag).where(
            Tag.user_id == user_id,
            Tag.name == name,
            Tag.is_deleted == False
        )
        result = session.exec(statement)
        return result.first()

    @staticmethod
    async def update_tag(
        session: Session,
        tag_id: str,
        user_id: str,
        tag_data: TagUpdate
    ) -> Optional[Tag]:
        """Update a tag"""
        tag = await TagService.get_tag(session, tag_id, user_id)
        if not tag:
            return None

        # Check if new name conflicts with existing tag
        if tag_data.name and tag_data.name != tag.name:
            existing_tag = await TagService.get_tag_by_name(session, user_id, tag_data.name)
            if existing_tag:
                raise ValueError(f"Tag '{tag_data.name}' already exists")

        # Update fields
        update_data = tag_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(tag, key, value)

        tag.updated_at = datetime.utcnow()
        session.add(tag)
        session.commit()
        session.refresh(tag)
        return tag

    @staticmethod
    async def delete_tag(
        session: Session,
        tag_id: str,
        user_id: str
    ) -> bool:
        """Soft delete a tag"""
        tag = await TagService.get_tag(session, tag_id, user_id)
        if not tag:
            return False

        tag.is_deleted = True
        tag.deleted_at = datetime.utcnow()
        session.add(tag)
        session.commit()
        return True

    @staticmethod
    async def get_user_tags(
        session: Session,
        user_id: str,
        limit: int = 100,
        offset: int = 0
    ) -> List[Tag]:
        """Get all tags for a user"""
        statement = select(Tag).where(
            Tag.user_id == user_id,
            Tag.is_deleted == False
        ).order_by(Tag.name.asc())

        statement = statement.offset(offset).limit(limit)

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_popular_tags(
        session: Session,
        user_id: str,
        limit: int = 10
    ) -> List[Tag]:
        """Get most used tags for a user"""
        statement = select(Tag).where(
            Tag.user_id == user_id,
            Tag.is_deleted == False
        ).order_by(Tag.usage_count.desc()).limit(limit)

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def add_tag_to_task(
        session: Session,
        task_id: str,
        tag_id: str,
        user_id: str
    ) -> bool:
        """Add a tag to a task"""
        # Verify task exists and belongs to user
        task = session.get(Task, task_id)
        if not task or task.user_id != user_id:
            return False

        # Verify tag exists and belongs to user
        tag = await TagService.get_tag(session, tag_id, user_id)
        if not tag:
            return False

        # Check if relationship already exists
        existing = session.exec(
            select(TaskTag).where(
                TaskTag.task_id == task_id,
                TaskTag.tag_id == tag_id
            )
        ).first()

        if existing:
            return True  # Already exists

        # Create relationship
        task_tag = TaskTag(
            id=str(uuid.uuid4()),
            task_id=task_id,
            tag_id=tag_id
        )

        session.add(task_tag)

        # Update tag usage
        tag.usage_count += 1
        tag.last_used_at = datetime.utcnow()
        session.add(tag)

        session.commit()
        return True

    @staticmethod
    async def remove_tag_from_task(
        session: Session,
        task_id: str,
        tag_id: str,
        user_id: str
    ) -> bool:
        """Remove a tag from a task"""
        # Verify task belongs to user
        task = session.get(Task, task_id)
        if not task or task.user_id != user_id:
            return False

        # Find and delete relationship
        task_tag = session.exec(
            select(TaskTag).where(
                TaskTag.task_id == task_id,
                TaskTag.tag_id == tag_id
            )
        ).first()

        if not task_tag:
            return False

        session.delete(task_tag)

        # Update tag usage
        tag = session.get(Tag, tag_id)
        if tag and tag.usage_count > 0:
            tag.usage_count -= 1
            session.add(tag)

        session.commit()
        return True

    @staticmethod
    async def get_task_tags(
        session: Session,
        task_id: str,
        user_id: str
    ) -> List[Tag]:
        """Get all tags for a specific task"""
        # Verify task belongs to user
        task = session.get(Task, task_id)
        if not task or task.user_id != user_id:
            return []

        # Get tags through relationship
        statement = select(Tag).join(TaskTag).where(
            TaskTag.task_id == task_id,
            Tag.is_deleted == False
        ).order_by(Tag.name.asc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_tasks_by_tag(
        session: Session,
        tag_id: str,
        user_id: str
    ) -> List[Task]:
        """Get all tasks with a specific tag"""
        # Verify tag belongs to user
        tag = await TagService.get_tag(session, tag_id, user_id)
        if not tag:
            return []

        # Get tasks through relationship
        statement = select(Task).join(TaskTag).where(
            TaskTag.tag_id == tag_id,
            Task.user_id == user_id,
            Task.is_deleted == False
        ).order_by(Task.created_at.desc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def search_tags(
        session: Session,
        user_id: str,
        query: str
    ) -> List[Tag]:
        """Search tags by name"""
        search_term = f"%{query}%"
        statement = select(Tag).where(
            Tag.user_id == user_id,
            Tag.is_deleted == False,
            Tag.name.ilike(search_term)
        ).order_by(Tag.usage_count.desc())

        result = session.exec(statement)
        return result.all()

    @staticmethod
    async def get_or_create_tag(
        session: Session,
        user_id: str,
        tag_name: str,
        color: Optional[str] = None
    ) -> Tag:
        """Get existing tag or create new one"""
        tag = await TagService.get_tag_by_name(session, user_id, tag_name)

        if tag:
            return tag

        # Create new tag
        tag_data = TagCreate(
            name=tag_name,
            color=color or "#3B82F6"
        )
        return await TagService.create_tag(session, user_id, tag_data)
