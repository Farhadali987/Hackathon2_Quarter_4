"""
API routes for the Todo Application backend
Implements all endpoints as specified in the API specification
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List, Optional
import uuid
from datetime import datetime, timedelta
from .database import get_session
from .models import User, Todo, TodoStatus, TodoPriority
from .schemas import (
    UserCreate, UserUpdate, UserRead,
    TodoCreate, TodoUpdate, TodoComplete, TodoRead,
    Token, PaginatedTodos,
    AICommandRequest, AISuggestionRequest, VoiceCommandRequest,
    APIResponse, APIError
)
from .services import UserService, TodoService
from .auth import (
    authenticate_user, create_access_token,
    get_current_user, get_current_active_user
)
import os

# Get access token expiration from environment, default to 30 minutes
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

# Create the API router
router = APIRouter()


# AUTHENTICATION ENDPOINTS
@router.post("/auth/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register_user(
    user_create: UserCreate,
    session: Session = Depends(get_session)
):
    """
    Register a new user account
    """
    # Check if user already exists
    existing_user = UserService.get_user_by_email(session, user_create.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists"
        )
    
    # Create the user
    user = UserService.create_user(session, user_create)
    return user


@router.post("/auth/login", response_model=Token)
async def login_user(
    email: str,
    password: str,
    session: Session = Depends(get_session)
):
    """
    Authenticate a user and return JWT tokens
    """
    user = authenticate_user(session, email, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Update last login time
    user.last_login_at = datetime.utcnow()
    session.add(user)
    session.commit()
    
    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    # In a full implementation, we would also create a refresh token
    # For now, we're just returning the access token
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post("/auth/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout_user(
    current_user: User = Depends(get_current_active_user)
):
    """
    Invalidate the current session
    Note: In a real implementation, tokens would be added to a blacklist
    """
    # In a real app, we would add the token to a blacklist here
    return


@router.get("/auth/profile", response_model=UserRead)
async def get_profile(
    current_user: User = Depends(get_current_active_user)
):
    """
    Get current user profile information
    """
    return current_user


@router.put("/auth/profile", response_model=UserRead)
async def update_profile(
    user_update: UserUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_active_user)
):
    """
    Update current user profile information
    """
    # Check if email is being changed to an email that already exists
    if user_update.email and user_update.email != current_user.email:
        existing_user = UserService.get_user_by_email(session, user_update.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )
    
    updated_user = UserService.update_user(session, current_user.id, user_update)
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return updated_user


# TODO ENDPOINTS
@router.get("/todos", response_model=PaginatedTodos)
async def list_todos(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    due_date_from: Optional[str] = None,
    due_date_to: Optional[str] = None,
    search: Optional[str] = None,
    sort: Optional[str] = None,
    page: int = 1,
    limit: int = 10,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    List todos for the authenticated user with optional filters
    """
    # Parse parameters
    from datetime import datetime
    status_enum = None
    if status:
        try:
            status_enum = TodoStatus(status)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid status parameter"
            )
    
    priority_enum = None
    if priority:
        try:
            priority_enum = TodoPriority(priority)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid priority parameter"
            )
    
    due_from_dt = None
    if due_date_from:
        try:
            due_from_dt = datetime.fromisoformat(due_date_from.replace('Z', '+00:00'))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid due_date_from format"
            )
    
    due_to_dt = None
    if due_date_to:
        try:
            due_to_dt = datetime.fromisoformat(due_date_to.replace('Z', '+00:00'))
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid due_date_to format"
            )
    
    # Validate pagination parameters
    if page < 1:
        page = 1
    if limit < 1 or limit > 100:
        limit = 10
    
    # Get todos
    todos = TodoService.list_todos(
        session=session,
        user_id=current_user.id,
        status=status_enum,
        priority=priority_enum,
        due_date_from=due_from_dt,
        due_date_to=due_to_dt,
        search=search,
        sort=sort,
        page=page,
        limit=limit
    )
    
    # Convert to response format
    todo_list = [TodoRead.from_orm(todo) for todo in todos]
    
    # Calculate pagination metadata
    total = len(todo_list)  # This would require a separate count query in a real implementation
    total_pages = (total + limit - 1) // limit if limit > 0 else 1
    
    return PaginatedTodos(
        items=todo_list,
        pagination={
            "page": page,
            "limit": limit,
            "total": total,
            "total_pages": total_pages
        }
    )


@router.post("/todos", response_model=TodoRead, status_code=status.HTTP_201_CREATED)
async def create_todo(
    todo_create: TodoCreate,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Create a new todo for the authenticated user
    """
    todo = TodoService.create_todo(
        session=session,
        todo_create=todo_create,
        user_id=current_user.id
    )
    return TodoRead.from_orm(todo)


@router.get("/todos/{todo_id}", response_model=TodoRead)
async def get_todo(
    todo_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Get a specific todo by ID
    """
    todo = TodoService.get_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id
    )
    
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    return TodoRead.from_orm(todo)


@router.put("/todos/{todo_id}", response_model=TodoRead)
async def update_todo(
    todo_id: uuid.UUID,
    todo_update: TodoUpdate,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Update an existing todo
    """
    todo = TodoService.update_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id,
        todo_update=todo_update
    )
    
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    return TodoRead.from_orm(todo)


@router.patch("/todos/{todo_id}/complete", response_model=TodoRead)
async def complete_todo(
    todo_id: uuid.UUID,
    todo_complete: TodoComplete,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Mark a todo as completed or incomplete
    """
    todo = TodoService.complete_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id,
        completed=todo_complete.completed
    )
    
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )
    
    return TodoRead.from_orm(todo)


@router.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(
    todo_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Delete a specific todo
    """
    success = TodoService.delete_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )


@router.get("/todos/search", response_model=List[TodoRead])
async def search_todos(
    q: str,
    limit: int = 20,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Search todos with keyword matching
    """
    if not q or len(q.strip()) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Search query cannot be empty"
        )
    
    if limit < 1 or limit > 100:
        limit = 20
    
    todos = TodoService.search_todos(
        session=session,
        user_id=current_user.id,
        query=q.strip(),
        limit=limit
    )
    
    return [TodoRead.from_orm(todo) for todo in todos]


# AI ENDPOINTS (Placeholder - will be implemented in Phase III)
@router.post("/ai/todos", response_model=APIResponse)
async def process_ai_command(
    ai_request: AICommandRequest,
    current_user: User = Depends(get_current_active_user)
):
    """
    Process natural language input to create or modify todos
    Placeholder implementation - will be fully implemented in Phase III
    """
    # In Phase III, this will call the AI service to process the command
    # For now, return a mock response
    response_data = {
        "action": "create",  # This would be determined by the AI
        "message": f"Command '{ai_request.command}' processed for user {current_user.email}",
        "language": ai_request.language
    }
    
    return APIResponse(data=response_data)


@router.get("/ai/suggestions", response_model=APIResponse)
async def get_ai_suggestions(
    type: str = "all",
    current_user: User = Depends(get_current_active_user)
):
    """
    Get AI-powered suggestions for the user
    Placeholder implementation - will be fully implemented in Phase III
    """
    # In Phase III, this will call the AI service to generate suggestions
    # For now, return mock suggestions
    suggestions = []
    
    if type == "priority" or type == "all":
        suggestions.append({
            "type": "priority",
            "value": "high",
            "confidence": 0.85,
            "rationale": "Based on due date and keywords"
        })
    
    if type == "time" or type == "all":
        suggestions.append({
            "type": "time",
            "value": "2023-12-31T09:00:00Z",
            "confidence": 0.70,
            "rationale": "Based on user's working hours"
        })
    
    response_data = {
        "suggestions": suggestions,
        "user_id": str(current_user.id)
    }
    
    return APIResponse(data=response_data)


@router.post("/ai/voice", response_model=APIResponse)
async def process_voice_command(
    voice_request: VoiceCommandRequest,
    current_user: User = Depends(get_current_active_user)
):
    """
    Process voice command input
    Placeholder implementation - will be fully implemented in Phase III
    """
    # In Phase III, this will process the audio data and convert to text
    # For now, return a mock response
    response_data = {
        "transcript": "This is a mock transcription of the voice command",
        "action": "create",
        "message": f"Voice command processed in {voice_request.language} for user {current_user.email}"
    }
    
    return APIResponse(data=response_data)