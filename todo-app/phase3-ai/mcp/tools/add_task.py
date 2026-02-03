"""
MCP tool for adding tasks.
Creates a new task with title, description, priority, due date, and tags.
"""

from typing import Dict, Any, Optional, List
from uuid import UUID
from datetime import datetime
import asyncpg
import os


async def add_task(
    user_id: str,
    title: str,
    description: Optional[str] = None,
    priority: Optional[str] = None,
    due_date: Optional[str] = None,
    tags: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Add a new task for the user.
    
    Args:
        user_id: User UUID
        title: Task title (required)
        description: Optional task description
        priority: Optional priority (low, medium, high)
        due_date: Optional due date (ISO 8601 format)
        tags: Optional list of tags
        
    Returns:
        Dict with task_id, title, status, and message
    """
    try:
        # Validate inputs
        if not title or len(title.strip()) == 0:
            return {
                "error": "title_required",
                "message": "Task title cannot be empty"
            }
        
        if priority and priority not in ["low", "medium", "high"]:
            return {
                "error": "invalid_priority",
                "message": "Priority must be 'low', 'medium', or 'high'"
            }
        
        # Connect to database
        conn = await asyncpg.connect(os.getenv("DATABASE_URL"))
        
        try:
            # Insert task
            task_id = await conn.fetchval(
                """
                INSERT INTO tasks (user_id, title, description, priority, due_date, tags)
                VALUES ($1, $2, $3, $4, $5, $6)
                RETURNING id
                """,
                UUID(user_id),
                title.strip(),
                description,
                priority,
                datetime.fromisoformat(due_date) if due_date else None,
                tags or []
            )
            
            return {
                "task_id": str(task_id),
                "title": title.strip(),
                "status": "created",
                "message": f"Task '{title.strip()}' created successfully" + (f" with {priority} priority" if priority else "")
            }
        finally:
            await conn.close()
            
    except Exception as e:
        return {
            "error": "database_error",
            "message": f"Failed to create task: {str(e)}"
        }
