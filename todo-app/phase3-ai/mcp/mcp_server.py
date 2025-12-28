"""
Model Context Protocol (MCP) components for the Todo Application
Implements the MCP specification from the project requirements
"""

import json
from typing import Dict, Any, List, Optional, Callable
from pydantic import BaseModel
from enum import Enum
import asyncio
import uuid
from datetime import datetime


class ContextType(str, Enum):
    TODO_CONTEXT = "todo_context"
    USER_PROFILE = "user_profile"
    AI_INTERACTION = "ai_interaction"
    LANGUAGE_CONTEXT = "language_context"


class ToolType(str, Enum):
    TODO_MANAGEMENT = "todo_management"
    NATURAL_LANGUAGE_PROCESSING = "natural_language_processing"
    VOICE_PROCESSING = "voice_processing"
    ANALYTICS = "analytics"


class MCPContext(BaseModel):
    """Base model for MCP contexts"""
    id: str
    type: ContextType
    data: Dict[str, Any]
    created_at: datetime
    updated_at: datetime


class MCPTask(BaseModel):
    """Model for MCP tasks/tools"""
    id: str
    name: str
    type: ToolType
    description: str
    parameters: Dict[str, Any]
    handler: Callable


class MCPContextProvider:
    """
    Context provider for MCP - manages different context types
    """
    
    def __init__(self):
        self.contexts: Dict[str, MCPContext] = {}
        self.context_templates: Dict[ContextType, Dict[str, Any]] = {
            ContextType.TODO_CONTEXT: {
                "todos": [],
                "filters": {},
                "current_view": "all"
            },
            ContextType.USER_PROFILE: {
                "user_id": "",
                "preferences": {
                    "theme": "light",
                    "language": "en",
                    "timezone": "UTC",
                    "working_hours": {
                        "start": "09:00",
                        "end": "17:00"
                    }
                },
                "usage_stats": {
                    "todos_created": 0,
                    "ai_interactions": 0,
                    "active_days": 0
                }
            },
            ContextType.AI_INTERACTION: {
                "conversation_history": [],
                "current_session": {},
                "suggestions_history": []
            },
            ContextType.LANGUAGE_CONTEXT: {
                "current_language": "en",
                "supported_languages": ["en", "ur"],
                "translation_cache": {}
            }
        }
    
    async def get_context(self, context_type: ContextType, user_id: str) -> Optional[MCPContext]:
        """Get a specific context for a user"""
        context_id = f"{context_type.value}_{user_id}"
        
        if context_id in self.contexts:
            return self.contexts[context_id]
        
        # Create a new context if it doesn't exist
        new_context = MCPContext(
            id=context_id,
            type=context_type,
            data=self.context_templates[context_type].copy(),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        new_context.data["user_id"] = user_id
        
        self.contexts[context_id] = new_context
        return new_context
    
    async def update_context(self, context: MCPContext) -> MCPContext:
        """Update an existing context"""
        context.updated_at = datetime.now()
        self.contexts[context.id] = context
        return context
    
    async def get_all_contexts(self) -> List[MCPContext]:
        """Get all contexts"""
        return list(self.contexts.values())


class MCPTaskProvider:
    """
    Tool provider for MCP - manages different tools available to AI agents
    """
    
    def __init__(self):
        self.tasks: Dict[str, MCPTask] = {}
        self._initialize_tasks()
    
    def _initialize_tasks(self):
        """Initialize default tasks based on the spec"""
        # Todo management tools
        self._add_task(
            "create-todo",
            ToolType.TODO_MANAGEMENT,
            "Creates a new todo item",
            {
                "title": {"type": "string", "required": True},
                "description": {"type": "string", "required": False},
                "priority": {"type": "string", "required": False, "enum": ["low", "medium", "high", "urgent"]},
                "due_date": {"type": "string", "required": False},  # ISO 8601 format
                "tags": {"type": "array", "required": False, "items": {"type": "string"}}
            },
            self._create_todo_handler
        )
        
        self._add_task(
            "update-todo",
            ToolType.TODO_MANAGEMENT,
            "Updates an existing todo item",
            {
                "id": {"type": "string", "required": True},
                "title": {"type": "string", "required": False},
                "description": {"type": "string", "required": False},
                "priority": {"type": "string", "required": False, "enum": ["low", "medium", "high", "urgent"]},
                "due_date": {"type": "string", "required": False},
                "status": {"type": "string", "required": False, "enum": ["pending", "in-progress", "completed"]},
                "tags": {"type": "array", "required": False, "items": {"type": "string"}}
            },
            self._update_todo_handler
        )
        
        # Natural language processing tools
        self._add_task(
            "parse-natural-language",
            ToolType.NATURAL_LANGUAGE_PROCESSING,
            "Parses natural language command",
            {
                "command": {"type": "string", "required": True},
                "language": {"type": "string", "required": True}
            },
            self._parse_natural_language_handler
        )
        
        # Priority suggestion tool
        self._add_task(
            "suggest-priority",
            ToolType.ANALYTICS,
            "Suggests priority level for a task",
            {
                "title": {"type": "string", "required": True},
                "description": {"type": "string", "required": False},
                "due_date": {"type": "string", "required": False}
            },
            self._suggest_priority_handler
        )
        
        # Language detection tool
        self._add_task(
            "detect-language",
            ToolType.NATURAL_LANGUAGE_PROCESSING,
            "Detects the language of input text",
            {
                "text": {"type": "string", "required": True}
            },
            self._detect_language_handler
        )
    
    def _add_task(self, name: str, type: ToolType, description: str, parameters: Dict[str, Any], handler: Callable):
        """Add a task to the provider"""
        task = MCPTask(
            id=str(uuid.uuid4()),
            name=name,
            type=type,
            description=description,
            parameters=parameters,
            handler=handler
        )
        self.tasks[name] = task
    
    async def execute_task(self, task_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a task with given parameters"""
        if task_name not in self.tasks:
            raise ValueError(f"Task '{task_name}' not found")
        
        task = self.tasks[task_name]
        return await task.handler(parameters)
    
    async def get_task(self, task_name: str) -> Optional[MCPTask]:
        """Get a specific task definition"""
        return self.tasks.get(task_name)
    
    async def get_all_tasks(self) -> List[MCPTask]:
        """Get all available tasks"""
        return list(self.tasks.values())
    
    # Task handlers
    async def _create_todo_handler(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Handler for create-todo task"""
        # In a real implementation, this would call the actual todo service
        # For demo purposes, we'll return mock data
        todo_id = str(uuid.uuid4())
        created_todo = {
            "id": todo_id,
            "title": parameters.get("title"),
            "description": parameters.get("description", ""),
            "status": "pending",
            "priority": parameters.get("priority", "medium"),
            "due_date": parameters.get("due_date"),
            "completed_at": None,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "user_id": parameters.get("user_id", "unknown"),
            "tags": parameters.get("tags", [])
        }
        
        # In a real system, this would save to database
        print(f"Created todo: {created_todo}")
        return {"result": "success", "todo": created_todo}
    
    async def _update_todo_handler(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Handler for update-todo task"""
        # In a real implementation, this would call the actual todo service
        # For demo purposes, we'll return mock data
        updated_todo = {
            "id": parameters.get("id"),
            "title": parameters.get("title"),
            "description": parameters.get("description"),
            "status": parameters.get("status", "pending"),
            "priority": parameters.get("priority"),
            "due_date": parameters.get("due_date"),
            "completed_at": parameters.get("completed_at"),
            "created_at": parameters.get("created_at", datetime.now().isoformat()),
            "updated_at": datetime.now().isoformat(),
            "user_id": parameters.get("user_id", "unknown"),
            "tags": parameters.get("tags", [])
        }
        
        # Filter out None values to keep only the updated fields
        filtered_todo = {k: v for k, v in updated_todo.items() if v is not None}
        
        print(f"Updated todo: {filtered_todo}")
        return {"result": "success", "todo": filtered_todo}
    
    async def _parse_natural_language_handler(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Handler for parse-natural-language task"""
        # In a real implementation, this would use the NLP agent
        command = parameters.get("command", "")
        language = parameters.get("language", "en")
        
        # This is a simplified version - in reality, we'd call the actual NLP agent
        # For now, we'll do basic parsing
        
        action = "create"  # Default action
        title = command  # For simplicity, treat entire command as title
        
        # Try to identify action from command
        if any(word in command.lower() for word in ["complete", "done", "finish"]):
            action = "complete"
        elif any(word in command.lower() for word in ["update", "change", "modify"]):
            action = "update"
        elif any(word in command.lower() for word in ["delete", "remove"]):
            action = "delete"
        elif any(word in command.lower() for word in ["find", "search", "show"]):
            action = "search"
        
        result = {
            "action": action,
            "parameters": {
                "title": title,
                "language": language
            },
            "confidence": 0.8,
            "explanation": f"Parsed command '{command}' in {language}"
        }
        
        print(f"Parsed natural language: {result}")
        return {"result": result}
    
    async def _suggest_priority_handler(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Handler for suggest-priority task"""
        title = parameters.get("title", "")
        description = parameters.get("description", "")
        due_date = parameters.get("due_date")
        
        # Simple priority logic (this would be more sophisticated in a real implementation)
        priority = "medium"  # Default
        
        # Check for urgency indicators
        urgent_indicators = ["urgent", "asap", "immediately", "critical", "emergency", "important", "deadline"]
        text_to_check = f"{title} {description}".lower()
        
        if any(indicator in text_to_check for indicator in urgent_indicators):
            priority = "urgent"
        elif "high" in text_to_check or "important" in text_to_check:
            priority = "high"
        elif "low" in text_to_check:
            priority = "low"
        
        # Consider due date if provided
        if due_date:
            try:
                from datetime import datetime, timedelta
                due_dt = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
                time_diff = due_dt - datetime.now()
                
                if time_diff.days <= 1:
                    priority = "urgent"  # Override with urgent if due very soon
            except:
                pass  # Invalid date format
        
        confidence = 0.75  # Base confidence
        if any(indicator in text_to_check for indicator in urgent_indicators):
            confidence = 0.9
        
        result = {
            "suggested_priority": priority,
            "confidence": confidence,
            "rationale": f"Based on keywords in title and description{' and due date proximity' if due_date else ''}"
        }
        
        print(f"Suggested priority: {result}")
        return {"result": result}
    
    async def _detect_language_handler(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Handler for detect-language task"""
        text = parameters.get("text", "")
        
        # Simple language detection based on character sets
        # This is a basic implementation; in production, use a proper language detection tool
        if any(ord(char) > 127 for char in text):
            # Check for Arabic/Persian characters (Urdu uses Arabic script)
            arabic_count = sum(1 for char in text if 0x0600 <= ord(char) <= 0x06FF)
            if arabic_count > len(text) * 0.3:  # If more than 30% are Arabic characters
                detected_lang = "ur"
                confidence = 0.9
            else:
                detected_lang = "en"  # Default to English for now
                confidence = 0.6
        else:
            detected_lang = "en"
            confidence = 0.95  # High confidence for English when only ASCII characters
        
        result = {
            "detected_language": detected_lang,
            "confidence": confidence
        }
        
        print(f"Detected language: {result}")
        return {"result": result}


class MCPManager:
    """
    Main MCP manager that coordinates context and task providers
    """
    
    def __init__(self):
        self.context_provider = MCPContextProvider()
        self.task_provider = MCPTaskProvider()
    
    async def get_available_contexts(self) -> List[ContextType]:
        """Get all available context types"""
        return list(ContextType)
    
    async def get_context(self, context_type: ContextType, user_id: str) -> Optional[MCPContext]:
        """Get a specific context for a user"""
        return await self.context_provider.get_context(context_type, user_id)
    
    async def update_context(self, context: MCPContext) -> MCPContext:
        """Update an existing context"""
        return await self.context_provider.update_context(context)
    
    async def execute_task(self, task_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a specific task"""
        return await self.task_provider.execute_task(task_name, parameters)
    
    async def get_task_schema(self, task_name: str) -> Optional[Dict[str, Any]]:
        """Get the schema/parameters for a specific task"""
        task = await self.task_provider.get_task(task_name)
        if task:
            return {
                "name": task.name,
                "description": task.description,
                "parameters": task.parameters
            }
        return None


# Example usage
async def main():
    # Initialize the MCP manager
    mcp_manager = MCPManager()
    
    # Example: Get a todo context for a user
    user_id = "user123"
    todo_context = await mcp_manager.get_context(ContextType.TODO_CONTEXT, user_id)
    print(f"Todo context for user {user_id}: {todo_context.data}")
    
    # Example: Execute a task to create a todo
    task_params = {
        "title": "Buy groceries",
        "description": "Milk, bread, eggs, fruits",
        "priority": "medium",
        "user_id": user_id
    }
    
    result = await mcp_manager.execute_task("create-todo", task_params)
    print(f"Task result: {result}")
    
    # Example: Use the language detection task
    lang_detection_params = {
        "text": "This is an English sentence."
    }
    
    lang_result = await mcp_manager.execute_task("detect-language", lang_detection_params)
    print(f"Language detection result: {lang_result}")
    
    # Example: Use the priority suggestion task
    priority_params = {
        "title": "Fix critical security vulnerability",
        "description": "Patch the authentication system"
    }
    
    priority_result = await mcp_manager.execute_task("suggest-priority", priority_params)
    print(f"Priority suggestion result: {priority_result}")


if __name__ == "__main__":
    asyncio.run(main())