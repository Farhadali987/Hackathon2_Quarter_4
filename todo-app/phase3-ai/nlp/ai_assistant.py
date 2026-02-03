"""AI Assistant for Todo App

This module handles the integration with OpenAI's API to process natural language
requests and convert them into specific actions on the todo application.
"""
import os
from typing import Dict, Any, Optional
from uuid import UUID
from openai import OpenAI

# Import the task operation tools - adjust path as needed
try:
    # Try importing from the backend tools
    from backend.src.tools.task_operations import (
        add_task_tool,
        list_tasks_tool,
        complete_task_tool,
        delete_task_tool,
        update_task_tool
    )
except ImportError:
    # Fallback to direct import if the above fails
    import sys
    import os
    sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend', 'src'))
    from tools.task_operations import (
        add_task_tool,
        list_tasks_tool,
        complete_task_tool,
        delete_task_tool,
        update_task_tool
    )


class TodoAIAssistant:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.tools_map = {
            "add_task": add_task_tool,
            "list_tasks": list_tasks_tool,
            "complete_task": complete_task_tool,
            "delete_task": delete_task_tool,
            "update_task": update_task_tool
        }

    async def process_message(
        self, 
        user_message: str, 
        user_id: UUID, 
        conversation_history: Optional[list] = None
    ) -> Dict[str, Any]:
        """
        Process a user message and return an appropriate response.
        
        Args:
            user_message: The message from the user
            user_id: The ID of the user
            conversation_history: Previous messages in the conversation
            
        Returns:
            Dictionary containing the response and any action performed
        """
        # Prepare the conversation history for the AI
        messages = []
        
        # Add system message to set the context
        messages.append({
            "role": "system",
            "content": (
                "You are a helpful assistant for a todo application. "
                "You can help users manage their tasks by adding, listing, "
                "completing, updating, or deleting tasks. "
                "Use the appropriate functions to perform these actions. "
                "Always respond in a friendly and helpful manner."
            )
        })
        
        # Add conversation history if available
        if conversation_history:
            messages.extend(conversation_history)
        
        # Add the current user message
        messages.append({
            "role": "user",
            "content": user_message
        })
        
        # Define the tools available to the AI
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "add_task",
                    "description": "Add a new task to the user's todo list",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string", "description": "The ID of the user"},
                            "title": {"type": "string", "description": "The title of the task"},
                            "description": {"type": "string", "description": "The description of the task"},
                            "due_date": {"type": "string", "description": "The due date of the task in ISO format"},
                            "priority": {"type": "string", "description": "The priority of the task: low, medium, or high"}
                        },
                        "required": ["user_id", "title"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "list_tasks",
                    "description": "List all tasks for the user",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string", "description": "The ID of the user"}
                        },
                        "required": ["user_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "complete_task",
                    "description": "Mark a task as completed",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string", "description": "The ID of the user"},
                            "task_id": {"type": "string", "description": "The ID of the task to complete"}
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "delete_task",
                    "description": "Delete a task from the user's list",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string", "description": "The ID of the user"},
                            "task_id": {"type": "string", "description": "The ID of the task to delete"}
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "update_task",
                    "description": "Update a task's details",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "user_id": {"type": "string", "description": "The ID of the user"},
                            "task_id": {"type": "string", "description": "The ID of the task to update"},
                            "title": {"type": "string", "description": "The new title of the task"},
                            "description": {"type": "string", "description": "The new description of the task"},
                            "due_date": {"type": "string", "description": "The new due date of the task in ISO format"},
                            "priority": {"type": "string", "description": "The new priority of the task: low, medium, or high"},
                            "status": {"type": "string", "description": "The new status of the task: pending or completed"}
                        },
                        "required": ["user_id", "task_id"]
                    }
                }
            }
        ]
        
        try:
            # Call the OpenAI API
            response = self.client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
                messages=messages,
                tools=tools,
                tool_choice="auto"
            )
            
            # Get the response message
            response_message = response.choices[0].message
            
            # Check if the AI wants to call any tools
            tool_calls = response_message.tool_calls
            
            if tool_calls:
                # Process each tool call
                tool_results = []
                for tool_call in tool_calls:
                    function_name = tool_call.function.name
                    function_args = eval(tool_call.function.arguments)
                    
                    # Add user_id to function args if not present
                    if "user_id" not in function_args:
                        function_args["user_id"] = str(user_id)
                    
                    # Call the appropriate tool function
                    if function_name in self.tools_map:
                        # Execute the tool function
                        tool_result = await self.tools_map[function_name](function_args)
                        tool_results.append({
                            "tool_call_id": tool_call.id,
                            "output": str(tool_result)
                        })
                    else:
                        tool_results.append({
                            "tool_call_id": tool_call.id,
                            "output": f"Error: Unknown function {function_name}"
                        })
                
                # Get final response from AI with tool results
                messages.append(response_message)
                for tool_result in tool_results:
                    messages.append({
                        "role": "tool",
                        "content": tool_result["output"],
                        "tool_call_id": tool_result["tool_call_id"]
                    })
                
                final_response = self.client.chat.completions.create(
                    model=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
                    messages=messages
                )
                
                return {
                    "response_text": final_response.choices[0].message.content,
                    "action_performed": function_name,
                    "task_details": tool_result.get("output", {})
                }
            else:
                # No tools were called, return the AI's direct response
                return {
                    "response_text": response_message.content,
                    "action_performed": "none",
                    "task_details": None
                }
                
        except Exception as e:
            # Handle any errors in AI processing
            return {
                "response_text": "Sorry, I'm having trouble processing your request right now. Please try again later.",
                "action_performed": "error",
                "task_details": {"error": str(e)}
            }


# Create a global instance of the AI assistant
ai_assistant = TodoAIAssistant()


async def process_user_message(user_message: str, user_id: UUID, conversation_history: Optional[list] = None):
    """
    Process a user message using the AI assistant.
    
    Args:
        user_message: The message from the user
        user_id: The ID of the user
        conversation_history: Previous messages in the conversation
        
    Returns:
        Dictionary containing the response and any action performed
    """
    return await ai_assistant.process_message(user_message, user_id, conversation_history)