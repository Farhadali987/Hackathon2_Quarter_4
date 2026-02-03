"""
Tag API routes for Phase V
Implements RESTful endpoints for tag management
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List

from ..models.tag import Tag, TagCreate, TagUpdate, TagRead
from ..models.task import TaskRead
from ..services.tag_service import TagService
from ..database import get_session
from ..auth import get_current_user

router = APIRouter(prefix="/tags", tags=["tags"])


@router.post("/", response_model=TagRead, status_code=201)
async def create_tag(
    tag_data: TagCreate,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Create a new tag"""
    try:
        tag = await TagService.create_tag(
            session,
            current_user["id"],
            tag_data
        )
        return tag
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=List[TagRead])
async def get_tags(
    limit: int = Query(100, ge=1, le=200),
    offset: int = Query(0, ge=0),
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all tags for the current user"""
    tags = await TagService.get_user_tags(
        session,
        current_user["id"],
        limit=limit,
        offset=offset
    )
    return tags


@router.get("/popular", response_model=List[TagRead])
async def get_popular_tags(
    limit: int = Query(10, ge=1, le=50),
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get most used tags"""
    tags = await TagService.get_popular_tags(
        session,
        current_user["id"],
        limit=limit
    )
    return tags


@router.get("/search", response_model=List[TagRead])
async def search_tags(
    query: str = Query(..., min_length=1),
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Search tags by name"""
    tags = await TagService.search_tags(
        session,
        current_user["id"],
        query
    )
    return tags


@router.get("/{tag_id}", response_model=TagRead)
async def get_tag(
    tag_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get a specific tag by ID"""
    tag = await TagService.get_tag(
        session,
        tag_id,
        current_user["id"]
    )
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag


@router.get("/{tag_id}/tasks", response_model=List[TaskRead])
async def get_tag_tasks(
    tag_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all tasks with a specific tag"""
    tasks = await TagService.get_tasks_by_tag(
        session,
        tag_id,
        current_user["id"]
    )
    return tasks


@router.put("/{tag_id}", response_model=TagRead)
async def update_tag(
    tag_id: str,
    tag_data: TagUpdate,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Update a tag"""
    try:
        tag = await TagService.update_tag(
            session,
            tag_id,
            current_user["id"],
            tag_data
        )
        if not tag:
            raise HTTPException(status_code=404, detail="Tag not found")
        return tag
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{tag_id}", status_code=204)
async def delete_tag(
    tag_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Delete a tag"""
    success = await TagService.delete_tag(
        session,
        tag_id,
        current_user["id"]
    )
    if not success:
        raise HTTPException(status_code=404, detail="Tag not found")
    return None


@router.post("/tasks/{task_id}/tags/{tag_id}", status_code=201)
async def add_tag_to_task(
    task_id: str,
    tag_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Add a tag to a task"""
    success = await TagService.add_tag_to_task(
        session,
        task_id,
        tag_id,
        current_user["id"]
    )
    if not success:
        raise HTTPException(status_code=404, detail="Task or tag not found")
    return {"message": "Tag added to task successfully"}


@router.delete("/tasks/{task_id}/tags/{tag_id}", status_code=204)
async def remove_tag_from_task(
    task_id: str,
    tag_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Remove a tag from a task"""
    success = await TagService.remove_tag_from_task(
        session,
        task_id,
        tag_id,
        current_user["id"]
    )
    if not success:
        raise HTTPException(status_code=404, detail="Task or tag not found")
    return None


@router.get("/tasks/{task_id}/tags", response_model=List[TagRead])
async def get_task_tags(
    task_id: str,
    session: Session = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """Get all tags for a specific task"""
    tags = await TagService.get_task_tags(
        session,
        task_id,
        current_user["id"]
    )
    return tags
