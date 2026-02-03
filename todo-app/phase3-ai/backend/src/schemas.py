"""
Pydantic models for API requests and responses
Following the API specification created in the project spec
"""

from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime
from typing import Optional, List
from uuid import UUID
from models import TodoStatus, TodoPriority


class UserBase(BaseModel):
    """Base model for user data"""
    email: EmailStr
    name: str


class UserCreate(UserBase):
    """Model for creating a new user"""
    password: str

    @field_validator('name')
    @classmethod
    def name_must_be_valid(cls, v):
        if len(v) < 2 or len(v) > 50:
            raise ValueError('Name must be between 2 and 50 characters')
        return v

    @field_validator('password')
    @classmethod
    def password_must_be_strong(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters')
        # Additional password strength checks could be added here
        return v


class UserUpdate(BaseModel):
    """Model for updating user information"""
    name: Optional[str] = None
    email: Optional[EmailStr] = None

    @field_validator('name')
    @classmethod
    def name_must_be_valid(cls, v):
        if v is not None and (len(v) < 2 or len(v) > 50):
            raise ValueError('Name must be between 2 and 50 characters')
        return v


class UserRead(UserBase):
    """Model for returning user information"""
    id: UUID
    created_at: datetime
    updated_at: datetime
    last_login_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    """Model for login requests"""
    email: EmailStr
    password: str


class Token(BaseModel):
    """Model for authentication tokens"""
    access_token: str
    token_type: str


class TodoBase(BaseModel):
    """Base model for todo items"""
    title: str
    description: Optional[str] = None
    priority: Optional[TodoPriority] = TodoPriority.MEDIUM
    due_date: Optional[datetime] = None
    tags: Optional[List[str]] = []


class TodoCreate(TodoBase):
    """Model for creating a new todo"""
    pass


class TodoUpdate(BaseModel):
    """Model for updating todo information"""
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[TodoPriority] = None
    due_date: Optional[datetime] = None
    status: Optional[TodoStatus] = None
    tags: Optional[List[str]] = None


class TodoComplete(BaseModel):
    """Model for marking todo as complete/incomplete"""
    completed: bool


class TodoRead(TodoBase):
    """Model for returning todo information"""
    id: UUID
    user_id: UUID
    status: TodoStatus
    completed: bool
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class PaginatedTodos(BaseModel):
    """Model for paginated todo responses"""
    items: List[TodoRead]
    pagination: dict


class APIResponse(BaseModel):
    """Generic API response model"""
    success: bool = True
    message: Optional[str] = None
    data: Optional[dict] = None


class APIError(BaseModel):
    """Generic API error response model"""
    success: bool = False
    message: str
    error_code: Optional[str] = None


class AICommandRequest(BaseModel):
    """Model for AI command requests"""
    command: str
    language: str = "en"


class AISuggestionRequest(BaseModel):
    """Model for AI suggestion requests"""
    type: str  # "priority", "time", "all"
    context: Optional[dict] = None


class VoiceCommandRequest(BaseModel):
    """Model for voice command requests"""
    audio_data: str  # Base64 encoded audio
    language: str = "en"