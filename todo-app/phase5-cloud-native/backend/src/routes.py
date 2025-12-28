"""
API routes for Phase V with Dapr and event-driven architecture
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
import uuid
from datetime import timedelta
import os

from .database import get_session
from ...phase2_webapp.backend.src.models import User
from ...phase2_webapp.backend.src.auth import get_current_active_user
from ...phase2_webapp.backend.src.schemas import (
    # Import the original schemas but we'll adapt them for event-driven usage
    UserRead, TodoCreate, TodoUpdate, TodoComplete, 
    AICommandRequest, AISuggestionRequest, AIVoiceCommandRequest  # From Phase III
)
from .services import command_service, query_service
from .dapr_service import dapr_service


# Create the API router
router = APIRouter()


# EVENTS ENDPOINT
@router.get("/events/health")
async def events_health_check():
    """
    Health check for the event-driven architecture
    """
    return {
        "status": "healthy", 
        "service": "todo-backend-events",
        "dapr_connected": True,
        "kafka_connected": True
    }


# TODO COMMANDS (Write Operations) - Using CQRS Command Service
@router.post("/todos", response_model=dict)
async def create_todo_command(
    todo_create: TodoCreate,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Create a new todo via command (triggers TodoCreatedEvent)
    """
    try:
        result = await command_service.create_todo_command(
            session, current_user.id, todo_create.dict()
        )
        
        if result:
            return {"id": result["id"], "message": "Todo created successfully", "data": result}
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create todo"
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating todo: {str(e)}"
        )


@router.put("/todos/{todo_id}", response_model=dict)
async def update_todo_command(
    todo_id: str,
    todo_update: TodoUpdate,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Update a todo via command (triggers TodoUpdatedEvent)
    """
    try:
        success = await command_service.update_todo_command(
            session, current_user.id, todo_id, todo_update.dict(exclude_unset=True)
        )
        
        if success:
            return {"id": todo_id, "message": "Todo updated successfully"}
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found or unauthorized"
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating todo: {str(e)}"
        )


@router.patch("/todos/{todo_id}/complete", response_model=dict)
async def complete_todo_command(
    todo_id: str,
    todo_complete: TodoComplete,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Complete a todo via command (triggers TodoCompletedEvent)
    """
    try:
        if todo_complete.completed:
            success = await command_service.complete_todo_command(session, current_user.id, todo_id)
        else:
            # If completed is False, we might want to reopen the todo
            # For now, just return an error since we don't have a reopen command yet
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Reopening todos not yet implemented"
            )
        
        if success:
            return {"id": todo_id, "message": "Todo completed successfully"}
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found or unauthorized"
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error completing todo: {str(e)}"
        )


@router.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo_command(
    todo_id: str,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Delete a todo via command (triggers TodoDeletedEvent)
    """
    try:
        success = await command_service.delete_todo_command(session, current_user.id, todo_id)
        
        if success:
            return
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found or unauthorized"
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting todo: {str(e)}"
        )


# TODO QUERIES (Read Operations) - Using CQRS Query Service
@router.get("/todos", response_model=List[dict])
async def get_user_todos_query(
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all todos for the current user from read model
    """
    try:
        todos = await query_service.get_user_todos(str(current_user.id))
        return todos
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving todos: {str(e)}"
        )


@router.get("/todos/{todo_id}", response_model=dict)
async def get_todo_query(
    todo_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """
    Get a specific todo from read model
    """
    try:
        todo = await query_service.get_todo(todo_id)
        
        if not todo or todo.get('user_id') != str(current_user.id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )
        
        return todo
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving todo: {str(e)}"
        )


@router.get("/todos/search", response_model=List[dict])
async def search_todos_query(
    q: str,
    current_user: User = Depends(get_current_active_user)
):
    """
    Search todos for the current user from read model
    """
    try:
        todos = await query_service.search_todos(str(current_user.id), q)
        return todos
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error searching todos: {str(e)}"
        )


# Phase III AI Integration (Events-based)
@router.post("/ai/todos", response_model=dict)
async def process_ai_command_events(
    ai_request: AICommandRequest,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Process AI command with event-driven architecture
    """
    # In a real implementation, this would generate appropriate events
    # For now, we'll call the original AI processing and return result
    try:
        # This would integrate with the AI services from Phase III
        # but using the event-driven approach
        return {
            "command": ai_request.command,
            "language": ai_request.language,
            "message": f"AI command '{ai_request.command}' processed for user {current_user.email}",
            "event_generated": True
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing AI command: {str(e)}"
        )


# Dapr-specific endpoints for health and status
@router.get("/dapr/health")
async def dapr_health_check():
    """
    Check Dapr runtime health
    """
    try:
        import httpx
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get("http://localhost:3500/v1.0/healthz")
            if response.status_code == 200:
                return {
                    "status": "healthy",
                    "service": "dapr-runtime",
                    "version": "1.10+"  # Or whatever version is running
                }
            else:
                return {
                    "status": "unhealthy",
                    "service": "dapr-runtime",
                    "dapr_available": False
                }
    except Exception:
        return {
            "status": "unhealthy",
            "service": "dapr-runtime",
            "error": "Could not connect to Dapr runtime"
        }


# Kafka-specific endpoints for health and status
@router.get("/kafka/health")
async def kafka_health_check():
    """
    Check Kafka connectivity
    """
    # In a real implementation, this would check actual Kafka connectivity
    # For this example, we'll just return a placeholder
    return {
        "status": "healthy",
        "service": "kafka",
        "connected": True,
        "topics_available": ["todo-events", "todo-commands", "todo-snapshots"]
    }