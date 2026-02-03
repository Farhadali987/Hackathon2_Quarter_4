"""
MCP tool for updating tasks.
Updates task fields (title, description, priority, due_date, tags).
"""

from typing import Dict, Any, Optional, List
from uuid import UUID
import asyncpg
import os


async def update_task(
    user_id: str,
    task_id: str,
    title: Optional[str] = None,
    description: Optional[str] = None,
    priority: Optional[str] = None,
    due_date: Optional[str] = None,
    tags: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Update task fields.

    Args:
        user_id: User UUID
        task_id: Task UUID
        title: New task title
        description: New description
        priority: New priority ('low', 'medium', 'high')
        due_date: New due date (ISO 8601 format)
        tags: New list of tags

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

        if title and len(title.strip()) == 0:
            return {
                "error": "title_empty",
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
            # Check if task exists and belongs to user
            existing_task = await conn.fetchrow(
                "SELECT title, description, priority, due_date, tags FROM tasks WHERE id = $1 AND user_id = $2",
                UUID(task_id),
                UUID(user_id)
            )

            if not existing_task:
                return {
                    "error": "task_not_found",
                    "message": "Task not found or does not belong to user"
                }

            # Build update query
            updates = []
            params = []
            param_index = 3  # Start after user_id and task_id

            if title is not None:
                updates.append(f"title = ${param_index}")
                params.append(title.strip())
                param_index += 1

            if description is not None:
                updates.append(f"description = ${param_index}")
                params.append(description)
                param_index += 1

            if priority is not None:
                updates.append(f"priority = ${param_index}")
                params.append(priority)
                param_index += 1

            if due_date is not None:
                updates.append(f"due_date = ${param_index}")
                params.append(due_date)
                param_index += 1

            if tags is not None:
                updates.append(f"tags = ${param_index}")
                params.append(tags)
                param_index += 1

            # Check if any updates were provided
            if not updates:
                return {
                    "task_id": task_id,
                    "status": "no_changes",
                    "message": "No fields to update were provided"
                }

            # Add updated_at to updates
            updates.append("updated_at = NOW()")

            # Build and execute query
            query = f"""
                UPDATE tasks
                SET {', '.join(updates)}
                WHERE id = $1 AND user_id = $2
                RETURNING title, description, priority, due_date, tags, completed
            """

            params.insert(0, UUID(task_id))
            params.insert(1, UUID(user_id))

            updated_task = await conn.fetchrow(query, *params)

            if not updated_task:
                return {
                    "error": "update_failed",
                    "message": "Failed to update task"
                }

            # Build response
            response = {
                "task_id": task_id,
                "title": updated_task["title"],
                "completed": updated_task["completed"],
                "status": "updated",
                "message": f"Task '{updated_task['title']}' updated successfully"
            }

            # Add optional fields if they were updated or have values
            if updated_task["description"]:
                response["description"] = updated_task["description"]
            if updated_task["priority"]:
                response["priority"] = updated_task["priority"]
            if updated_task["due_date"]:
                response["due_date"] = updated_task["due_date"].isoformat()
            if updated_task["tags"]:
                response["tags"] = updated_task["tags"]

            return response

        finally:
            await conn.close()

    except Exception as e:
        return {
            "error": "database_error",
            "message": f"Failed to update task: {str(e)}"
        }
