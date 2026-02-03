"""
API routes for the Todo Application backend
Implements all endpoints as specified in the API specification
"""

from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import Session
from typing import List, Optional
import uuid
from datetime import datetime, timedelta
from .database import get_session
from .models import User, Todo, TodoStatus, TodoPriority
from .schemas import (LoginRequest,
    UserCreate, UserUpdate, UserRead,
    TodoCreate, TodoUpdate, TodoComplete, TodoRead,
    ProjectCreate, ProjectUpdate, ProjectRead,
    Token, PaginatedTodos, PaginatedProjects,
    AICommandRequest, AISuggestionRequest, VoiceCommandRequest,
    APIResponse, APIError
)
from .services import UserService, TodoService
from .auth import (
    get_current_user, get_current_active_user
)
from .auth import authenticate_user, create_access_token
import os

# Get access token expiration from environment, default to 30 minutes
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

# Create the API router
router = APIRouter()


# AUTHENTICATION ENDPOINTS
# Note: With Better Auth, registration and login happen on the frontend
# These endpoints are kept for compatibility but should primarily validate tokens
@router.post("/auth/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register_user(
    user_create: UserCreate,
    session: Session = Depends(get_session)
):
    """
    Register a new user account
    NOTE: In Better Auth implementation, this would typically be handled by the frontend
    This endpoint is maintained for compatibility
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
    login_request: LoginRequest,
    session: Session = Depends(get_session)
):
    """
    Authenticate a user and return JWT tokens
    NOTE: In Better Auth implementation, this would typically be handled by the frontend
    This endpoint is maintained for compatibility
    """
    # This endpoint is maintained for compatibility but login should happen via Better Auth
    user = authenticate_user(session, login_request.email, login_request.password)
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
    Note: In Better Auth implementation, logout happens on the frontend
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
    All data is isolated to the authenticated user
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

    # Get todos - user isolation is enforced by passing current_user.id
    todos = TodoService.list_todos(
        session=session,
        user_id=current_user.id,  # User isolation: only fetch todos for this user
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
    The todo will be associated with the authenticated user
    """
    todo = TodoService.create_todo(
        session=session,
        todo_create=todo_create,
        user_id=current_user.id  # User isolation: associate todo with current user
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
    User isolation: only return the todo if it belongs to the authenticated user
    """
    todo = TodoService.get_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id  # User isolation: only fetch if it belongs to current user
    )

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or does not belong to the authenticated user"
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
    User isolation: only allow updates if the todo belongs to the authenticated user
    """
    todo = TodoService.update_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id,  # User isolation: only update if it belongs to current user
        todo_update=todo_update
    )

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or does not belong to the authenticated user"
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
    User isolation: only allow updates if the todo belongs to the authenticated user
    """
    todo = TodoService.complete_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id,  # User isolation: only update if it belongs to current user
        completed=todo_complete.completed
    )

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or does not belong to the authenticated user"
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
    User isolation: only allow deletion if the todo belongs to the authenticated user
    """
    success = TodoService.delete_todo(
        session=session,
        todo_id=todo_id,
        user_id=current_user.id  # User isolation: only delete if it belongs to current user
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or does not belong to the authenticated user"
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
    User isolation: only search within the authenticated user's todos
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
        user_id=current_user.id,  # User isolation: only search within current user's todos
        query=q.strip(),
        limit=limit
    )

    return [TodoRead.from_orm(todo) for todo in todos]


# PROJECT ENDPOINTS
@router.get("/projects", response_model=PaginatedProjects)
async def list_projects(
    status: Optional[str] = None,
    search: Optional[str] = None,
    sort: Optional[str] = None,
    page: int = 1,
    limit: int = 10,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    List projects for the authenticated user with optional filters
    All data is isolated to the authenticated user
    """
    # Validate pagination parameters
    if page < 1:
        page = 1
    if limit < 1 or limit > 100:
        limit = 10

    # Get projects - user isolation is enforced by passing current_user.id
    projects = ProjectService.list_projects(
        session=session,
        user_id=current_user.id,  # User isolation: only fetch projects for this user
        status=status,
        search=search,
        sort=sort,
        page=page,
        limit=limit
    )

    # Convert to response format
    project_list = [ProjectRead.from_orm(project) for project in projects]

    # Calculate pagination metadata
    total = len(projects)  # This would require a separate count query in a real implementation
    total_pages = (total + limit - 1) // limit if limit > 0 else 1

    return PaginatedProjects(
        items=project_list,
        pagination={
            "page": page,
            "limit": limit,
            "total": total,
            "total_pages": total_pages
        }
    )


@router.post("/projects", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
async def create_project(
    project_create: ProjectCreate,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Create a new project for the authenticated user
    The project will be associated with the authenticated user
    """
    project = ProjectService.create_project(
        session=session,
        project_create=project_create,
        owner_id=current_user.id  # User isolation: associate project with current user
    )
    return ProjectRead.from_orm(project)


@router.get("/projects/{project_id}", response_model=ProjectRead)
async def get_project(
    project_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Get a specific project by ID
    User isolation: only return the project if it belongs to the authenticated user
    """
    project = ProjectService.get_project(
        session=session,
        project_id=project_id,
        user_id=current_user.id  # User isolation: only fetch if it belongs to current user
    )

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or does not belong to the authenticated user"
        )

    return ProjectRead.from_orm(project)


@router.put("/projects/{project_id}", response_model=ProjectRead)
async def update_project(
    project_id: uuid.UUID,
    project_update: ProjectUpdate,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Update an existing project
    User isolation: only allow updates if the project belongs to the authenticated user
    """
    project = ProjectService.update_project(
        session=session,
        project_id=project_id,
        user_id=current_user.id,  # User isolation: only update if it belongs to current user
        project_update=project_update
    )

    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or does not belong to the authenticated user"
        )

    return ProjectRead.from_orm(project)


@router.delete("/projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(
    project_id: uuid.UUID,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Delete a specific project
    User isolation: only allow deletion if the project belongs to the authenticated user
    """
    success = ProjectService.delete_project(
        session=session,
        project_id=project_id,
        user_id=current_user.id  # User isolation: only delete if it belongs to current user
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or does not belong to the authenticated user"
        )


@router.get("/projects/search", response_model=List[ProjectRead])
async def search_projects(
    q: str,
    limit: int = 20,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Search projects with keyword matching
    User isolation: only search within the authenticated user's projects
    """
    if not q or len(q.strip()) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Search query cannot be empty"
        )

    if limit < 1 or limit > 100:
        limit = 20

    projects = ProjectService.search_projects(
        session=session,
        user_id=current_user.id,  # User isolation: only search within current user's projects
        query=q.strip(),
        limit=limit
    )

    return [ProjectRead.from_orm(project) for project in projects]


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
