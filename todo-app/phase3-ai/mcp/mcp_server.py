"""
MCP Server initialization for Phase III Todo AI Chatbot.
Provides stateless tools for task management operations.
"""

import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from dotenv import load_dotenv
from tools.add_task import add_task
from tools.list_tasks import list_tasks
from tools.complete_task import complete_task
from tools.delete_task import delete_task
from tools.update_task import update_task

# Load environment variables
load_dotenv()

# Create MCP server instance
server = Server("todo-mcp-server")


@server.list_tools()
async def list_tools():
    """List available MCP tools."""
    return [
        {
            "name": "add_task",
            "description": "Create a new task with title, description, priority, due date, and tags",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "string", "format": "uuid"},
                    "title": {"type": "string", "minLength": 1, "maxLength": 200},
                    "description": {"type": "string"},
                    "priority": {"type": "string", "enum": ["low", "medium", "high"]},
                    "due_date": {"type": "string", "format": "date-time"},
                    "tags": {"type": "array", "items": {"type": "string"}}
                },
                "required": ["user_id", "title"]
            }
        },
        {
            "name": "list_tasks",
            "description": "Retrieve tasks with optional filters",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "string", "format": "uuid"},
                    "status": {"type": "string", "enum": ["pending", "completed", "all"]},
                    "priority": {"type": "string", "enum": ["low", "medium", "high"]},
                    "limit": {"type": "integer", "minimum": 1, "maximum": 100}
                },
                "required": ["user_id"]
            }
        },
        {
            "name": "complete_task",
            "description": "Mark a task as complete or incomplete",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "string", "format": "uuid"},
                    "task_id": {"type": "string", "format": "uuid"},
                    "completed": {"type": "boolean"}
                },
                "required": ["user_id", "task_id"]
            }
        },
        {
            "name": "delete_task",
            "description": "Delete a task permanently",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "string", "format": "uuid"},
                    "task_id": {"type": "string", "format": "uuid"}
                },
                "required": ["user_id", "task_id"]
            }
        },
        {
            "name": "update_task",
            "description": "Update task fields",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "string", "format": "uuid"},
                    "task_id": {"type": "string", "format": "uuid"},
                    "title": {"type": "string"},
                    "description": {"type": "string"},
                    "priority": {"type": "string", "enum": ["low", "medium", "high"]},
                    "due_date": {"type": "string", "format": "date-time"},
                    "tags": {"type": "array", "items": {"type": "string"}}
                },
                "required": ["user_id", "task_id"]
            }
        }
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict):
    """Handle tool execution."""
    if name == "add_task":
        return await add_task(**arguments)
    elif name == "list_tasks":
        return await list_tasks(**arguments)
    elif name == "complete_task":
        return await complete_task(**arguments)
    elif name == "delete_task":
        return await delete_task(**arguments)
    elif name == "update_task":
        return await update_task(**arguments)
    else:
        raise ValueError(f"Unknown tool: {name}")


async def main():
    """Run MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
