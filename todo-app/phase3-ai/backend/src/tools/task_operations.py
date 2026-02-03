"""
Task operation tools for the Todo Application AI integration
Implements the functions that the AI assistant can call to perform operations
"""

import asyncio
from typing import Dict, Any, Optional
from uuid import UUID
from datetime import datetime
from sqlmodel import select
from ..database import get_session_context
from ..models import Todo, User, TodoStatus, TodoPriority
from ..services import TodoService, UserService


async def add_task_tool(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Add a new task to the user's todo list
    
    Args:
        params: Dictionary containing task details
            - user_id: The ID of the user
            - title: The title of the task
            - description: The description of the task (optional)
            - due_date: The due date of the task in ISO format (optional)
            - priority: The priority of the task: low, medium, or high (optional)
    
    Returns:
        Dictionary containing the created task details
    """
    async with get_session_context() as session:
        try:
            # Extract parameters
            user_id = params.get("user_id")
            title = params.get("title")
            description = params.get("description", "")
            due_date_str = params.get("due_date")
            priority_str = params.get("priority", "medium")
            
            # Validate required parameters
            if not user_id or not title:
                return {"error": "user_id and title are required parameters"}
            
            # Convert string IDs to UUID
            try:
                user_id = UUID(user_id)
                title = str(title)
            except ValueError:
                return {"error": "Invalid user_id format"}
            
            # Validate priority
            try:
                priority = TodoPriority(priority_str.lower())
            except ValueError:
                priority = TodoPriority.MEDIUM  # Default to medium if invalid
            
            # Parse due date if provided
            due_date = None
            if due_date_str:
                try:
                    due_date = datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
                except ValueError:
                    # If parsing fails, try other common formats
                    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y"):
                        try:
                            due_date = datetime.strptime(due_date_str, fmt)
                            break
                        except ValueError:
                            continue
            
            # Create the todo item
            from ..schemas import TodoCreate
            todo_create = TodoCreate(
                title=title,
                description=description,
                priority=priority,
                due_date=due_date
            )
            
            created_todo = TodoService.create_todo(session, todo_create, user_id)
            
            return {
                "success": True,
                "task_id": str(created_todo.id),
                "title": created_todo.title,
                "description": created_todo.description,
                "priority": created_todo.priority.value,
                "due_date": created_todo.due_date.isoformat() if created_todo.due_date else None,
                "status": created_todo.status.value,
                "message": f"Task '{title}' created successfully"
            }
        except Exception as e:
            return {"error": f"Failed to add task: {str(e)}"}


async def list_tasks_tool(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    List all tasks for the user
    
    Args:
        params: Dictionary containing user details
            - user_id: The ID of the user
    
    Returns:
        Dictionary containing the list of tasks
    """
    async with get_session_context() as session:
        try:
            # Extract parameters
            user_id = params.get("user_id")
            
            # Validate required parameters
            if not user_id:
                return {"error": "user_id is required parameter"}
            
            # Convert string ID to UUID
            try:
                user_id = UUID(user_id)
            except ValueError:
                return {"error": "Invalid user_id format"}
            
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
                limit=100  # Reasonable limit for AI processing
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
                "message": f"Found {len(tasks)} tasks for user"
            }
        except Exception as e:
            return {"error": f"Failed to list tasks: {str(e)}"}


async def complete_task_tool(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Mark a task as completed
    
    Args:
        params: Dictionary containing task details
            - user_id: The ID of the user
            - task_id: The ID of the task to complete
    
    Returns:
        Dictionary containing the updated task details
    """
    async with get_session_context() as session:
        try:
            # Extract parameters
            user_id = params.get("user_id")
            task_id = params.get("task_id")
            
            # Validate required parameters
            if not user_id or not task_id:
                return {"error": "user_id and task_id are required parameters"}
            
            # Convert string IDs to UUID
            try:
                user_id = UUID(user_id)
                task_id = UUID(task_id)
            except ValueError:
                return {"error": "Invalid ID format"}
            
            # Complete the task
            updated_todo = TodoService.complete_todo(session, task_id, user_id, True)
            
            if not updated_todo:
                return {"error": "Task not found or does not belong to user"}
            
            return {
                "success": True,
                "task_id": str(updated_todo.id),
                "title": updated_todo.title,
                "status": updated_todo.status.value,
                "completed_at": updated_todo.completed_at.isoformat() if updated_todo.completed_at else None,
                "message": f"Task '{updated_todo.title}' marked as completed"
            }
        except Exception as e:
            return {"error": f"Failed to complete task: {str(e)}"}


async def delete_task_tool(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Delete a task from the user's list
    
    Args:
        params: Dictionary containing task details
            - user_id: The ID of the user
            - task_id: The ID of the task to delete
    
    Returns:
        Dictionary containing the deletion result
    """
    async with get_session_context() as session:
        try:
            # Extract parameters
            user_id = params.get("user_id")
            task_id = params.get("task_id")
            
            # Validate required parameters
            if not user_id or not task_id:
                return {"error": "user_id and task_id are required parameters"}
            
            # Convert string IDs to UUID
            try:
                user_id = UUID(user_id)
                task_id = UUID(task_id)
            except ValueError:
                return {"error": "Invalid ID format"}
            
            # Delete the task
            success = TodoService.delete_todo(session, task_id, user_id)
            
            if not success:
                return {"error": "Task not found or does not belong to user"}
            
            return {
                "success": True,
                "task_id": str(task_id),
                "message": "Task deleted successfully"
            }
        except Exception as e:
            return {"error": f"Failed to delete task: {str(e)}"}


async def update_task_tool(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Update a task's details
    
    Args:
        params: Dictionary containing task details
            - user_id: The ID of the user
            - task_id: The ID of the task to update
            - title: The new title of the task (optional)
            - description: The new description of the task (optional)
            - due_date: The new due date of the task in ISO format (optional)
            - priority: The new priority of the task: low, medium, or high (optional)
            - status: The new status of the task: pending or completed (optional)
    
    Returns:
        Dictionary containing the updated task details
    """
    async with get_session_context() as session:
        try:
            # Extract parameters
            user_id = params.get("user_id")
            task_id = params.get("task_id")
            
            # Validate required parameters
            if not user_id or not task_id:
                return {"error": "user_id and task_id are required parameters"}
            
            # Convert string IDs to UUID
            try:
                user_id = UUID(user_id)
                task_id = UUID(task_id)
            except ValueError:
                return {"error": "Invalid ID format"}
            
            # Prepare update parameters
            from ..schemas import TodoUpdate
            todo_update_params = {}
            
            if "title" in params and params["title"] is not None:
                todo_update_params["title"] = str(params["title"])
                
            if "description" in params and params["description"] is not None:
                todo_update_params["description"] = str(params["description"])
                
            if "due_date" in params and params["due_date"] is not None:
                try:
                    due_date = datetime.fromisoformat(params["due_date"].replace('Z', '+00:00'))
                    todo_update_params["due_date"] = due_date
                except ValueError:
                    # If parsing fails, try other common formats
                    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y"):
                        try:
                            due_date = datetime.strptime(params["due_date"], fmt)
                            todo_update_params["due_date"] = due_date
                            break
                        except ValueError:
                            continue
            
            if "priority" in params and params["priority"] is not None:
                try:
                    priority = TodoPriority(params["priority"].lower())
                    todo_update_params["priority"] = priority
                except ValueError:
                    pass  # Skip if invalid priority
                    
            if "status" in params and params["status"] is not None:
                try:
                    status = TodoStatus(params["status"].lower().replace(" ", "-"))
                    todo_update_params["status"] = status
                except ValueError:
                    pass  # Skip if invalid status
            
            # Create TodoUpdate object
            todo_update = TodoUpdate(**todo_update_params)
            
            # Update the task
            updated_todo = TodoService.update_todo(session, task_id, user_id, todo_update)
            
            if not updated_todo:
                return {"error": "Task not found or does not belong to user"}
            
            return {
                "success": True,
                "task_id": str(updated_todo.id),
                "title": updated_todo.title,
                "description": updated_todo.description,
                "priority": updated_todo.priority.value,
                "due_date": updated_todo.due_date.isoformat() if updated_todo.due_date else None,
                "status": updated_todo.status.value,
                "completed_at": updated_todo.completed_at.isoformat() if updated_todo.completed_at else None,
                "message": f"Task '{updated_todo.title}' updated successfully"
            }
        except Exception as e:
            return {"error": f"Failed to update task: {str(e)}"}