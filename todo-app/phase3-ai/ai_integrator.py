"""
Integration components for Phase III: AI Todo Chatbot
Ties together all AI components: agents, NLP, MCP, voice processing
"""

import asyncio
import json
from typing import Dict, Any, Optional, List
from pydantic import BaseModel
from datetime import datetime
import uuid

# Import all the AI components we've created
from nlp.todo_agent import TodoProcessingAgent, ProcessedCommand, CommandAction
from nlp.ai_assistant import TodoAIAssistant
from backend.src.schemas import AISuggestionRequest
from enum import Enum

class SuggestionType(str, Enum):
    PRIORITY = "priority"
    TIME = "time"
    CATEGORY = "category"
    ALL = "all"
# Import voice processor components, handling potential import errors
try:
    from nlp.voice_processor import VoiceCommandAPIHandler, VoiceCommandRequest, VoiceCommandResponse
except ImportError:
    # Define dummy classes if voice processing dependencies are not available
    class VoiceCommandAPIHandler:
        pass

    class VoiceCommandRequest:
        pass

    class VoiceCommandResponse:
        pass
# Import MCP components, handling potential import errors
try:
    from mcp.mcp_server import MCPManager, ContextType
except ImportError:
    # Define dummy classes if MCP components are not available
    from enum import Enum

    class ContextType(Enum):
        USER_PROFILE = "user_profile"
        TASK_CONTEXT = "task_context"
        CONVERSATION_HISTORY = "conversation_history"

    class MCPManager:
        async def get_context(self, context_type, user_id):
            # Placeholder implementation
            return None

        async def update_context(self, context):
            # Placeholder implementation
            pass


class AICommandRequest(BaseModel):
    """Request model for AI commands (matches the backend API)"""
    command: str
    language: str = "en"  # Default to English, supports "en" and "ur" as per spec


class AICommandResponse(BaseModel):
    """Response model for AI commands"""
    action: str
    todo: Optional[Dict[str, Any]] = None
    message: str
    suggestions: Optional[List[Dict[str, Any]]] = None
    language: str = "en"


class AIVoiceCommandRequest(BaseModel):
    """Request model for AI voice commands"""
    audio_data: str  # base64 encoded audio
    language: str = "en"


class TodoAIIntegrator:
    """
    Main integrator that combines all AI components for the todo application
    """
    
    def __init__(self):
        self.todo_agent = TodoProcessingAgent()
        self.ai_assistant = TodoAIAssistant()
        self.voice_processor = VoiceCommandAPIHandler()
        self.mcp_manager = MCPManager()
        self.user_contexts = {}  # In-memory storage for user contexts during a session
    
    async def process_natural_language_command(self, request: AICommandRequest) -> AICommandResponse:
        """
        Process a natural language command and return the appropriate response
        """
        try:
            # Process the command with the todo agent
            processed_command = await self.todo_agent.process_command_with_gpt(
                request.command, 
                request.language
            )
            
            # Create response based on the action
            response = AICommandResponse(
                action=processed_command.action.value,
                message=processed_command.explanation,
                language=request.language
            )
            
            # Add parameters as the todo data if it's a create/update action
            if processed_command.action in [CommandAction.CREATE, CommandAction.UPDATE]:
                response.todo = processed_command.parameters
            
            # For CREATE actions, also provide intelligent suggestions
            if processed_command.action == CommandAction.CREATE:
                # Create a suggestion request based on the command parameters
                suggestion_request = AISuggestionRequest(
                    type=SuggestionType.ALL,
                    todo_data=processed_command.parameters
                )
                
                # Get suggestions from the AI assistant
                suggestions_response = await self.ai_assistant.get_suggestions_with_gpt(suggestion_request)
                
                # Convert suggestions to a simpler format for the response
                response.suggestions = [
                    {
                        "type": s.type.value,
                        "value": s.value,
                        "confidence": s.confidence,
                        "rationale": s.rationale
                    } for s in suggestions_response.suggestions
                ]
            
            return response
        except Exception as e:
            return AICommandResponse(
                action="error",
                message=f"Error processing command: {str(e)}",
                language=request.language
            )
    
    async def process_voice_command(self, request: AIVoiceCommandRequest) -> AICommandResponse:
        """
        Process a voice command by transcribing and then processing as natural language
        """
        try:
            # Create a voice command request for the processor
            voice_request = VoiceCommandRequest(
                audio_data=request.audio_data,
                language=request.language
            )
            
            # Process the voice command
            voice_response = await self.voice_processor.handle_voice_command(voice_request)
            
            if voice_response.action == "error":
                return AICommandResponse(
                    action="error",
                    message=voice_response.message,
                    language=request.language
                )
            
            # Now process the transcribed text with the natural language processor
            text_request = AICommandRequest(
                command=voice_response.transcript,
                language=request.language
            )
            
            return await self.process_natural_language_command(text_request)
        except Exception as e:
            return AICommandResponse(
                action="error",
                message=f"Error processing voice command: {str(e)}",
                language=request.language
            )
    
    async def get_intelligent_suggestions(self, user_id: str, todo_data: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """
        Get intelligent suggestions for a user based on their context
        """
        try:
            # Get user context from MCP
            user_context = await self.mcp_manager.get_context(ContextType.USER_PROFILE, user_id)
            
            # Create a suggestion request
            suggestion_request = AISuggestionRequest(
                type=SuggestionType.ALL,
                todo_data=todo_data,
                user_context=user_context.data if user_context else None
            )
            
            # Get suggestions from the AI assistant
            suggestions_response = await self.ai_assistant.get_suggestions_with_gpt(suggestion_request)
            
            # Convert to a simpler format
            return [
                {
                    "type": s.type.value,
                    "value": s.value,
                    "confidence": s.confidence,
                    "rationale": s.rationale
                } for s in suggestions_response.suggestions
            ]
        except Exception as e:
            print(f"Error getting suggestions: {e}")
            return []
    
    async def update_user_context(self, user_id: str, context_type: ContextType, data: Dict[str, Any]):
        """
        Update user context via MCP
        """
        try:
            # Get existing context
            context = await self.mcp_manager.get_context(context_type, user_id)
            
            if context:
                # Update the context data
                context.data.update(data)
                context.updated_at = datetime.now()
                
                # Save the updated context
                await self.mcp_manager.update_context(context)
            else:
                # Create new context if it doesn't exist
                from .mcp.mcp_server import MCPContext
                new_context = MCPContext(
                    id=f"{context_type.value}_{user_id}",
                    type=context_type,
                    data=data,
                    created_at=datetime.now(),
                    updated_at=datetime.now()
                )
                await self.mcp_manager.update_context(new_context)
        except Exception as e:
            print(f"Error updating user context: {e}")
    
    async def execute_todo_operation(self, action: str, user_id: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a todo operation using MCP tasks
        """
        try:
            # Add user ID to parameters
            params = parameters.copy()
            params["user_id"] = user_id
            
            if action == "create":
                result = await self.mcp_manager.execute_task("create-todo", params)
            elif action == "update":
                result = await self.mcp_manager.execute_task("update-todo", params)
            elif action in ["complete", "delete", "search", "list"]:
                # For other operations, we would need to implement the corresponding tasks
                # For now, return a placeholder response
                result = {"result": f"{action} operation placeholder", "parameters": params}
            else:
                return {"result": "error", "message": f"Unknown action: {action}"}
            
            # Update user context with the operation
            await self.update_user_context(
                user_id, 
                ContextType.USER_PROFILE, 
                {"last_ai_interaction": datetime.now().isoformat()}
            )
            
            return result
        except Exception as e:
            return {"result": "error", "message": str(e)}
    
    async def process_multimodal_command(
        self, 
        text: Optional[str] = None, 
        audio_data: Optional[str] = None, 
        image_data: Optional[str] = None,  # Future enhancement
        user_id: str = "anonymous",
        language: str = "en"
    ) -> AICommandResponse:
        """
        Process a multimodal command that might include text, audio, and other inputs
        """
        try:
            command_text = ""
            
            # Process audio if provided
            if audio_data:
                voice_request = VoiceCommandRequest(audio_data=audio_data, language=language)
                voice_response = await self.voice_processor.handle_voice_command(voice_request)
                command_text = voice_response.transcript
            elif text:
                command_text = text
            else:
                return AICommandResponse(
                    action="error",
                    message="No input provided",
                    language=language
                )
            
            # Process the command text
            ai_request = AICommandRequest(command=command_text, language=language)
            return await self.process_natural_language_command(ai_request)
        except Exception as e:
            return AICommandResponse(
                action="error",
                message=f"Error processing multimodal command: {str(e)}",
                language=language
            )


# Example usage and testing
async def main():
    # Initialize the AI integrator
    ai_integrator = TodoAIIntegrator()
    
    print("Testing natural language command processing...")
    
    # Test 1: Natural language command
    request1 = AICommandRequest(
        command="Add a high priority task to buy groceries tomorrow",
        language="en"
    )
    
    response1 = await ai_integrator.process_natural_language_command(request1)
    print(f"Response: {response1}")
    
    print("\n" + "="*50 + "\n")
    
    # Test 2: Get intelligent suggestions
    suggestions = await ai_integrator.get_intelligent_suggestions(
        user_id="user123",
        todo_data={"title": "Prepare presentation", "description": "For the board meeting"}
    )
    print(f"Suggestions: {suggestions}")
    
    print("\n" + "="*50 + "\n")
    
    # Test 3: Simulate a complete operation via MCP
    task_result = await ai_integrator.execute_todo_operation(
        action="create",
        user_id="user123",
        parameters={
            "title": "Test todo from AI",
            "description": "Created through AI command",
            "priority": "medium"
        }
    )
    print(f"MCP Task Result: {task_result}")


if __name__ == "__main__":
    asyncio.run(main())