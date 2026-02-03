"""
Tag model for Phase V
Implements tagging system for task organization and search
"""

from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid


class Tag(SQLModel, table=True):
    """
    Tag model for task categorization
    """
    __tablename__ = "tags"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)

    # Tag details
    name: str = Field(max_length=50, index=True)
    color: Optional[str] = Field(default="#3B82F6", max_length=7)  # Hex color code
    description: Optional[str] = Field(default=None, max_length=200)

    # Usage tracking
    usage_count: int = Field(default=0)
    last_used_at: Optional[datetime] = Field(default=None)

    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Soft delete
    is_deleted: bool = Field(default=False, index=True)
    deleted_at: Optional[datetime] = Field(default=None)

    class Config:
        json_schema_extra = {
            "example": {
                "name": "urgent",
                "color": "#EF4444",
                "description": "Tasks that need immediate attention"
            }
        }


class TaskTag(SQLModel, table=True):
    """
    Many-to-many relationship between tasks and tags
    """
    __tablename__ = "task_tags"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    task_id: str = Field(foreign_key="tasks.id", index=True)
    tag_id: str = Field(foreign_key="tags.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class TagCreate(SQLModel):
    """Schema for creating a new tag"""
    name: str = Field(max_length=50)
    color: Optional[str] = Field(default="#3B82F6", max_length=7)
    description: Optional[str] = Field(default=None, max_length=200)


class TagUpdate(SQLModel):
    """Schema for updating a tag"""
    name: Optional[str] = Field(default=None, max_length=50)
    color: Optional[str] = Field(default=None, max_length=7)
    description: Optional[str] = Field(default=None, max_length=200)


class TagRead(SQLModel):
    """Schema for reading a tag"""
    id: str
    user_id: str
    name: str
    color: Optional[str]
    description: Optional[str]
    usage_count: int
    last_used_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    is_deleted: bool
