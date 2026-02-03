"""AI Assistant for Todo App

This module handles the integration with OpenAI's API to process natural language
requests and convert them into specific actions on the todo application.
"""
import os
from typing import Dict, Any, Optional
from uuid import UUID
from openai import OpenAI

# Import the backend services directly instead of tools
from backend.src.services import TodoService
from backend.src.models import Todo, TodoStatus, TodoPriority
from backend.src.schemas import TodoCreate, TodoUpdate
from backend.src.database import get_session_context


class TodoAIAssistant:
    def __init__(self):
        # Only initialize OpenAI client if API key is available
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            self.client = OpenAI(api_key=api_key)
            self.openai_available = True
        else:
            print("OpenAI API key not found. Running in mock mode.")
            self.openai_available = False

    async def process_message(
        self,
        user_message: str,
        user_id: UUID,
        conversation_history: Optional[list] = None
    ) -> Dict[str, Any]:
        """
        Process a user message and return an appropriate response.

        Args:
            user_message: The message from the user
            user_id: The ID of the user
            conversation_history: Previous messages in the conversation

        Returns:
            Dictionary containing the response and any action performed
        """
        # If OpenAI is not available, use rule-based processing
        if not self.openai_available:
            return await self._process_message_mock(user_message, user_id)
        
        # Prepare the conversation history for the AI
        messages = []

        # Add system message to set the context
        messages.append({
            "role": "system",
            "content": (
                "You are a helpful assistant for a todo application. "
                "You can help users manage their tasks by adding, listing, "
                "completing, updating, or deleting tasks. "
                "Always respond in a friendly and helpful manner."
            )
        })

        # Add conversation history if available
        if conversation_history:
            messages.extend(conversation_history)

        # Add the current user message
        messages.append({
            "role": "user",
            "content": user_message
        })

        try:
            # Call the OpenAI API
            response = self.client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
                messages=messages
            )

            # Get the response message
            response_text = response.choices[0].message.content

            # For now, return the response as is
            # In a full implementation, we would parse the response to determine
            # what action to take and then execute it
            
            return {
                "response_text": response_text,
                "action_performed": "none",
                "task_details": None
            }

        except Exception as e:
            # Handle any errors in AI processing
            return {
                "response_text": "Sorry, I'm having trouble processing your request right now. Please try again later.",
                "action_performed": "error",
                "task_details": {"error": str(e)}
            }

    async def _process_message_mock(
        self,
        user_message: str,
        user_id: UUID
    ) -> Dict[str, Any]:
        """
        Mock implementation that uses rule-based processing when OpenAI is not available.
        """
        # Simple rule-based processing for demonstration
        user_message_lower = user_message.lower()
        
        if any(word in user_message_lower for word in ["add", "create", "new", "make"]):
            # This is likely a request to create a task
            # Extract the task title (simplified)
            words = user_message_lower.split()
            title_start_idx = -1
            for i, word in enumerate(words):
                if word in ["add", "create", "new", "make"]:
                    title_start_idx = i + 1
                    break
            
            title = " ".join(words[title_start_idx:]) if title_start_idx != -1 else user_message
            if not title:
                title = user_message
            
            # Create a mock task
            return {
                "response_text": f"I've created a task for you: '{title}'. (Mock response - OpenAI not configured)",
                "action_performed": "create",
                "task_details": {"title": title, "status": "created"}
            }
        elif any(word in user_message_lower for word in ["list", "show", "view", "all"]):
            # This is likely a request to list tasks
            return {
                "response_text": "Here are your tasks: (Mock response - OpenAI not configured)",
                "action_performed": "list",
                "task_details": {"tasks": []}
            }
        elif any(word in user_message_lower for word in ["complete", "done", "finish"]):
            # This is likely a request to complete a task
            return {
                "response_text": "I've marked your task as complete: (Mock response - OpenAI not configured)",
                "action_performed": "complete",
                "task_details": {"status": "completed"}
            }
        else:
            # Default response
            return {
                "response_text": f"I received your message: '{user_message}'. How can I help you with your tasks?",
                "action_performed": "none",
                "task_details": None
            }


# Create a global instance of the AI assistant
ai_assistant = TodoAIAssistant()


async def process_user_message(user_message: str, user_id: UUID, conversation_history: Optional[list] = None):
    """
    Process a user message using the AI assistant.

    Args:
        user_message: The message from the user
        user_id: The ID of the user
        conversation_history: Previous messages in the conversation

    Returns:
        Dictionary containing the response and any action performed
    """
    return await ai_assistant.process_message(user_message, user_id, conversation_history)