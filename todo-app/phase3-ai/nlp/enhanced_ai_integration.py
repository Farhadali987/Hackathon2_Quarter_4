"""
Enhanced AI Integration for Todo Application
Implements the complete AI-powered todo chatbot functionality
"""

import asyncio
import json
from typing import Dict, Any, Optional, List
from uuid import UUID
from datetime import datetime
import os
from enum import Enum

# Import backend components
from backend.src.services import TodoService
from backend.src.models import Todo, TodoStatus, TodoPriority, User
from backend.src.schemas import TodoCreate, TodoUpdate, UserCreate, UserUpdate
from backend.src.database import get_session_context
from nlp.todo_agent import TodoProcessingAgent, ProcessedCommand, CommandAction
from nlp.voice_processor import VoiceCommandProcessor, VoiceCommandResponse


class AITaskOperation(Enum):
    ADD_TASK = "add_task"
    LIST_TASKS = "list_tasks"
    COMPLETE_TASK = "complete_task"
    DELETE_TASK = "delete_task"
    UPDATE_TASK = "update_task"


class EnhancedAIIntegrator:
    """
    Enhanced AI integrator that provides complete functionality for the AI-powered todo chatbot
    """
    
    def __init__(self):
        self.todo_agent = TodoProcessingAgent()
        self.voice_processor = VoiceCommandProcessor()
        self.session_context = get_session_context
    
    async def process_command(self, command: str, user_id: str, language: str = "en") -> Dict[str, Any]:
        """
        Process a natural language command using AI
        """
        try:
            # Process the command with the AI agent
            processed_command: ProcessedCommand = await self.todo_agent.process_command_with_gpt(
                command, 
                language
            )
            
            # Execute the appropriate action based on the processed command
            result = await self._execute_command(processed_command, user_id)
            
            return {
                "success": True,
                "action": processed_command.action.value,
                "parameters": processed_command.parameters,
                "result": result,
                "confidence": processed_command.confidence,
                "explanation": processed_command.explanation
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "action": "error"
            }
    
    async def _execute_command(self, processed_command: ProcessedCommand, user_id: str) -> Dict[str, Any]:
        """
        Execute the processed command against the database
        """
        user_uuid = UUID(user_id)
        
        async with self.session_context() as session:
            if processed_command.action == CommandAction.CREATE:
                return await self._create_task(session, processed_command, user_uuid)
            elif processed_command.action == CommandAction.LIST:
                return await self._list_tasks(session, processed_command, user_uuid)
            elif processed_command.action == CommandAction.UPDATE:
                return await self._update_task(session, processed_command, user_uuid)
            elif processed_command.action == CommandAction.COMPLETE:
                return await self._complete_task(session, processed_command, user_uuid)
            elif processed_command.action == CommandAction.DELETE:
                return await self._delete_task(session, processed_command, user_uuid)
            elif processed_command.action == CommandAction.SEARCH:
                return await self._search_tasks(session, processed_command, user_uuid)
            else:
                return {"error": f"Unsupported action: {processed_command.action}"}
    
    async def _create_task(self, session, processed_command: ProcessedCommand, user_id: UUID) -> Dict[str, Any]:
        """
        Create a new task based on the processed command
        """
        try:
            # Extract parameters from the processed command
            title = processed_command.parameters.get("title", "Untitled Task")
            description = processed_command.parameters.get("description", "")
            
            # Handle priority
            priority_str = processed_command.parameters.get("priority", "medium")
            try:
                priority = TodoPriority(priority_str)
            except ValueError:
                priority = TodoPriority.MEDIUM  # Default to medium if invalid
            
            # Handle due date
            due_date = None
            if processed_command.parameters.get("due_date"):
                try:
                    due_date = datetime.fromisoformat(
                        processed_command.parameters["due_date"].replace('Z', '+00:00')
                    )
                except ValueError:
                    pass  # Keep due_date as None if parsing fails
            
            # Create the todo
            todo_create = TodoCreate(
                title=title,
                description=description,
                priority=priority,
                due_date=due_date,
                tags=processed_command.parameters.get("tags", [])
            )
            
            created_todo = TodoService.create_todo(session, todo_create, user_id)
            
            return {
                "success": True,
                "task_id": str(created_todo.id),
                "title": created_todo.title,
                "message": f"Created task: {created_todo.title}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def _list_tasks(self, session, processed_command: ProcessedCommand, user_id: UUID) -> Dict[str, Any]:
        """
        List tasks for the user based on the processed command
        """
        try:
            # Get all todos for the user
            todos = TodoService.list_todos(
                session=session,
                user_id=user_id,
                status=None,
                priority=None,
                due_date_from=None,
                due_date_to=None,
                search=None,
                sort="created_at:desc",
                page=1,
                limit=100
            )
            
            # Format the response
            tasks = []
            for todo in todos:
                tasks.append({
                    "id": str(todo.id),
                    "title": todo.title,
                    "description": todo.description,
                    "priority": todo.priority.value,
                    "due_date": todo.due_date.isoformat() if todo.due_date else None,
                    "status": todo.status.value,
                    "completed_at": todo.completed_at.isoformat() if todo.completed_at else None,
                    "created_at": todo.created_at.isoformat()
                })
            
            return {
                "success": True,
                "tasks": tasks,
                "count": len(tasks),
                "message": f"Found {len(tasks)} tasks"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def _update_task(self, session, processed_command: ProcessedCommand, user_id: UUID) -> Dict[str, Any]:
        """
        Update a task based on the processed command
        """
        try:
            if "id" not in processed_command.parameters:
                return {"success": False, "error": "Task ID is required for update action"}
            
            task_id = UUID(processed_command.parameters["id"])
            
            # Prepare update parameters
            update_params = {}
            
            if "title" in processed_command.parameters:
                update_params["title"] = processed_command.parameters["title"]
            if "description" in processed_command.parameters:
                update_params["description"] = processed_command.parameters["description"]
            if "priority" in processed_command.parameters:
                try:
                    update_params["priority"] = TodoPriority(processed_command.parameters["priority"])
                except ValueError:
                    pass  # Skip if invalid priority
            if "due_date" in processed_command.parameters:
                try:
                    due_date = datetime.fromisoformat(
                        processed_command.parameters["due_date"].replace('Z', '+00:00')
                    )
                    update_params["due_date"] = due_date
                except ValueError:
                    pass  # Skip if date parsing fails
            if "status" in processed_command.parameters:
                try:
                    update_params["status"] = TodoStatus(processed_command.parameters["status"])
                except ValueError:
                    pass  # Skip if invalid status
            
            # Create TodoUpdate object
            todo_update = TodoUpdate(**update_params)
            
            # Update the task
            updated_todo = TodoService.update_todo(session, task_id, user_id, todo_update)
            
            if not updated_todo:
                return {"success": False, "error": "Task not found or does not belong to user"}
            
            return {
                "success": True,
                "task_id": str(updated_todo.id),
                "title": updated_todo.title,
                "message": f"Updated task: {updated_todo.title}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def _complete_task(self, session, processed_command: ProcessedCommand, user_id: UUID) -> Dict[str, Any]:
        """
        Complete a task based on the processed command
        """
        try:
            if "id" not in processed_command.parameters:
                return {"success": False, "error": "Task ID is required for complete action"}
            
            task_id = UUID(processed_command.parameters["id"])
            
            # Complete the task
            completed_todo = TodoService.complete_todo(session, task_id, user_id, True)
            
            if not completed_todo:
                return {"success": False, "error": "Task not found or does not belong to user"}
            
            return {
                "success": True,
                "task_id": str(completed_todo.id),
                "title": completed_todo.title,
                "message": f"Completed task: {completed_todo.title}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def _delete_task(self, session, processed_command: ProcessedCommand, user_id: UUID) -> Dict[str, Any]:
        """
        Delete a task based on the processed command
        """
        try:
            if "id" not in processed_command.parameters:
                return {"success": False, "error": "Task ID is required for delete action"}
            
            task_id = UUID(processed_command.parameters["id"])
            
            # Delete the task
            success = TodoService.delete_todo(session, task_id, user_id)
            
            if not success:
                return {"success": False, "error": "Task not found or does not belong to user"}
            
            return {
                "success": True,
                "task_id": str(task_id),
                "message": "Task deleted successfully"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def _search_tasks(self, session, processed_command: ProcessedCommand, user_id: UUID) -> Dict[str, Any]:
        """
        Search tasks based on the processed command
        """
        try:
            search_query = processed_command.parameters.get("search", "all")
            
            # Search todos
            todos = TodoService.search_todos(session, user_id, search_query, limit=10)
            
            # Format the response
            tasks = []
            for todo in todos:
                tasks.append({
                    "id": str(todo.id),
                    "title": todo.title,
                    "description": todo.description,
                    "priority": todo.priority.value,
                    "due_date": todo.due_date.isoformat() if todo.due_date else None,
                    "status": todo.status.value,
                    "completed_at": todo.completed_at.isoformat() if todo.completed_at else None,
                    "created_at": todo.created_at.isoformat()
                })
            
            return {
                "success": True,
                "tasks": tasks,
                "count": len(tasks),
                "search_query": search_query,
                "message": f"Found {len(tasks)} tasks matching '{search_query}'"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def process_voice_command(self, audio_data: str, user_id: str, language: str = "en") -> Dict[str, Any]:
        """
        Process a voice command
        """
        try:
            # Create a mock voice request object
            class MockVoiceRequest:
                def __init__(self, audio_data, language):
                    self.audio_data = audio_data
                    self.language = language

            voice_request = MockVoiceRequest(audio_data, language)
            
            # Process the voice command
            response: VoiceCommandResponse = await self.voice_processor.process_voice_command(voice_request)
            
            if response.action == "error":
                return {
                    "success": False,
                    "error": response.message
                }
            
            # Now process the transcribed text
            return await self.process_command(response.transcript, user_id, language)
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    async def get_intelligent_suggestions(self, user_id: str) -> Dict[str, Any]:
        """
        Get intelligent suggestions for the user based on their tasks
        """
        try:
            user_uuid = UUID(user_id)
            
            async with self.session_context() as session:
                # Get user's todos to provide context-aware suggestions
                user_todos = TodoService.list_todos(
                    session=session,
                    user_id=user_uuid,
                    status=None,
                    priority=None,
                    due_date_from=None,
                    due_date_to=None,
                    search=None,
                    sort="due_date:asc",
                    page=1,
                    limit=100
                )
                
                # Analyze todos to generate suggestions
                suggestions = self._analyze_todos_for_suggestions(user_todos)
                
                return {
                    "success": True,
                    "suggestions": suggestions,
                    "user_id": user_id,
                    "generated_at": datetime.now().isoformat()
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def _analyze_todos_for_suggestions(self, todos: List[Todo]) -> List[Dict[str, Any]]:
        """
        Analyze user's todos to generate intelligent suggestions
        """
        suggestions = []
        
        # Identify overdue tasks
        now = datetime.now()
        overdue_todos = [todo for todo in todos if todo.due_date and todo.due_date < now and todo.status != TodoStatus.COMPLETED]
        
        if overdue_todos:
            suggestions.append({
                "type": "attention",
                "category": "overdue_tasks",
                "message": f"You have {len(overdue_todos)} overdue task(s) that need attention",
                "details": [{"id": str(todo.id), "title": todo.title, "due_date": todo.due_date.isoformat()} for todo in overdue_todos]
            })
        
        # Identify high-priority tasks
        high_priority_todos = [todo for todo in todos if todo.priority == TodoPriority.HIGH and todo.status != TodoStatus.COMPLETED]
        
        if high_priority_todos:
            suggestions.append({
                "type": "attention",
                "category": "high_priority_tasks",
                "message": f"You have {len(high_priority_todos)} high priority task(s) to focus on",
                "details": [{"id": str(todo.id), "title": todo.title} for todo in high_priority_todos]
            })
        
        # Identify tasks without due dates
        no_due_date_todos = [todo for todo in todos if not todo.due_date and todo.status != TodoStatus.COMPLETED]
        
        if no_due_date_todos:
            suggestions.append({
                "type": "recommendation",
                "category": "missing_due_dates",
                "message": f"You have {len(no_due_date_todos)} task(s) without due dates. Consider setting deadlines.",
                "details": [{"id": str(todo.id), "title": todo.title} for todo in no_due_date_todos]
            })
        
        # Identify patterns in completed tasks
        completed_todos = [todo for todo in todos if todo.status == TodoStatus.COMPLETED]
        
        if completed_todos:
            avg_completion_time = sum(
                [(todo.completed_at - todo.created_at).days for todo in completed_todos if todo.completed_at]
            ) / len(completed_todos) if completed_todos else 0
            
            suggestions.append({
                "type": "insight",
                "category": "completion_patterns",
                "message": f"On average, you complete tasks in {avg_completion_time:.1f} days",
                "details": {"average_completion_days": avg_completion_time}
            })
        
        return suggestions


# Global instance
enhanced_ai_integrator = EnhancedAIIntegrator()


async def process_command(command: str, user_id: str, language: str = "en") -> Dict[str, Any]:
    """
    Process a natural language command using the enhanced AI integrator
    """
    return await enhanced_ai_integrator.process_command(command, user_id, language)


async def process_voice_command(audio_data: str, user_id: str, language: str = "en") -> Dict[str, Any]:
    """
    Process a voice command using the enhanced AI integrator
    """
    return await enhanced_ai_integrator.process_voice_command(audio_data, user_id, language)


async def get_intelligent_suggestions(user_id: str) -> Dict[str, Any]:
    """
    Get intelligent suggestions for the user
    """
    return await enhanced_ai_integrator.get_intelligent_suggestions(user_id)