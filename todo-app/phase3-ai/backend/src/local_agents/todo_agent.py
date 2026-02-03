"""
OpenAI Agents SDK integration for Phase III Todo AI Chatbot.
Configures agent with MCP tools and system prompt for task management.
"""

from openai import AsyncOpenAI
from typing import List, Dict, Any
import os


class TodoAgent:
    """AI agent for natural language task management."""
    
    def __init__(self):
        """Initialize OpenAI client and agent configuration."""
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview")
        self.max_tokens = int(os.getenv("OPENAI_MAX_TOKENS", "4000"))
        
        # System prompt for task creation recognition
        self.system_prompt = """You are a helpful AI assistant for managing todo tasks.

Your role is to help users manage their tasks through natural language conversation.

When users want to create tasks, they might say:
- "Add [task]"
- "Create a reminder to [task]"
- "Remember I need to [task]"
- "Add [task] with description: [description]"
- "Add urgent task to [task]" (high priority)

Extract the following information from user messages:
- title: The main task description (required)
- description: Additional details (optional)
- priority: low, medium, or high (optional, infer from words like "urgent", "important")
- due_date: When the task is due (optional)
- tags: Relevant tags (optional)

When you identify a task creation request, call the add_task tool with the extracted parameters.

Always confirm task creation with a friendly message including the task title and any specified details.
"""
    
    async def process_message(
        self,
        message: str,
        conversation_history: List[Dict[str, str]] = None
    ) -> str:
        """
        Process user message and generate response.
        
        Args:
            message: User's message
            conversation_history: Previous messages in conversation
            
        Returns:
            str: AI assistant's response
        """
        # Build messages for API call
        messages = [{"role": "system", "content": self.system_prompt}]
        
        # Add conversation history
        if conversation_history:
            messages.extend(conversation_history[-20:])  # Last 20 messages for context
        
        # Add current message
        messages.append({"role": "user", "content": message})
        
        try:
            # Call OpenAI API
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=self.max_tokens,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"I apologize, but I encountered an error processing your request: {str(e)}"
    
    async def process_with_tools(
        self,
        message: str,
        conversation_history: List[Dict[str, str]] = None,
        available_tools: List[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Process message with tool calling capability.
        
        Args:
            message: User's message
            conversation_history: Previous messages
            available_tools: MCP tools available to agent
            
        Returns:
            Dict with response and tool calls
        """
        # Build messages
        messages = [{"role": "system", "content": self.system_prompt}]
        
        if conversation_history:
            messages.extend(conversation_history[-20:])
        
        messages.append({"role": "user", "content": message})
        
        try:
            # Call OpenAI API with tools
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=available_tools if available_tools else [],
                max_tokens=self.max_tokens,
                temperature=0.7
            )
            
            choice = response.choices[0]
            
            return {
                "message": choice.message.content if choice.message.content else "",
                "tool_calls": choice.message.tool_calls if hasattr(choice.message, 'tool_calls') else [],
                "finish_reason": choice.finish_reason
            }
            
        except Exception as e:
            return {
                "message": f"I apologize, but I encountered an error: {str(e)}",
                "tool_calls": [],
                "finish_reason": "error"
            }
