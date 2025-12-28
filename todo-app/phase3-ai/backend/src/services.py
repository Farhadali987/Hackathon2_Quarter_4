"""
Business logic services for Phase III with AI integration
Extending the services with AI-specific operations
"""

from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime
from uuid import UUID
import json

# Import models and schemas
from .models import User, Todo, AIInteraction, AITodoSuggestion
from .schemas import AICommandRequest, AIVoiceCommandRequest
from ...phase2_webapp.backend.src.services import TodoService, UserService

# Import AI components
from ...phase3-ai.ai_integrator import TodoAIIntegrator


class AIInteractionService:
    """
    Service class for AI interaction operations
    """
    
    @staticmethod
    async def create_interaction(
        session: Session,
        user_id: UUID,
        interaction_type: str,
        input_text: str,
        processed_command: Optional[dict] = None,
        response: Optional[str] = None,
        confidence: Optional[float] = None
    ) -> AIInteraction:
        """
        Create a new AI interaction record
        """
        interaction = AIInteraction(
            user_id=user_id,
            interaction_type=interaction_type,
            input_text=input_text,
            processed_command=json.dumps(processed_command) if processed_command else None,
            response=response,
            confidence=confidence
        )
        
        session.add(interaction)
        session.commit()
        session.refresh(interaction)
        return interaction
    
    @staticmethod
    def get_user_interactions(session: Session, user_id: UUID, limit: int = 50) -> List[AIInteraction]:
        """
        Get AI interactions for a user
        """
        return session.exec(
            select(AIInteraction)
            .where(AIInteraction.user_id == user_id)
            .order_by(AIInteraction.created_at.desc())
            .limit(limit)
        ).all()


class AITodoSuggestionService:
    """
    Service class for AI todo suggestion operations
    """
    
    @staticmethod
    async def create_suggestion(
        session: Session,
        todo_id: Optional[UUID],
        user_id: UUID,
        suggestion_type: str,
        suggested_value: str,
        confidence: float,
        rationale: Optional[str] = None,
        applied: bool = False
    ) -> AITodoSuggestion:
        """
        Create a new AI suggestion record
        """
        suggestion = AITodoSuggestion(
            todo_id=todo_id,
            user_id=user_id,
            suggestion_type=suggestion_type,
            suggested_value=suggested_value,
            confidence=confidence,
            rationale=rationale,
            applied=applied
        )
        
        session.add(suggestion)
        session.commit()
        session.refresh(suggestion)
        return suggestion
    
    @staticmethod
    def get_user_suggestions(session: Session, user_id: UUID) -> List[AITodoSuggestion]:
        """
        Get AI suggestions for a user
        """
        return session.exec(
            select(AITodoSuggestion)
            .where(AITodoSuggestion.user_id == user_id)
            .order_by(AITodoSuggestion.created_at.desc())
        ).all()


class AITodoService:
    """
    Service class that integrates AI capabilities with todo operations
    """
    
    def __init__(self):
        self.ai_integrator = TodoAIIntegrator()
    
    async def process_natural_language_command(
        self, 
        session: Session,
        user_id: UUID, 
        command_request: AICommandRequest
    ) -> dict:
        """
        Process a natural language command using AI
        """
        # Use the AI integrator to process the command
        ai_response = await self.ai_integrator.process_natural_language_command(command_request)
        
        # Create an interaction record
        await AIInteractionService.create_interaction(
            session=session,
            user_id=user_id,
            interaction_type="text_command",
            input_text=command_request.command,
            processed_command={"action": ai_response.action, "parameters": ai_response.todo},
            response=ai_response.message,
            confidence=ai_response.get('confidence', 0.8)  # Assuming confidence is in response
        )
        
        # If the action is CREATE and we have suggestions, create suggestion records
        if ai_response.action == "create" and ai_response.todo and ai_response.suggestions:
            for suggestion in ai_response.suggestions:
                await AITodoSuggestionService.create_suggestion(
                    session=session,
                    todo_id=None,  # Will be associated after todo creation
                    user_id=user_id,
                    suggestion_type=suggestion["type"],
                    suggested_value=suggestion["value"],
                    confidence=suggestion["confidence"],
                    rationale=suggestion["rationale"]
                )
        
        return ai_response
    
    async def process_voice_command(
        self, 
        session: Session,
        user_id: UUID, 
        voice_request: AIVoiceCommandRequest
    ) -> dict:
        """
        Process a voice command using AI
        """
        # Use the AI integrator to process the voice command
        ai_response = await self.ai_integrator.process_voice_command(voice_request)
        
        # Create an interaction record
        await AIInteractionService.create_interaction(
            session=session,
            user_id=user_id,
            interaction_type="voice_command",
            input_text=ai_response.transcript,
            processed_command={"action": ai_response.action, "parameters": ai_response.todo},
            response=ai_response.message,
            confidence=ai_response.get('confidence', 0.7)  # Assuming confidence is in response
        )
        
        return ai_response
    
    async def get_intelligent_suggestions(
        self,
        session: Session,
        user_id: UUID,
        todo_data: Optional[dict] = None
    ) -> List[dict]:
        """
        Get intelligent suggestions for a user
        """
        # Use the AI integrator to get suggestions
        suggestions = await self.ai_integrator.get_intelligent_suggestions(user_id, todo_data)
        
        # Create suggestion records
        for suggestion in suggestions:
            await AITodoSuggestionService.create_suggestion(
                session=session,
                todo_id=None,  # Associated with a specific todo if provided
                user_id=user_id,
                suggestion_type=suggestion["type"],
                suggested_value=suggestion["value"],
                confidence=suggestion["confidence"],
                rationale=suggestion["rationale"]
            )
        
        return suggestions


# Extended service that includes both regular and AI functionality
class ExtendedTodoService(TodoService):
    """
    Extended todo service that includes AI capabilities
    """
    
    def __init__(self):
        super().__init__()  # Initialize the parent service
        self.ai_service = AITodoService()