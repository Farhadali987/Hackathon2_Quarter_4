"""
Specialized Todo Backend Agent for the Todo Application
Manages all backend operations for the AI-powered todo system
"""

import asyncio
import json
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
from enum import Enum
from pydantic import BaseModel, Field
from sqlmodel import Session, select
from models import User, Todo, TodoStatus, TodoPriority, Conversation, ChatMessage as DBChatMessage
from database import get_session
from services_models.todo_service import TodoService
from services_models.user_service import UserService
from services_models.chat_controller import ChatController
from nlp.todo_agent import TodoProcessingAgent
from nlp.voice_processor import VoiceCommandProcessor
from schemas import TodoCreate, TodoUpdate


class BackendOperation(str, Enum):
    CREATE_TODO = "create_todo"
    UPDATE_TODO = "update_todo"
    COMPLETE_TODO = "complete_todo"
    DELETE_TODO = "delete_todo"
    SEARCH_TODOS = "search_todos"
    GET_USER_PROFILE = "get_user_profile"
    UPDATE_USER_PROFILE = "update_user_profile"
    PROCESS_CHAT_MESSAGE = "process_chat_message"
    GENERATE_AI_SUGGESTIONS = "generate_ai_suggestions"


class OperationResult(BaseModel):
    """Model for backend operation results"""
    success: bool
    operation: BackendOperation
    data: Optional[Dict[str, Any]] = None
    message: str = ""
    error: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)


class TodoBackendAgent:
    """
    Specialized Backend Agent that manages all backend operations for the AI-powered todo system
    Handles todo CRUD operations, user management, AI processing, and conversation management
    """

    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.todo_service = TodoService
        self.user_service = UserService
        self.chat_controller = ChatController(db_session)
        self.todo_agent = TodoProcessingAgent()
        self.voice_processor = VoiceCommandProcessor()

    async def execute_operation(self, operation: BackendOperation, params: Dict[str, Any]) -> OperationResult:
        """
        Execute a backend operation based on the operation type and parameters
        """
        try:
            if operation == BackendOperation.CREATE_TODO:
                return await self._create_todo(params)
            elif operation == BackendOperation.UPDATE_TODO:
                return await self._update_todo(params)
            elif operation == BackendOperation.COMPLETE_TODO:
                return await self._complete_todo(params)
            elif operation == BackendOperation.DELETE_TODO:
                return await self._delete_todo(params)
            elif operation == BackendOperation.SEARCH_TODOS:
                return await self._search_todos(params)
            elif operation == BackendOperation.GET_USER_PROFILE:
                return await self._get_user_profile(params)
            elif operation == BackendOperation.UPDATE_USER_PROFILE:
                return await self._update_user_profile(params)
            elif operation == BackendOperation.PROCESS_CHAT_MESSAGE:
                return await self._process_chat_message(params)
            elif operation == BackendOperation.GENERATE_AI_SUGGESTIONS:
                return await self._generate_ai_suggestions(params)
            else:
                return OperationResult(
                    success=False,
                    operation=operation,
                    error=f"Unknown operation: {operation}",
                    message="Invalid operation specified"
                )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=operation,
                error=str(e),
                message=f"Error executing operation: {str(e)}"
            )

    async def _create_todo(self, params: Dict[str, Any]) -> OperationResult:
        """Create a new todo item"""
        try:
            user_id = uuid.UUID(params["user_id"])
            
            # Create TodoCreate object from parameters
            todo_create = TodoCreate(
                title=params.get("title", "Untitled Task"),
                description=params.get("description", ""),
                priority=TodoPriority(params.get("priority", "medium")),
                due_date=params.get("due_date"),
                tags=params.get("tags", [])
            )
            
            # Create the todo using the service
            created_todo = self.todo_service.create_todo(
                session=self.db_session,
                todo_create=todo_create,
                user_id=user_id
            )
            
            return OperationResult(
                success=True,
                operation=BackendOperation.CREATE_TODO,
                data={
                    "todo_id": str(created_todo.id),
                    "title": created_todo.title,
                    "status": created_todo.status.value,
                    "priority": created_todo.priority.value
                },
                message=f"Successfully created todo: {created_todo.title}"
            )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.CREATE_TODO,
                error=str(e),
                message=f"Failed to create todo: {str(e)}"
            )

    async def _update_todo(self, params: Dict[str, Any]) -> OperationResult:
        """Update an existing todo item"""
        try:
            todo_id = uuid.UUID(params["todo_id"])
            user_id = uuid.UUID(params["user_id"])
            
            # Prepare update parameters
            update_params = {}
            if "title" in params:
                update_params["title"] = params["title"]
            if "description" in params:
                update_params["description"] = params["description"]
            if "priority" in params:
                update_params["priority"] = TodoPriority(params["priority"])
            if "due_date" in params:
                update_params["due_date"] = params["due_date"]
            if "status" in params:
                update_params["status"] = TodoStatus(params["status"])
            
            # Create TodoUpdate object
            todo_update = TodoUpdate(**update_params)
            
            # Update the todo using the service
            updated_todo = self.todo_service.update_todo(
                session=self.db_session,
                todo_id=todo_id,
                user_id=user_id,
                todo_update=todo_update
            )
            
            if updated_todo:
                return OperationResult(
                    success=True,
                    operation=BackendOperation.UPDATE_TODO,
                    data={
                        "todo_id": str(updated_todo.id),
                        "title": updated_todo.title,
                        "status": updated_todo.status.value,
                        "priority": updated_todo.priority.value
                    },
                    message=f"Successfully updated todo: {updated_todo.title}"
                )
            else:
                return OperationResult(
                    success=False,
                    operation=BackendOperation.UPDATE_TODO,
                    error="Todo not found or does not belong to user",
                    message="Todo not found or does not belong to the authenticated user"
                )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.UPDATE_TODO,
                error=str(e),
                message=f"Failed to update todo: {str(e)}"
            )

    async def _complete_todo(self, params: Dict[str, Any]) -> OperationResult:
        """Mark a todo as completed or incomplete"""
        try:
            todo_id = uuid.UUID(params["todo_id"])
            user_id = uuid.UUID(params["user_id"])
            completed = params.get("completed", True)
            
            # Complete the todo using the service
            completed_todo = self.todo_service.complete_todo(
                session=self.db_session,
                todo_id=todo_id,
                user_id=user_id,
                completed=completed
            )
            
            if completed_todo:
                status = "completed" if completed else "marked as incomplete"
                return OperationResult(
                    success=True,
                    operation=BackendOperation.COMPLETE_TODO,
                    data={
                        "todo_id": str(completed_todo.id),
                        "title": completed_todo.title,
                        "status": completed_todo.status.value
                    },
                    message=f"Successfully {status} todo: {completed_todo.title}"
                )
            else:
                return OperationResult(
                    success=False,
                    operation=BackendOperation.COMPLETE_TODO,
                    error="Todo not found or does not belong to user",
                    message="Todo not found or does not belong to the authenticated user"
                )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.COMPLETE_TODO,
                error=str(e),
                message=f"Failed to complete todo: {str(e)}"
            )

    async def _delete_todo(self, params: Dict[str, Any]) -> OperationResult:
        """Delete a todo item"""
        try:
            todo_id = uuid.UUID(params["todo_id"])
            user_id = uuid.UUID(params["user_id"])
            
            # Delete the todo using the service
            success = self.todo_service.delete_todo(
                session=self.db_session,
                todo_id=todo_id,
                user_id=user_id
            )
            
            if success:
                return OperationResult(
                    success=True,
                    operation=BackendOperation.DELETE_TODO,
                    data={"todo_id": str(todo_id)},
                    message="Successfully deleted todo"
                )
            else:
                return OperationResult(
                    success=False,
                    operation=BackendOperation.DELETE_TODO,
                    error="Todo not found or does not belong to user",
                    message="Todo not found or does not belong to the authenticated user"
                )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.DELETE_TODO,
                error=str(e),
                message=f"Failed to delete todo: {str(e)}"
            )

    async def _search_todos(self, params: Dict[str, Any]) -> OperationResult:
        """Search for todos based on criteria"""
        try:
            user_id = uuid.UUID(params["user_id"])
            query = params.get("query", "")
            limit = params.get("limit", 10)
            
            # Search todos using the service
            todos = self.todo_service.search_todos(
                session=self.db_session,
                user_id=user_id,
                query=query,
                limit=limit
            )
            
            # Convert todos to dictionary format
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
            
            return OperationResult(
                success=True,
                operation=BackendOperation.SEARCH_TODOS,
                data={
                    "results": todo_list,
                    "count": len(todo_list),
                    "query": query
                },
                message=f"Found {len(todo_list)} todos matching query: {query}"
            )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.SEARCH_TODOS,
                error=str(e),
                message=f"Failed to search todos: {str(e)}"
            )

    async def _get_user_profile(self, params: Dict[str, Any]) -> OperationResult:
        """Get user profile information"""
        try:
            user_id = uuid.UUID(params["user_id"])
            
            # Get user from the service
            user = self.user_service.get_user_by_id(self.db_session, user_id)
            
            if user:
                return OperationResult(
                    success=True,
                    operation=BackendOperation.GET_USER_PROFILE,
                    data={
                        "id": str(user.id),
                        "email": user.email,
                        "first_name": user.first_name,
                        "last_name": user.last_name,
                        "created_at": user.created_at.isoformat() if user.created_at else None,
                        "last_login_at": user.last_login_at.isoformat() if user.last_login_at else None
                    },
                    message="Successfully retrieved user profile"
                )
            else:
                return OperationResult(
                    success=False,
                    operation=BackendOperation.GET_USER_PROFILE,
                    error="User not found",
                    message="User not found"
                )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.GET_USER_PROFILE,
                error=str(e),
                message=f"Failed to get user profile: {str(e)}"
            )

    async def _update_user_profile(self, params: Dict[str, Any]) -> OperationResult:
        """Update user profile information"""
        try:
            user_id = uuid.UUID(params["user_id"])
            
            # Prepare update parameters
            from .schemas import UserUpdate
            user_update = UserUpdate(
                first_name=params.get("first_name"),
                last_name=params.get("last_name"),
                email=params.get("email")
            )
            
            # Update user using the service
            updated_user = self.user_service.update_user(
                session=self.db_session,
                user_id=user_id,
                user_update=user_update
            )
            
            if updated_user:
                return OperationResult(
                    success=True,
                    operation=BackendOperation.UPDATE_USER_PROFILE,
                    data={
                        "id": str(updated_user.id),
                        "email": updated_user.email,
                        "first_name": updated_user.first_name,
                        "last_name": updated_user.last_name
                    },
                    message="Successfully updated user profile"
                )
            else:
                return OperationResult(
                    success=False,
                    operation=BackendOperation.UPDATE_USER_PROFILE,
                    error="User not found",
                    message="User not found"
                )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.UPDATE_USER_PROFILE,
                error=str(e),
                message=f"Failed to update user profile: {str(e)}"
            )

    async def _process_chat_message(self, params: Dict[str, Any]) -> OperationResult:
        """Process a chat message using the AI agent"""
        try:
            conversation_id = params.get("conversation_id")
            user_id = params.get("user_id")
            message_content = params.get("message")
            message_type = params.get("message_type", "text")
            
            # Process the message using the chat controller
            from .services.chat_controller import MessageType
            message_type_enum = MessageType(message_type)
            
            response = await self.chat_controller.process_message(
                conversation_id=conversation_id or "",
                user_id=user_id,
                message_content=message_content,
                message_type=message_type_enum
            )
            
            return OperationResult(
                success=True,
                operation=BackendOperation.PROCESS_CHAT_MESSAGE,
                data={
                    "conversation_id": response.conversation_id,
                    "message": response.message,
                    "action_taken": response.action_taken,
                    "data": response.data,
                    "confidence": response.confidence
                },
                message="Successfully processed chat message"
            )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.PROCESS_CHAT_MESSAGE,
                error=str(e),
                message=f"Failed to process chat message: {str(e)}"
            )

    async def _generate_ai_suggestions(self, params: Dict[str, Any]) -> OperationResult:
        """Generate AI-powered suggestions for the user"""
        try:
            user_id = uuid.UUID(params["user_id"])
            suggestion_type = params.get("type", "all")
            
            # Get user's todos to provide context-aware suggestions
            user_todos = self.todo_service.list_todos(
                session=self.db_session,
                user_id=user_id,
                status=None,
                priority=None,
                due_date_from=None,
                due_date_to=None,
                search=None,
                sort="due_date:asc",
                page=1,
                limit=100
            )

            # Generate suggestions based on user's todos and preferences
            suggestions = []

            if suggestion_type == "priority" or suggestion_type == "all":
                # Analyze user's todos to suggest priorities
                high_priority_keywords = ["urgent", "important", "asap", "critical", "deadline", "meeting"]
                high_priority_todos = []

                for todo in user_todos:
                    for keyword in high_priority_keywords:
                        if keyword.lower() in todo.title.lower() or (todo.description and keyword.lower() in todo.description.lower()):
                            high_priority_todos.append({
                                "todo_id": str(todo.id),
                                "title": todo.title,
                                "match_reason": f"Contains keyword: {keyword}"
                            })
                            break  # Only add once per todo

                if high_priority_todos:
                    suggestions.append({
                        "type": "priority",
                        "value": "high",
                        "confidence": 0.9,
                        "rationale": "Based on keywords indicating urgency in your todos",
                        "details": high_priority_todos
                    })
                else:
                    # Suggest medium priority if no urgent keywords found
                    suggestions.append({
                        "type": "priority",
                        "value": "medium",
                        "confidence": 0.7,
                        "rationale": "No urgent keywords detected in your todos"
                    })

            if suggestion_type == "time" or suggestion_type == "all":
                # Analyze due dates to suggest optimal timing
                now = datetime.now()

                upcoming_deadlines = []
                for todo in user_todos:
                    if todo.due_date and todo.due_date > now and todo.status != TodoStatus.COMPLETED:
                        time_diff = todo.due_date - now
                        if time_diff.days <= 7:  # Due within a week
                            upcoming_deadlines.append({
                                "todo_id": str(todo.id),
                                "title": todo.title,
                                "due_date": todo.due_date.isoformat(),
                                "days_remaining": time_diff.days
                            })

                if upcoming_deadlines:
                    # Sort by closest due date
                    upcoming_deadlines.sort(key=lambda x: x["days_remaining"])

                    suggestions.append({
                        "type": "time",
                        "value": upcoming_deadlines[0]["due_date"],
                        "confidence": 0.85,
                        "rationale": f"Based on your nearest deadline: {upcoming_deadlines[0]['title']}",
                        "details": upcoming_deadlines
                    })
                else:
                    # Suggest a generic time if no deadlines
                    next_week = now + timedelta(days=7)
                    suggestions.append({
                        "type": "time",
                        "value": next_week.isoformat(),
                        "confidence": 0.6,
                        "rationale": "No imminent deadlines detected, suggesting next week"
                    })

            if suggestion_type == "category" or suggestion_type == "all":
                # Analyze todo titles and descriptions to suggest categories/tags
                all_tags = []
                for todo in user_todos:
                    if todo.tags:
                        all_tags.extend(todo.tags)

                # Get most common tags
                from collections import Counter
                tag_counts = Counter(all_tags)
                most_common_tags = tag_counts.most_common(5)  # Top 5 tags

                if most_common_tags:
                    suggestions.append({
                        "type": "category",
                        "value": [tag for tag, count in most_common_tags],
                        "confidence": 0.8,
                        "rationale": "Based on your most frequently used tags",
                        "details": [{"tag": tag, "count": count} for tag, count in most_common_tags]
                    })
                else:
                    # Analyze titles for potential categories
                    work_keywords = ["meeting", "report", "email", "project", "client", "presentation"]
                    personal_keywords = ["grocery", "appointment", "family", "health", "exercise", "shopping"]

                    work_related = 0
                    personal_related = 0

                    for todo in user_todos:
                        title_lower = todo.title.lower()
                        desc_lower = (todo.description or "").lower()

                        for keyword in work_keywords:
                            if keyword in title_lower or keyword in desc_lower:
                                work_related += 1
                                break

                        for keyword in personal_keywords:
                            if keyword in title_lower or keyword in desc_lower:
                                personal_related += 1
                                break

                    suggested_categories = []
                    if work_related > personal_related:
                        suggested_categories = ["work", "professional"]
                    elif personal_related > work_related:
                        suggested_categories = ["personal", "life"]
                    else:
                        suggested_categories = ["work", "personal"]

                    suggestions.append({
                        "type": "category",
                        "value": suggested_categories,
                        "confidence": 0.7,
                        "rationale": "Based on analysis of your todo content"
                    })

            response_data = {
                "suggestions": suggestions,
                "user_id": str(user_id),
                "generated_at": datetime.now().isoformat()
            }

            return OperationResult(
                success=True,
                operation=BackendOperation.GENERATE_AI_SUGGESTIONS,
                data=response_data,
                message="Successfully generated AI suggestions"
            )
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.GENERATE_AI_SUGGESTIONS,
                error=str(e),
                message=f"Failed to generate AI suggestions: {str(e)}"
            )

    def get_user_statistics(self, user_id: str) -> Dict[str, Any]:
        """Get comprehensive statistics for a user"""
        user_uuid = uuid.UUID(user_id)
        
        # Get all todos for the user
        all_todos = self.todo_service.list_todos(
            session=self.db_session,
            user_id=user_uuid,
            status=None,
            priority=None,
            due_date_from=None,
            due_date_to=None,
            search=None,
            sort="created_at:desc",
            page=1,
            limit=1000  # Get all todos
        )
        
        # Calculate statistics
        total_todos = len(all_todos)
        completed_todos = len([t for t in all_todos if t.status == TodoStatus.COMPLETED])
        pending_todos = len([t for t in all_todos if t.status == TodoStatus.PENDING])
        in_progress_todos = len([t for t in all_todos if t.status == TodoStatus.IN_PROGRESS])
        
        # Calculate completion rate
        completion_rate = (completed_todos / total_todos * 100) if total_todos > 0 else 0
        
        # Get priority distribution
        priority_counts = {"low": 0, "medium": 0, "high": 0, "urgent": 0}
        for todo in all_todos:
            priority_counts[todo.priority.value] += 1
            
        # Get overdue todos
        now = datetime.now()
        overdue_todos = len([t for t in all_todos if t.due_date and t.due_date < now and t.status != TodoStatus.COMPLETED])
        
        stats = {
            "total_todos": total_todos,
            "completed_todos": completed_todos,
            "pending_todos": pending_todos,
            "in_progress_todos": in_progress_todos,
            "completion_rate": round(completion_rate, 2),
            "priority_distribution": priority_counts,
            "overdue_todos": overdue_todos,
            "stats_generated_at": datetime.now().isoformat()
        }
        
        return stats

    async def process_natural_language_command(self, command: str, user_id: str, language: str = "en") -> OperationResult:
        """Process a natural language command to perform todo operations"""
        try:
            # Process the command with the AI agent
            processed_command = await self.todo_agent.process_command_with_gpt(command, language)
            
            # Prepare parameters for the operation
            params = {
                "user_id": user_id,
                **processed_command.parameters
            }
            
            # Map the action to the appropriate backend operation
            if processed_command.action.value == "create":
                operation = BackendOperation.CREATE_TODO
            elif processed_command.action.value == "update":
                operation = BackendOperation.UPDATE_TODO
            elif processed_command.action.value == "complete":
                operation = BackendOperation.COMPLETE_TODO
            elif processed_command.action.value == "delete":
                operation = BackendOperation.DELETE_TODO
            elif processed_command.action.value == "search":
                operation = BackendOperation.SEARCH_TODOS
            else:
                operation = BackendOperation.CREATE_TODO  # Default to create
                
            # Execute the operation
            result = await self.execute_operation(operation, params)
            
            # Enhance the result with AI processing info
            if result.success:
                result.data = result.data or {}
                result.data["ai_processing"] = {
                    "original_command": command,
                    "processed_action": processed_command.action.value,
                    "confidence": processed_command.confidence,
                    "explanation": processed_command.explanation
                }
                
            return result
        except Exception as e:
            return OperationResult(
                success=False,
                operation=BackendOperation.CREATE_TODO,  # Default operation
                error=str(e),
                message=f"Failed to process natural language command: {str(e)}"
            )

    def cleanup_old_conversations(self, days_old: int = 30) -> int:
        """Clean up old conversations that are no longer active"""
        cutoff_date = datetime.now() - timedelta(days=days_old)
        
        # Find conversations older than the cutoff date
        old_conversations = self.db_session.exec(
            select(Conversation)
            .where(Conversation.updated_at < cutoff_date)
            .where(Conversation.is_active == False)
        ).all()
        
        # Delete old conversations and their messages
        deleted_count = 0
        for conversation in old_conversations:
            # Delete associated chat messages first
            chat_messages = self.db_session.exec(
                select(DBChatMessage)
                .where(DBChatMessage.conversation_id == conversation.id)
            ).all()
            
            for message in chat_messages:
                self.db_session.delete(message)
                
            # Delete the conversation
            self.db_session.delete(conversation)
            deleted_count += 1
        
        # Commit the changes
        self.db_session.commit()
        
        return deleted_count