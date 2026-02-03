"""
API route handlers for Phase III Todo AI Chatbot.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional

from database import get_db
from auth import get_current_user
from schemas_models.base_schemas import ChatRequest, ChatResponse, ErrorResponse
from schemas import AICommandRequest, AISuggestionRequest, VoiceCommandRequest, APIResponse
from service_components import ConversationService


router = APIRouter()


@router.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)):
    """Health check endpoint with database connectivity check."""
    try:
        # Test database connection
        await db.execute("SELECT 1")
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "database": "disconnected", "error": str(e)}


@router.post("/chat", response_model=ChatResponse)
async def process_message(
    request: ChatRequest,
    user_id: UUID = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Process natural language message and return AI response.
    
    Args:
        request: Chat request with message and optional conversation_id
        user_id: Authenticated user ID from JWT
        db: Database session
        
    Returns:
        ChatResponse: AI response with conversation_id and message
    """
    service = ConversationService(db)
    response = await service.process_message(
        user_id=user_id,
        message=request.message,
        conversation_id=request.conversation_id
    )
    return response


# AI ENDPOINTS
@router.post("/ai/todos", response_model=APIResponse)
async def process_ai_command(
    ai_request: AICommandRequest,
    user_id: UUID = Depends(get_current_user)
):
    """
    Process natural language input to create or modify todos
    Placeholder implementation - will be fully implemented in Phase III
    """
    # In Phase III, this will call the AI service to process the command
    # For now, return a mock response
    response_data = {
        "action": "create",  # This would be determined by the AI
        "message": f"Command '{ai_request.command}' processed for user",
        "language": ai_request.language,
        "todo_id": None,
        "confidence": 0.9,
        "explanation": "AI processed your natural language command"
    }

    return APIResponse(data=response_data)


@router.get("/ai/suggestions", response_model=APIResponse)
async def get_ai_suggestions(
    type: str = "all",
    user_id: UUID = Depends(get_current_user)
):
    """
    Get AI-powered suggestions for the user
    Placeholder implementation - will be fully implemented in Phase III
    """
    # In Phase III, this will call the AI service to generate suggestions
    # For now, return mock suggestions
    suggestions = []

    if type == "priority" or type == "all":
        suggestions.append({
            "type": "priority",
            "value": "high",
            "confidence": 0.85,
            "rationale": "Based on due date and keywords"
        })

    if type == "time" or type == "all":
        suggestions.append({
            "type": "time",
            "value": "2023-12-31T09:00:00Z",
            "confidence": 0.70,
            "rationale": "Based on user's working hours"
        })

    response_data = {
        "suggestions": suggestions,
        "user_id": str(user_id)
    }

    return APIResponse(data=response_data)


@router.post("/ai/voice", response_model=APIResponse)
async def process_voice_command(
    voice_request: VoiceCommandRequest,
    user_id: UUID = Depends(get_current_user)
):
    """
    Process voice command input
    Placeholder implementation - will be fully implemented in Phase III
    """
    # In Phase III, this will process the audio data and convert to text
    # For now, return a mock response
    response_data = {
        "transcript": "This is a mock transcription of the voice command",
        "action": "create",
        "message": f"Voice command processed in {voice_request.language} for user"
    }

    return APIResponse(data=response_data)
