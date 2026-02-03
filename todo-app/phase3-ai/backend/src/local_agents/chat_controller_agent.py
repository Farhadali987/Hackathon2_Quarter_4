"""
Specialized Chat Controller Agent for the Todo Application
Manages conversation flow between frontend and backend with advanced AI integration
"""

import asyncio
import json
import uuid
from datetime import datetime
from typing import Dict, Any, Optional, List
from enum import Enum
from pydantic import BaseModel, Field
from sqlmodel import Session, select
from models import User, Conversation, ChatMessage as DBChatMessage
from database import get_db, AsyncSessionLocal
from nlp.todo_agent import TodoProcessingAgent
from nlp.voice_processor import VoiceCommandProcessor, VoiceCommandResponse
from services.todo_service import TodoService
from services.user_service import UserService


class MessageType(str, Enum):
    TEXT = "text"
    VOICE = "voice"
    SYSTEM = "system"


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class ChatMessageModel(BaseModel):
    """Model representing a single chat message"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    role: MessageRole
    content: str
    type: MessageType = MessageType.TEXT
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)


class ConversationState(BaseModel):
    """Model representing the state of a conversation"""
    conversation_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    messages: List[ChatMessageModel] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    active: bool = True
    context: Dict[str, Any] = Field(default_factory=dict)  # Store conversation context


class ChatResponse(BaseModel):
    """Model for chat responses"""
    message: str
    action_taken: str
    data: Optional[Dict[str, Any]] = None
    confidence: float = 1.0
    conversation_id: str
    timestamp: datetime = Field(default_factory=datetime.now)


class ChatControllerAgent:
    """
    Specialized Chat Controller Agent that manages conversation flow between frontend and backend
    Implements advanced AI processing, conversation state management, and persistent storage
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.todo_agent = TodoProcessingAgent()
        self.voice_processor = VoiceCommandProcessor()
        self.conversation_contexts = {}  # In-memory cache for active conversations

    def create_conversation(self, user_id: str) -> ConversationState:
        """Create a new conversation for a user"""
        # Create a new conversation in the database
        db_conversation = Conversation(
            user_id=uuid.UUID(user_id),
            title="New Conversation",
            is_active=True
        )
        self.db_session.add(db_conversation)
        self.db_session.commit()
        self.db_session.refresh(db_conversation)

        # Create the conversation state
        conversation = ConversationState(
            conversation_id=str(db_conversation.id),
            user_id=user_id,
            context={
                "user_preferences": {},
                "current_context": {},
                "conversation_history_summary": ""
            }
        )
        
        # Cache the conversation in memory
        self.conversation_contexts[conversation.conversation_id] = conversation
        
        return conversation

    def get_conversation(self, conversation_id: str) -> Optional[ConversationState]:
        """Retrieve a conversation by ID from cache or database"""
        # First check in-memory cache
        if conversation_id in self.conversation_contexts:
            return self.conversation_contexts[conversation_id]
        
        # Get conversation from database
        db_conversation = self.db_session.exec(
            select(Conversation).where(Conversation.id == uuid.UUID(conversation_id))
        ).first()

        if not db_conversation:
            return None

        # Get messages for this conversation
        db_messages = self.db_session.exec(
            select(DBChatMessage).where(DBChatMessage.conversation_id == uuid.UUID(conversation_id))
        ).all()

        # Convert database messages to our model
        messages = []
        for db_msg in db_messages:
            message = ChatMessageModel(
                id=str(db_msg.id),
                role=MessageRole(db_msg.role),
                content=db_msg.content,
                type=MessageType(db_msg.message_type),
                timestamp=db_msg.created_at,
                metadata=db_msg.metadata or {}
            )
            messages.append(message)

        # Create conversation state
        conversation = ConversationState(
            conversation_id=str(db_conversation.id),
            user_id=str(db_conversation.user_id),
            messages=messages,
            created_at=db_conversation.created_at,
            updated_at=db_conversation.updated_at,
            active=db_conversation.is_active,
            context={}  # Load context from metadata if needed
        )

        # Cache the conversation in memory
        self.conversation_contexts[conversation.conversation_id] = conversation
        
        return conversation

    def add_message_to_conversation(self, conversation_id: str, message: ChatMessageModel) -> ConversationState:
        """Add a message to a conversation"""
        # Add message to database
        db_message = DBChatMessage(
            conversation_id=uuid.UUID(conversation_id),
            role=message.role.value,
            content=message.content,
            message_type=message.type.value,
            metadata=message.metadata
        )
        self.db_session.add(db_message)
        self.db_session.commit()

        # Update conversation timestamp
        db_conversation = self.db_session.exec(
            select(Conversation).where(Conversation.id == uuid.UUID(conversation_id))
        ).first()

        if db_conversation:
            db_conversation.updated_at = datetime.now()
            self.db_session.add(db_conversation)
            self.db_session.commit()

        # Update cached conversation if it exists
        if conversation_id in self.conversation_contexts:
            cached_conv = self.conversation_contexts[conversation_id]
            cached_conv.messages.append(message)
            cached_conv.updated_at = datetime.now()

        # Return updated conversation state
        return self.get_conversation(conversation_id)

    def _update_conversation_context(self, conversation: ConversationState, message: ChatMessageModel):
        """Update the conversation context based on the message"""
        # Update user preferences if mentioned
        if message.role == MessageRole.USER:
            # Simple context extraction - in a real implementation, this would be more sophisticated
            if "urgent" in message.content.lower() or "asap" in message.content.lower():
                conversation.context["current_priority"] = "high"
            elif "low" in message.content.lower() or "later" in message.content.lower():
                conversation.context["current_priority"] = "low"

            # Update context with recent message for continuity
            conversation.context["last_user_message"] = message.content
            conversation.context["last_message_time"] = message.timestamp.isoformat()

    def _get_user_context(self, user_id: str) -> Dict[str, Any]:
        """Get user-specific context for personalization"""
        # Retrieve user's existing todos to provide context
        user_todos = TodoService.list_todos(
            session=self.db_session,
            user_id=uuid.UUID(user_id),
            status=None,
            priority=None,
            due_date_from=None,
            due_date_to=None,
            search=None,
            sort="created_at:desc",
            page=1,
            limit=10
        )

        # Create a summary of user's current todos
        todo_summary = {
            "total_count": len(user_todos),
            "pending_count": len([t for t in user_todos if t.status.value == "pending"]),
            "in_progress_count": len([t for t in user_todos if t.status.value == "in-progress"]),
            "recent_titles": [t.title for t in user_todos[:5]],
            "common_tags": self._extract_common_tags(user_todos)
        }

        return {
            "todo_summary": todo_summary,
            "preferences": {}  # Could come from user profile
        }

    def _extract_common_tags(self, todos: List) -> List[str]:
        """Extract common tags from user's todos"""
        all_tags = []
        for todo in todos:
            if hasattr(todo, 'tags') and todo.tags:
                all_tags.extend(todo.tags)

        # Count tag frequencies and return top 5
        from collections import Counter
        tag_counts = Counter(all_tags)
        return [tag for tag, _ in tag_counts.most_common(5)]

    async def process_message(self, conversation_id: str, user_id: str, message_content: str,
                             message_type: MessageType = MessageType.TEXT) -> ChatResponse:
        """
        Process a message from the user and return an appropriate response
        Routes to appropriate AI processing components based on message type and content
        """
        # Get or create conversation
        conversation = self.get_conversation(conversation_id)
        if not conversation:
            conversation = self.create_conversation(user_id)
            conversation_id = conversation.conversation_id

        # Add user message to conversation
        user_message = ChatMessageModel(
            role=MessageRole.USER,
            content=message_content,
            type=message_type
        )
        self.add_message_to_conversation(conversation_id, user_message)

        # Get user context for personalization
        user_context = self._get_user_context(user_id)

        # Process the message based on type
        if message_type == MessageType.VOICE:
            # Process as voice command
            response = await self._process_voice_command(message_content, user_id, user_context)
        else:
            # Process as text command
            response = await self._process_text_command(message_content, user_id, user_context, conversation)

        # Add assistant response to conversation
        assistant_message = ChatMessageModel(
            role=MessageRole.ASSISTANT,
            content=response.message,
            type=MessageType.TEXT,
            metadata={
                "action_taken": response.action_taken,
                "data": response.data
            }
        )
        self.add_message_to_conversation(conversation_id, assistant_message)

        # Update response with conversation ID
        response.conversation_id = conversation_id

        return response

    async def _process_voice_command(self, command: str, user_id: str, user_context: Dict[str, Any]) -> ChatResponse:
        """Process a voice command using the voice processor"""
        try:
            # Create a mock voice request object
            class MockVoiceRequest:
                def __init__(self, audio_data):
                    self.audio_data = audio_data

            voice_request = MockVoiceRequest(audio_data=command)  # In real implementation, this would be actual audio data
            response: VoiceCommandResponse = await self.voice_processor.process_voice_command(voice_request)

            if response.action != "error":
                # Process the command further based on the voice processor's interpretation
                processed_cmd = await self.todo_agent.process_command_with_gpt(response.transcript)
                result = await self._execute_command(processed_cmd, user_id)

                return ChatResponse(
                    message=result.get("message", response.message),
                    action_taken=result.get("action", response.action),
                    data=result,
                    confidence=getattr(response, 'confidence', 1.0),
                    conversation_id=""
                )
            else:
                return ChatResponse(
                    message=response.message,
                    action_taken="error",
                    data={"error": response.message},
                    confidence=0.0,
                    conversation_id=""
                )
        except Exception as e:
            return ChatResponse(
                message=f"Error processing voice command: {str(e)}",
                action_taken="error",
                data={"error": str(e)},
                confidence=0.0,
                conversation_id=""
            )

    async def _process_text_command(self, command: str, user_id: str,
                                   user_context: Dict[str, Any],
                                   conversation: ConversationState) -> ChatResponse:
        """Process a text command using the todo agent"""
        try:
            # Process the command with GPT for better understanding
            processed_cmd = await self.todo_agent.process_command_with_gpt(command)

            # Execute the command
            result = await self._execute_command(processed_cmd, user_id, conversation)

            return ChatResponse(
                message=result.get("message", f"Processed command: {command}"),
                action_taken=processed_cmd.action.value,
                data=result,
                confidence=processed_cmd.confidence,
                conversation_id=""
            )
        except Exception as e:
            return ChatResponse(
                message=f"Error processing command: {str(e)}",
                action_taken="error",
                data={"error": str(e)},
                confidence=0.0,
                conversation_id=""
            )

    async def _execute_command(self, processed_cmd, user_id: str, conversation: Optional[ConversationState] = None) -> Dict[str, Any]:
        """Execute the processed command against the todo service"""
        from schemas import TodoCreate, TodoUpdate, TodoPriority, TodoStatus

        user_uuid = uuid.UUID(user_id)

        if processed_cmd.action.value == "create":
            # Create a new todo
            title = processed_cmd.parameters.get("title", "Untitled Task")
            description = processed_cmd.parameters.get("description", "")

            # Map priority
            priority_str = processed_cmd.parameters.get("priority", "medium")
            try:
                priority = TodoPriority(priority_str)
            except ValueError:
                priority = TodoPriority.MEDIUM

            # Parse due date if provided
            due_date = None
            if processed_cmd.parameters.get("due_date"):
                try:
                    from datetime import datetime
                    due_date = datetime.fromisoformat(processed_cmd.parameters["due_date"].replace('Z', '+00:00'))
                except ValueError:
                    pass  # Keep due_date as None if parsing fails

            # Create the todo
            todo_create = TodoCreate(
                title=title,
                description=description,
                priority=priority,
                due_date=due_date,
                tags=processed_cmd.parameters.get("tags", [])
            )

            created_todo = TodoService.create_todo(self.db_session, todo_create, user_uuid)

            return {
                "action": "create",
                "message": f"Created todo: {created_todo.title}",
                "todo_id": str(created_todo.id),
                "confidence": processed_cmd.confidence,
                "explanation": processed_cmd.explanation
            }

        elif processed_cmd.action.value == "update":
            # Update an existing todo
            if "id" in processed_cmd.parameters:
                todo_id = uuid.UUID(processed_cmd.parameters["id"])

                # Prepare update parameters
                update_params = {}

                if "title" in processed_cmd.parameters:
                    update_params["title"] = processed_cmd.parameters["title"]
                if "description" in processed_cmd.parameters:
                    update_params["description"] = processed_cmd.parameters["description"]
                if "priority" in processed_cmd.parameters:
                    try:
                        update_params["priority"] = TodoPriority(processed_cmd.parameters["priority"])
                    except ValueError:
                        pass  # Skip if invalid priority
                if "due_date" in processed_cmd.parameters:
                    try:
                        from datetime import datetime
                        due_date = datetime.fromisoformat(processed_cmd.parameters["due_date"].replace('Z', '+00:00'))
                        update_params["due_date"] = due_date
                    except ValueError:
                        pass  # Skip if date parsing fails
                if "status" in processed_cmd.parameters:
                    try:
                        update_params["status"] = TodoStatus(processed_cmd.parameters["status"])
                    except ValueError:
                        pass  # Skip if invalid status

                # Create TodoUpdate object
                todo_update = TodoUpdate(**update_params)

                # Update the todo
                updated_todo = TodoService.update_todo(self.db_session, todo_id, user_uuid, todo_update)

                if updated_todo:
                    return {
                        "action": "update",
                        "message": f"Updated todo: {updated_todo.title}",
                        "todo_id": str(updated_todo.id),
                        "confidence": processed_cmd.confidence,
                        "explanation": processed_cmd.explanation
                    }
                else:
                    return {
                        "action": "error",
                        "message": "Todo not found or does not belong to the authenticated user",
                        "error_code": "TODO_NOT_FOUND"
                    }
            else:
                return {
                    "action": "error",
                    "message": "Todo ID is required for update action",
                    "error_code": "MISSING_ID"
                }

        elif processed_cmd.action.value == "complete":
            # Complete an existing todo
            if "id" in processed_cmd.parameters:
                todo_id = uuid.UUID(processed_cmd.parameters["id"])

                # Complete the todo
                completed_todo = TodoService.complete_todo(self.db_session, todo_id, user_uuid, True)

                if completed_todo:
                    return {
                        "action": "complete",
                        "message": f"Completed todo: {completed_todo.title}",
                        "todo_id": str(completed_todo.id),
                        "confidence": processed_cmd.confidence,
                        "explanation": processed_cmd.explanation
                    }
                else:
                    return {
                        "action": "error",
                        "message": "Todo not found or does not belong to the authenticated user",
                        "error_code": "TODO_NOT_FOUND"
                    }
            else:
                return {
                    "action": "error",
                    "message": "Todo ID is required for complete action",
                    "error_code": "MISSING_ID"
                }

        elif processed_cmd.action.value == "delete":
            # Delete an existing todo
            if "id" in processed_cmd.parameters:
                todo_id = uuid.UUID(processed_cmd.parameters["id"])

                # Delete the todo
                success = TodoService.delete_todo(self.db_session, todo_id, user_uuid)

                if success:
                    return {
                        "action": "delete",
                        "message": "Todo deleted successfully",
                        "todo_id": str(todo_id),
                        "confidence": processed_cmd.confidence,
                        "explanation": processed_cmd.explanation
                    }
                else:
                    return {
                        "action": "error",
                        "message": "Todo not found or does not belong to the authenticated user",
                        "error_code": "TODO_NOT_FOUND"
                    }
            else:
                return {
                    "action": "error",
                    "message": "Todo ID is required for delete action",
                    "error_code": "MISSING_ID"
                }

        elif processed_cmd.action.value == "search":
            # Search for todos
            search_query = processed_cmd.parameters.get("search", "all")

            # Search todos
            todos = TodoService.search_todos(self.db_session, user_uuid, search_query, limit=10)

            todo_list = []
            for todo in todos:
                todo_dict = {
                    "id": str(todo.id),
                    "title": todo.title,
                    "description": todo.description,
                    "status": todo.status.value,
                    "priority": todo.priority.value,
                    "due_date": todo.due_date.isoformat() if todo.due_date else None,
                    "tags": todo.tags if hasattr(todo, 'tags') else [],
                    "created_at": todo.created_at.isoformat() if hasattr(todo, 'created_at') else None
                }
                todo_list.append(todo_dict)

            return {
                "action": "search",
                "message": f"Found {len(todo_list)} todos matching your search",
                "results": todo_list,
                "search_query": search_query,
                "confidence": processed_cmd.confidence,
                "explanation": processed_cmd.explanation
            }

        else:
            # Default to create action
            todo_create = TodoCreate(
                title=processed_cmd.parameters.get("title", "New Task"),
                priority=TodoPriority.MEDIUM
            )

            created_todo = TodoService.create_todo(self.db_session, todo_create, user_uuid)

            return {
                "action": "create",
                "message": f"Created todo: {created_todo.title}",
                "todo_id": str(created_todo.id),
                "confidence": processed_cmd.confidence,
                "explanation": processed_cmd.explanation
            }

    def get_conversation_history(self, conversation_id: str, limit: int = 50) -> List[ChatMessageModel]:
        """Get the conversation history for a specific conversation"""
        # Get messages from database
        db_messages = self.db_session.exec(
            select(DBChatMessage)
            .where(DBChatMessage.conversation_id == uuid.UUID(conversation_id))
            .order_by(DBChatMessage.created_at.desc())
            .limit(limit)
        ).all()

        # Convert database messages to our model
        messages = []
        for db_msg in reversed(db_messages):  # Reverse to get chronological order
            message = ChatMessageModel(
                id=str(db_msg.id),
                role=MessageRole(db_msg.role),
                content=db_msg.content,
                type=MessageType(db_msg.message_type),
                timestamp=db_msg.created_at,
                metadata=db_msg.metadata or {}
            )
            messages.append(message)

        return messages

    def end_conversation(self, conversation_id: str) -> bool:
        """End a conversation and mark it as inactive"""
        # Update conversation in database
        db_conversation = self.db_session.exec(
            select(Conversation).where(Conversation.id == uuid.UUID(conversation_id))
        ).first()

        if not db_conversation:
            return False

        db_conversation.is_active = False
        db_conversation.updated_at = datetime.now()
        self.db_session.add(db_conversation)
        self.db_session.commit()

        # Remove from cache
        if conversation_id in self.conversation_contexts:
            del self.conversation_contexts[conversation_id]

        return True

    def cleanup_expired_conversations(self, max_age_hours: int = 24):
        """Clean up expired conversations from the cache"""
        current_time = datetime.now()
        expired_convs = []
        
        for conv_id, conv_state in self.conversation_contexts.items():
            if (current_time - conv_state.updated_at).total_seconds() > (max_age_hours * 3600):
                expired_convs.append(conv_id)
        
        for conv_id in expired_convs:
            del self.conversation_contexts[conv_id]