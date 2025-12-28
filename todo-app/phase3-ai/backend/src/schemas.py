"""
Pydantic schemas for Phase III with AI integration
Extending the schemas with AI-specific request/response models
"""

from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime
from typing import Optional, List
from uuid import UUID

# Import base models from Phase II schemas to avoid duplication
from ...phase2_webapp.backend.src.schemas import (
    UserBase, UserCreate, UserUpdate, UserRead,
    Token, TokenData,
    TodoBase, TodoCreate, TodoUpdate, TodoComplete, TodoRead, TodoSearch, 
    PaginatedTodos
)


# AI-specific request/response models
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
    todo_data: Optional[dict] = None
    user_context: Optional[dict] = None


class AIVoiceCommandRequest(BaseModel):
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


class AICommandResponse(BaseModel):
    """Model for AI command responses"""
    action: str
    todo: Optional[dict] = None
    message: str
    suggestions: Optional[List[dict]] = None
    language: str = "en"


class VoiceCommandResponse(BaseModel):
    """Model for voice command responses"""
    transcript: str
    action: str
    todo: Optional[dict] = None
    message: str


class Suggestion(BaseModel):
    """Model for individual AI suggestion"""
    type: str
    value: str
    confidence: float
    rationale: str


class AISuggestionsResponse(BaseModel):
    """Model for AI suggestions response"""
    suggestions: List[Suggestion]
    user_id: Optional[str] = None


class APIResponse(BaseModel):
    """Generic API response model"""
    data: Optional[dict] = None
    message: Optional[str] = None


class APIError(BaseModel):
    """Generic API error model"""
    error: dict