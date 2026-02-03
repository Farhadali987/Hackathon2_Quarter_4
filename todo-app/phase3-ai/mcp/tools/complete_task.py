"""
MCP tool for completing tasks.
Marks a task as complete or incomplete.
"""

from typing import Dict, Any, Optional
from uuid import UUID
import asyncpg
import os


async def complete_task(
    user_id: str,
    task_id: str,
    completed: bool = True
) -> Dict[str, Any]:
    """
    Mark a task as complete or incomplete.

    Args:
        user_id: User UUID
        task_id: Task UUID
        completed: Completion status (True to complete, False to uncomplete)

    Returns:
        Dict with updated task information
    """
    try:
        # Validate inputs
        if not task_id:
            return {
                "error": "task_id_required",
                "message": "Task ID is required"
            }

        # Connect to database
        conn = await asyncpg.connect(os.getenv("DATABASE_URL"))

        try:
            # Check if task exists and belongs to user
            existing_task = await conn.fetchrow(
                "SELECT title, completed FROM tasks WHERE id = $1 AND user_id = $2",
                UUID(task_id),
                UUID(user_id)
            )

            if not existing_task:
                return {
                    "error": "task_not_found",
                    "message": "Task not found or does not belong to user"
                }

            # Update task completion status
            await conn.execute(
                "UPDATE tasks SET completed = $1, updated_at = NOW() WHERE id = $2",
                completed,
                UUID(task_id)
            )

            status_text = "completed" if completed else "marked as incomplete"

            return {
                "task_id": task_id,
                "title": existing_task["title"],
                "completed": completed,
                "status": "updated",
                "message": f"Task '{existing_task['title']}' {status_text}"
            }
        finally:
            await conn.close()

    except Exception as e:
        return {
            "error": "database_error",
            "message": f"Failed to update task: {str(e)}"
        }
