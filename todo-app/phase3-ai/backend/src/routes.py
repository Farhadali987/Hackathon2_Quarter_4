"""
API routes for Phase III with AI integration
Extending the routes with AI-specific endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
import uuid
from datetime import timedelta
import os

from .database import get_session
from .models import User
from .schemas import (
    AICommandRequest, AIVoiceCommandRequest, AICommandResponse, 
    VoiceCommandResponse, AISuggestionRequest, AISuggestionsResponse,
    APIResponse, APIError
)
from .services import ExtendedTodoService
from ...phase2_webapp.backend.src.auth import get_current_active_user


# Create the API router
router = APIRouter()

# Initialize the extended service
extended_todo_service = ExtendedTodoService()


# AI ENDPOINTS
@router.post("/ai/todos", response_model=AICommandResponse)
async def process_ai_command(
    ai_request: AICommandRequest,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Process natural language input to create or modify todos
    """
    try:
        # Process the command using the AI service
        result = await extended_todo_service.ai_service.process_natural_language_command(
            session, current_user.id, ai_request
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing AI command: {str(e)}"
        )


@router.post("/ai/voice", response_model=VoiceCommandResponse)
async def process_voice_command(
    voice_request: AIVoiceCommandRequest,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Process voice command input
    """
    try:
        # Process the voice command using the AI service
        result = await extended_todo_service.ai_service.process_voice_command(
            session, current_user.id, voice_request
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing voice command: {str(e)}"
        )


@router.get("/ai/suggestions", response_model=AISuggestionsResponse)
async def get_ai_suggestions(
    type: str = "all",
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Get AI-powered suggestions for the user
    """
    try:
        # Get suggestions using the AI service
        suggestions = await extended_todo_service.ai_service.get_intelligent_suggestions(
            session, current_user.id
        )
        
        return {
            "suggestions": suggestions,
            "user_id": str(current_user.id)
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting AI suggestions: {str(e)}"
        )


# Additional AI analytics endpoints
@router.get("/ai/interactions", response_model=List[dict])
async def get_ai_interactions(
    limit: int = 50,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Get the user's AI interaction history
    """
    try:
        from .services import AIInteractionService
        interactions = AIInteractionService.get_user_interactions(session, current_user.id, limit)
        
        return [
            {
                "id": str(interaction.id),
                "interaction_type": interaction.interaction_type,
                "input_text": interaction.input_text,
                "response": interaction.response,
                "confidence": interaction.confidence,
                "created_at": interaction.created_at.isoformat()
            }
            for interaction in interactions
        ]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving AI interactions: {str(e)}"
        )


# Include the original Phase II routes (this is pseudocode as we can't directly include them)
# In a real implementation, we would need to properly integrate the Phase II routes
# For now, we'll just note that they should be included

"""
# This would be how you include Phase II routes in a real implementation:
from ...phase2_webapp.backend.src.routes import router as phase2_router
router.include_router(phase2_router)  # This includes all the auth and todo routes from Phase II
"""

# For this implementation, we'll just make note of the routes that should exist from Phase II
# The auth and basic todo routes from Phase II are assumed to be available