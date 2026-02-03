"""
Base Pydantic schemas for request/response validation.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID
from enum import Enum


class ChatRequest(BaseModel):
    """Request schema for POST /api/chat endpoint."""
    message: str = Field(..., min_length=1, max_length=2000)
    conversation_id: Optional[UUID] = None


class ChatResponse(BaseModel):
    """Response schema for POST /api/chat endpoint."""
    conversation_id: UUID
    message: str
    timestamp: datetime


class TaskSchema(BaseModel):
    """Schema for Task model."""
    id: UUID
    user_id: UUID
    title: str
    description: Optional[str] = None
    completed: bool
    priority: Optional[str] = None
    due_date: Optional[datetime] = None
    tags: List[str] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class MessageSchema(BaseModel):
    """Schema for Message model."""
    id: UUID
    conversation_id: UUID
    user_id: UUID
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class ErrorResponse(BaseModel):
    """Schema for error responses."""
    error: str
    message: str
    code: Optional[str] = None


class MessageType(str, Enum):
    TEXT = "text"
    VOICE = "voice"
    SYSTEM = "system"


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class ChatMessageRequest(BaseModel):
    """Model for chat message requests"""
    message: str
    conversation_id: Optional[str] = None
    message_type: MessageType = MessageType.TEXT
    metadata: Optional[Dict[str, Any]] = None


class ChatMessageResponse(BaseModel):
    """Model for chat message responses"""
    conversation_id: str
    message: str
    action_taken: str
    data: Optional[Dict[str, Any]] = None
    confidence: float
    timestamp: datetime


class StartConversationRequest(BaseModel):
    """Model for starting a new conversation"""
    initial_message: Optional[str] = None
    context: Optional[Dict[str, Any]] = None


class StartConversationResponse(BaseModel):
    """Model for starting a new conversation response"""
    conversation_id: str
    message: str
    timestamp: datetime


class ChatMessageSchema(BaseModel):
    """Schema for individual chat messages"""
    id: str
    role: MessageRole
    content: str
    type: MessageType
    timestamp: datetime
    metadata: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True


class GetConversationHistoryResponse(BaseModel):
    """Model for conversation history response"""
    conversation_id: str
    messages: List[ChatMessageSchema]
    total_messages: int
    timestamp: datetime