"""
OpenAI Agent with MCP tools integration for todo chatbot.
"""

import json
import asyncio
from typing import List, Dict, Any, Optional
from uuid import UUID
from datetime import datetime

from agents import Agent, Runner
from agents.mcp import MCPServer

from models import Message


class ChatAgent:
    """AI agent for processing natural language todo commands using MCP tools."""

    def __init__(self):
        """Initialize the chat agent with MCP tools."""
        # Initialize OpenAI client
        self.client = OpenAI()

        # Initialize MCP server connection
        self.mcp_server = MCPServer(
            name="todo-mcp",
            params={"command": "python", "args": ["mcp/mcp_server.py"]}
        )

        # Initialize the agent with instructions and tools
        self.agent = Agent(
            name="todo-assistant",
            instructions=self._get_system_prompt(),
            mcp_servers=[self.mcp_server]
        )

    def _get_system_prompt(self) -> str:
        """Get the system prompt for the agent."""
        return """You are a helpful AI assistant that helps users manage their todo lists.

You have access to the following tools:
- add_task: Create new tasks
- list_tasks: View existing tasks
- complete_task: Mark tasks as complete/incomplete
- delete_task: Remove tasks
- update_task: Modify existing tasks

Follow these guidelines:
1. Be conversational and helpful
2. When adding tasks, extract title, description, priority, due_date, and tags from user input
3. When listing tasks, use appropriate filters based on user request
4. Always confirm actions with the user before making changes
5. Be specific about what you're doing
6. If a task ID is needed but not provided, ask the user or list tasks first
7. Handle errors gracefully and provide helpful error messages

Respond in a friendly, concise manner that confirms what action was taken.
Example response format: "I've added 'Buy groceries' to your todo list with high priority."
"""

    def _format_conversation_history(self, messages: List[Message]) -> List[Dict[str, str]]:
        """
        Format conversation history for the agent.

        Args:
            messages: List of Message objects from database

        Returns:
            Formatted conversation history for the agent
        """
        history = []
        for msg in messages:
            history.append({
                "role": msg.role,
                "content": msg.content
            })
        return history

    async def process_message(
        self,
        user_id: UUID,
        message: str,
        conversation_history: Optional[List[Message]] = None
    ) -> Dict[str, Any]:
        """
        Process user message and generate AI response using MCP tools.

        Args:
            user_id: User ID for context
            message: User's message
            conversation_history: Optional conversation history

        Returns:
            Dict with AI response and any tool calls made
        """
        try:
            # Format context with user_id for tool calls
            context = f"""User ID: {user_id}
Current time: {datetime.now().isoformat()}

User message: {message}"""

            # Format conversation history if provided
            if conversation_history:
                history = self._format_conversation_history(conversation_history)
                # Add historical context to system prompt
                formatted_history = "\n".join([
                    f"{msg['role'].title()}: {msg['content']}" for msg in history[-5:]
                ])
                context = f"Conversation history:\n{formatted_history}\n\n{context}"

            # Run the agent
            result = await Runner.run(
                agent=self.agent,
                input=context,
                max_turns=10
            )

            # Extract final response
            final_output = result.final_output

            return {
                "response": final_output,
                "tool_calls": result.tool_calls if hasattr(result, 'tool_calls') else [],
                "status": "success"
            }

        except Exception as e:
            return {
                "response": f"I apologize, but I encountered an error: {str(e)}",
                "tool_calls": [],
                "status": "error",
                "error": str(e)
            }

    async def connect(self):
        """Connect to the MCP server."""
        await self.mcp_server.connect()

    async def disconnect(self):
        """Disconnect from the MCP server."""
        await self.mcp_server.disconnect()
