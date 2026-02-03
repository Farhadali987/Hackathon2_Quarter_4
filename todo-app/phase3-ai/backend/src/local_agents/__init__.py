"""
Main Agents Module for the Todo Application
Provides centralized access to all specialized agents
"""

from .chat_controller_agent import ChatControllerAgent
from .chatkit_todo_ui_generator import ChatKitTodoUIGenerator
from .todo_backend_agent import TodoBackendAgent


class AgentsManager:
    """
    Centralized manager for all specialized agents in the Todo Application
    Provides unified access to chat control, UI generation, and backend operations
    """
    
    def __init__(self, db_session):
        self.db_session = db_session
        self.chat_controller_agent = ChatControllerAgent(db_session)
        self.chatkit_todo_ui_generator = ChatKitTodoUIGenerator()
        self.todo_backend_agent = TodoBackendAgent(db_session)
    
    def get_agent(self, agent_name: str):
        """
        Get a specific agent by name
        """
        agents = {
            'chat_controller': self.chat_controller_agent,
            'ui_generator': self.chatkit_todo_ui_generator,
            'backend_agent': self.todo_backend_agent
        }
        
        return agents.get(agent_name)
    
    async def process_user_command(self, 
                                 user_id: str, 
                                 command: str, 
                                 conversation_id: str = None,
                                 message_type: str = "text") -> dict:
        """
        Process a user command through the appropriate agents
        """
        # First, try to process with the backend agent using natural language
        result = await self.todo_backend_agent.process_natural_language_command(
            command=command,
            user_id=user_id
        )
        
        if result.success:
            # If successful, also process through chat controller for conversation management
            chat_result = await self.chat_controller_agent.process_message(
                conversation_id=conversation_id or "",
                user_id=user_id,
                message_content=command,
                message_type=message_type
            )
            
            return {
                "backend_result": result,
                "chat_result": chat_result,
                "success": True
            }
        else:
            # If backend processing failed, try chat controller directly
            chat_result = await self.chat_controller_agent.process_message(
                conversation_id=conversation_id or "",
                user_id=user_id,
                message_content=command,
                message_type=message_type
            )
            
            return {
                "chat_result": chat_result,
                "success": True,
                "backend_error": result.error
            }
    
    def generate_chat_ui(self, 
                        conversation_context: dict, 
                        user_preferences: dict = None) -> dict:
        """
        Generate UI components based on conversation context
        """
        return self.chatkit_todo_ui_generator.generate_dynamic_ui_from_context(
            conversation_context=conversation_context,
            user_preferences=user_preferences
        )
    
    def get_user_statistics(self, user_id: str) -> dict:
        """
        Get comprehensive user statistics
        """
        return self.todo_backend_agent.get_user_statistics(user_id)
    
    def cleanup_resources(self):
        """
        Cleanup resources used by agents
        """
        # Cleanup expired conversations in chat controller
        self.chat_controller_agent.cleanup_expired_conversations()
        
        # Cleanup old conversations in backend
        deleted_count = self.todo_backend_agent.cleanup_old_conversations()
        
        return {
            "expired_conversations_cleaned": len(self.chat_controller_agent.conversation_contexts),
            "old_conversations_deleted": deleted_count
        }