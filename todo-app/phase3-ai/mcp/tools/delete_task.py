"""
MCP tool for deleting tasks.
Permanently deletes a task from the user's todo list.
"""

from typing import Dict, Any
from uuid import UUID
import asyncpg
import os


async def delete_task(
    user_id: str,
    task_id: str
) -> Dict[str, Any]:
    """
    Delete a task permanently.

    Args:
        user_id: User UUID
        task_id: Task UUID

    Returns:
        Dict with deletion status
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
                "SELECT title FROM tasks WHERE id = $1 AND user_id = $2",
                UUID(task_id),
                UUID(user_id)
            )

            if not existing_task:
                return {
                    "error": "task_not_found",
                    "message": "Task not found or does not belong to user"
                }

            # Delete the task
            await conn.execute(
                "DELETE FROM tasks WHERE id = $1",
                UUID(task_id)
            )

            return {
                "task_id": task_id,
                "title": existing_task["title"],
                "status": "deleted",
                "message": f"Task '{existing_task['title']}' deleted successfully"
            }
        finally:
            await conn.close()

    except Exception as e:
        return {
            "error": "database_error",
            "message": f"Failed to delete task: {str(e)}"
        }
