"""
SQLAlchemy ORM models for Phase III Todo AI Chatbot.
Defines Task, Conversation, and Message models per data-model.md.
"""

from sqlalchemy import Column, String, Boolean, DateTime, ARRAY, Text, ForeignKey, CheckConstraint, func
from sqlalchemy.dialects.postgresql import UUID as PostgresUUID
from sqlalchemy.types import TypeDecorator, CHAR
import uuid
from sqlalchemy.orm import relationship
from datetime import datetime
from enum import Enum

from database import Base


class GUID(TypeDecorator):
    """Platform-independent GUID type.

    Uses PostgreSQL's UUID type, otherwise uses CHAR(32), storing as stringified hex values.
    """
    impl = CHAR
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == 'postgresql':
            return dialect.type_descriptor(PostgresUUID())
        else:
            return dialect.type_descriptor(CHAR(32))

    def process_bind_param(self, value, dialect):
        if value is None:
            return value
        elif dialect.name == 'postgresql':
            return str(value)
        else:
            if not isinstance(value, uuid.UUID):
                return "%.32x" % uuid.UUID(value).int
            else:
                # hexstring
                return "%.32x" % value.int

    def process_result_value(self, value, dialect):
        if value is None:
            return value
        else:
            if not isinstance(value, uuid.UUID):
                value = uuid.UUID(value)
            return value


class TodoStatus(str, Enum):
    """Enumeration for todo statuses."""
    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"


class TodoPriority(str, Enum):
    """Enumeration for todo priorities."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class User(Base):
    """User model representing a registered user."""

    __tablename__ = "users"

    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=True)
    password_hash = Column(String(255), nullable=True)  # Optional if using external auth
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=func.now(), onupdate=func.now())
    last_login_at = Column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        CheckConstraint("LENGTH(TRIM(email)) > 0", name="chk_users_email_not_empty"),
        CheckConstraint("email LIKE '%@%'", name="chk_users_email_format"),
    )


class Task(Base):
    """Task model representing a user's todo item."""

    __tablename__ = "tasks"

    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    user_id = Column(GUID, nullable=False, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, nullable=False, default=False, index=True)
    priority = Column(String(10), nullable=True, index=True)
    due_date = Column(DateTime(timezone=True), nullable=True, index=True)
    tags = Column(String, nullable=True, default="[]")  # Store as JSON string for SQLite compatibility
    created_at = Column(DateTime(timezone=True), nullable=False, default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=func.now(), onupdate=func.now())

    __table_args__ = (
        CheckConstraint("LENGTH(TRIM(title)) > 0", name="chk_tasks_title_not_empty"),
        CheckConstraint("priority IS NULL OR priority IN ('low', 'medium', 'high')", name="chk_tasks_priority_valid"),
    )


class Conversation(Base):
    """Conversation model representing a chat thread."""

    __tablename__ = "conversations"

    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    user_id = Column(GUID, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=func.now(), onupdate=func.now(), index=True)

    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan", order_by="Message.created_at")


class Message(Base):
    """Message model representing individual messages."""

    __tablename__ = "messages"

    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    conversation_id = Column(GUID, ForeignKey("conversations.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(GUID, nullable=False, index=True)
    role = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=func.now(), index=True)

    conversation = relationship("Conversation", back_populates="messages")

    __table_args__ = (
        CheckConstraint("role IN ('user', 'assistant')", name="chk_messages_role_valid"),
        CheckConstraint("LENGTH(TRIM(content)) > 0", name="chk_messages_content_not_empty"),
    )


# Alias for Message class to match expected import
ChatMessage = Message

# Alias for Task class to match expected import
Todo = Task
