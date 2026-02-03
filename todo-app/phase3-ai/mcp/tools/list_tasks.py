"""
MCP tool for listing tasks.
Retrieves tasks with optional filters (status, priority, limit).
"""

from typing import Dict, Any, Optional, List
from datetime import datetime
import asyncpg
import os


async def list_tasks(
    user_id: str,
    status: Optional[str] = "all",
    priority: Optional[str] = None,
    limit: Optional[int] = 50
) -> Dict[str, Any]:
    """
    List tasks for the user with optional filters.

    Args:
        user_id: User UUID
        status: Filter by status ('pending', 'completed', 'all')
        priority: Filter by priority ('low', 'medium', 'high')
        limit: Maximum number of tasks to return (1-100)

    Returns:
        Dict with tasks array and count
    """
    try:
        # Validate inputs
        if status not in ["pending", "completed", "all", None]:
            return {
                "error": "invalid_status",
                "message": "Status must be 'pending', 'completed', or 'all'"
            }

        if priority and priority not in ["low", "medium", "high"]:
            return {
                "error": "invalid_priority",
                "message": "Priority must be 'low', 'medium', or 'high'"
            }

        if limit and (limit < 1 or limit > 100):
            return {
                "error": "invalid_limit",
                "message": "Limit must be between 1 and 100"
            }

        # Connect to database
        conn = await asyncpg.connect(os.getenv("DATABASE_URL"))

        try:
            # Build query
            query = "SELECT id, title, description, completed, priority, due_date, tags, created_at FROM tasks WHERE user_id = $1"
            params = [user_id]
            param_index = 2

            # Add status filter
            if status == "pending":
                query += f" AND completed = ${param_index}"
                params.append(False)
                param_index += 1
            elif status == "completed":
                query += f" AND completed = ${param_index}"
                params.append(True)
                param_index += 1

            # Add priority filter
            if priority:
                query += f" AND priority = ${param_index}"
                params.append(priority)
                param_index += 1

            # Add ordering and limit
            query += f" ORDER BY created_at DESC LIMIT ${param_index}"
            params.append(limit or 50)

            # Execute query
            rows = await conn.fetch(query, *params)

            # Format results
            tasks = []
            for row in rows:
                task = {
                    "task_id": str(row["id"]),
                    "title": row["title"],
                    "completed": row["completed"],
                    "created_at": row["created_at"].isoformat() if row["created_at"] else None
                }

                if row["description"]:
                    task["description"] = row["description"]
                if row["priority"]:
                    task["priority"] = row["priority"]
                if row["due_date"]:
                    task["due_date"] = row["due_date"].isoformat()
                if row["tags"]:
                    task["tags"] = row["tags"]

                tasks.append(task)

            return {
                "tasks": tasks,
                "count": len(tasks),
                "status": status or "all",
                "message": f"Found {len(tasks)} task(s)"
            }
        finally:
            await conn.close()

    except Exception as e:
        return {
            "error": "database_error",
            "message": f"Failed to list tasks: {str(e)}"
        }
