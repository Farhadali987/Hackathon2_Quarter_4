"""
Service components for conversation management in the Todo Application
"""

import sys
import os

# Add the project root to the Python path to enable imports
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Temporarily remove the local agents directory from the path to allow importing from the installed package
local_agents_path = os.path.join(os.path.dirname(__file__), 'agents')
if local_agents_path in sys.path:
    sys.path.remove(local_agents_path)

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from datetime import datetime

from models import Conversation, Message
from schemas_models.base_schemas import ChatResponse
from local_agents.chat_agent import ChatAgent


class ConversationService:
    """Service for managing conversations and orchestrating AI agent."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.agent = ChatAgent()

    async def process_message(
        self,
        user_id: UUID,
        message: str,
        conversation_id: UUID = None
    ) -> ChatResponse:
        """
        Process user message and generate AI response using OpenAI agent.

        Args:
            user_id: User ID
            message: User's message
            conversation_id: Optional existing conversation ID

        Returns:
            ChatResponse: AI response with conversation_id
        """
        try:
            # Get or create conversation
            if conversation_id:
                conversation = await self.db.get(Conversation, conversation_id)
                if not conversation or str(conversation.user_id) != str(user_id):
                    raise ValueError("Conversation not found or does not belong to user")
            else:
                conversation = Conversation(user_id=user_id)
                self.db.add(conversation)
                await self.db.flush()

            # Fetch conversation history
            conversation_history = []
            if conversation.id:
                conversation_history = await self.db.execute(
                    select(Message).where(
                        Message.conversation_id == conversation.id
                    ).order_by(Message.created_at)
                )
                conversation_history = conversation_history.scalars().all()

            # Store user message
            user_msg = Message(
                conversation_id=conversation.id,
                user_id=user_id,
                role="user",
                content=message
            )
            self.db.add(user_msg)

            # Process with AI agent
            try:
                # Connect to MCP server if not connected
                await self.agent.connect()

                ai_result = await self.agent.process_message(
                    user_id=user_id,
                    message=message,
                    conversation_history=conversation_history
                )

                ai_response = ai_result.get("response", "I'm sorry, I couldn't process your request.")

            except Exception as e:
                ai_response = f"I encountered an error while processing your request: {str(e)}"
            finally:
                try:
                    await self.agent.disconnect()
                except:
                    pass

            # Store AI response
            ai_msg = Message(
                conversation_id=conversation.id,
                user_id=user_id,
                role="assistant",
                content=ai_response
            )
            self.db.add(ai_msg)

            await self.db.commit()

            return ChatResponse(
                conversation_id=conversation.id,
                message=ai_response,
                timestamp=datetime.utcnow()
            )

        except Exception as e:
            await self.db.rollback()
            raise e

    async def get_conversation_history(
        self,
        user_id: UUID,
        conversation_id: UUID
    ) -> None:  # Placeholder for now
        """
        Get conversation history for a user.

        Args:
            user_id: User ID
            conversation_id: Conversation ID

        Returns:
            Conversation with messages or None
        """
        pass

    async def list_conversations(
        self,
        user_id: UUID,
        limit: int = 50
    ) -> list:  # Placeholder for now
        """
        List recent conversations for a user.

        Args:
            user_id: User ID
            limit: Maximum to return

        Returns:
            List of conversations
        """
        pass