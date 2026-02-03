"""
Additional Pydantic models for the chat controller
"""

from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from enum import Enum
from datetime import datetime
from uuid import UUID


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