"""
Pydantic models for API requests and responses
Following the API specification created in the project spec
"""

from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional, List
from uuid import UUID
from .models import TodoStatus, TodoPriority


class UserBase(BaseModel):
    """Base model for user data"""
    email: str
    name: Optional[str] = None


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
    email: Optional[str] = None

    @field_validator('name')
    @classmethod
    def name_must_be_valid(cls, v):
        if v is not None and (len(v) < 2 or len(v) > 50):
            raise ValueError('Name must be between 2 and 50 characters')
        return v


class UserRead(UserBase):
    """Model for reading user data (without password)"""
    id: UUID
    role: str
    created_at: datetime
    updated_at: datetime
    last_login_at: Optional[datetime]

    class Config:
        from_attributes = True



class LoginRequest(BaseModel):
    """Model for login request"""
    email: str
    password: str

class Token(BaseModel):
    """Model for JWT token"""
    access_token: str
    token_type: str
    refresh_token: Optional[str] = None


class TokenData(BaseModel):
    """Model for token data"""
    email: Optional[str] = None


class TodoBase(BaseModel):
    """Base model for todo data"""
    title: str
    description: Optional[str] = None
    priority: Optional[TodoPriority] = TodoPriority.MEDIUM
    due_date: Optional[datetime] = None
    tags: Optional[List[str]] = []

    @field_validator('title')
    @classmethod
    def title_must_be_valid(cls, v):
        if len(v) < 1 or len(v) > 255:
            raise ValueError('Title must be between 1 and 255 characters')
        return v

    @field_validator('description')
    @classmethod
    def description_must_be_valid(cls, v):
        if v is not None and len(v) > 1000:
            raise ValueError('Description must be at most 1000 characters')
        return v

    @field_validator('tags')
    @classmethod
    def tags_must_be_valid(cls, v):
        if v is None:
            return v
        if len(v) > 10:
            raise ValueError('Maximum 10 tags allowed')
        for tag in v:
            if len(tag) > 20:
                raise ValueError('Each tag must be at most 20 characters')
        return v


class TodoCreate(TodoBase):
    """Model for creating a new todo"""
    pass


class TodoUpdate(BaseModel):
    """Model for updating an existing todo"""
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[TodoPriority] = None
    due_date: Optional[datetime] = None
    status: Optional[TodoStatus] = None
    tags: Optional[List[str]] = None

    @field_validator('title')
    @classmethod
    def title_must_be_valid(cls, v):
        if v is not None and (len(v) < 1 or len(v) > 255):
            raise ValueError('Title must be between 1 and 255 characters')
        return v

    @field_validator('description')
    @classmethod
    def description_must_be_valid(cls, v):
        if v is not None and len(v) > 1000:
            raise ValueError('Description must be at most 1000 characters')
        return v

    @field_validator('tags')
    @classmethod
    def tags_must_be_valid(cls, v):
        if v is None:
            return v
        if len(v) > 10:
            raise ValueError('Maximum 10 tags allowed')
        for tag in v:
            if len(tag) > 20:
                raise ValueError('Each tag must be at most 20 characters')
        return v


class TodoComplete(BaseModel):
    """Model for completing a todo"""
    completed: bool


class TodoRead(TodoBase):
    """Model for reading a todo"""
    id: UUID
    status: TodoStatus
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    user_id: UUID

    class Config:
        from_attributes = True


class TodoSearch(BaseModel):
    """Model for todo search parameters"""
    q: str
    limit: int = 20

    @field_validator('q')
    @classmethod
    def query_must_not_be_empty(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Search query cannot be empty')
        return v.strip()

    @field_validator('limit')
    @classmethod
    def limit_must_be_valid(cls, v):
        if v < 1 or v > 100:
            raise ValueError('Limit must be between 1 and 100')
        return v


class ProjectBase(BaseModel):
    """Base model for project data"""
    name: str
    description: Optional[str] = None
    status: str = "active"  # active, completed, cancelled
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None

    @field_validator('name')
    @classmethod
    def name_must_be_valid(cls, v):
        if len(v) < 1 or len(v) > 100:
            raise ValueError('Name must be between 1 and 100 characters')
        return v

    @field_validator('description')
    @classmethod
    def description_must_be_valid(cls, v):
        if v is not None and len(v) > 500:
            raise ValueError('Description must be at most 500 characters')
        return v

    @field_validator('status')
    @classmethod
    def status_must_be_valid(cls, v):
        valid_statuses = ["active", "completed", "cancelled"]
        if v not in valid_statuses:
            raise ValueError(f'Status must be one of: {", ".join(valid_statuses)}')
        return v


class ProjectCreate(ProjectBase):
    """Model for creating a new project"""
    pass


class ProjectUpdate(BaseModel):
    """Model for updating an existing project"""
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None

    @field_validator('name')
    @classmethod
    def name_must_be_valid(cls, v):
        if v is not None and (len(v) < 1 or len(v) > 100):
            raise ValueError('Name must be between 1 and 100 characters')
        return v

    @field_validator('description')
    @classmethod
    def description_must_be_valid(cls, v):
        if v is not None and len(v) > 500:
            raise ValueError('Description must be at most 500 characters')
        return v

    @field_validator('status')
    @classmethod
    def status_must_be_valid(cls, v):
        if v is not None:
            valid_statuses = ["active", "completed", "cancelled"]
            if v not in valid_statuses:
                raise ValueError(f'Status must be one of: {", ".join(valid_statuses)}')
        return v


class ProjectRead(ProjectBase):
    """Model for reading a project"""
    id: UUID
    created_at: datetime
    updated_at: datetime
    owner_id: UUID

    class Config:
        from_attributes = True


class PaginatedProjects(BaseModel):
    """Model for paginated project responses"""
    items: List[ProjectRead]
    pagination: dict


class PaginatedTodos(BaseModel):
    """Model for paginated todo responses"""
    items: List[TodoRead]
    pagination: dict


class AICommandRequest(BaseModel):
    """Model for AI command requests"""
    command: str
    language: str = "en"  # Default to English, supports "en" and "ur" as per spec

    @field_validator('command')
    @classmethod
    def command_must_be_valid(cls, v):
        if len(v) < 1 or len(v) > 500:
            raise ValueError('Command must be between 1 and 500 characters')
        return v

    @field_validator('language')
    @classmethod
    def language_must_be_supported(cls, v):
        supported_languages = ["en", "ur"]  # English and Urdu as per spec
        if v not in supported_languages:
            raise ValueError(f'Supported languages are: {", ".join(supported_languages)}')
        return v


class AISuggestionRequest(BaseModel):
    """Model for AI suggestion requests"""
    type: str  # "priority", "category", "time", "all"


class VoiceCommandRequest(BaseModel):
    """Model for voice command requests"""
    audio_data: str  # base64 encoded audio
    language: str = "en"

    @field_validator('audio_data')
    @classmethod
    def audio_data_must_be_valid(cls, v):
        # Basic validation for base64 format
        if len(v) < 10:  # Very short strings are unlikely to be valid base64 audio
            raise ValueError('Invalid audio data')
        return v

    @field_validator('language')
    @classmethod
    def language_must_be_supported(cls, v):
        supported_languages = ["en", "ur"]  # English and Urdu as per spec
        if v not in supported_languages:
            raise ValueError(f'Supported languages are: {", ".join(supported_languages)}')
        return v


class APIResponse(BaseModel):
    """Generic API response model"""
    data: Optional[dict] = None
    message: Optional[str] = None


class APIError(BaseModel):
    """Generic API error model"""
    error: dict
