"""
Business logic services for Phase V with Dapr integration
Implements event sourcing and CQRS patterns
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid
from sqlmodel import Session
from uuid import UUID

# Import from previous phases
from ...phase2_webapp.backend.src.models import User, Todo, TodoTagLink
from ...phase2_webapp.backend.src.services import UserService
from .events import (
    EventType, TodoCreatedEvent, TodoUpdatedEvent, 
    TodoDeletedEvent, TodoCompletedEvent, TodoReopenedEvent,
    Event
)
from .dapr_service import DaprService, EventStoreService, TodoEventProcessor


class TodoCommandService:
    """
    Command service for CQRS pattern - handles write operations
    """
    
    def __init__(self, dapr_service: DaprService, event_processor: TodoEventProcessor):
        self.dapr_service = dapr_service
        self.event_processor = event_processor
    
    async def create_todo_command(self, session: Session, user_id: UUID, todo_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Create a todo via command (generates TodoCreatedEvent)"""
        try:
            # Generate a new ID for the todo
            todo_id = str(uuid.uuid4())
            
            # Prepare event data
            event_data = {
                "id": todo_id,
                "user_id": str(user_id),
                "title": todo_data.get("title"),
                "description": todo_data.get("description", ""),
                "status": todo_data.get("status", "pending"),
                "priority": todo_data.get("priority", "medium"),
                "due_date": todo_data.get("due_date"),
                "completed_at": None,
                "created_at": datetime.now().isoformat(),
                "updated_at": datetime.now().isoformat(),
                "tags": todo_data.get("tags", []),
                "metadata": todo_data.get("metadata", {})
            }
            
            # Create the event
            event = TodoCreatedEvent(
                id=str(uuid.uuid4()),
                source="todo-api",
                user_id=str(user_id),
                todo_id=todo_id,
                data=event_data,
                time=datetime.now()
            )
            
            # Process the event (this applies the change and updates read models)
            success = await self.event_processor.process_event(event)
            
            # Publish the event to Kafka via Dapr
            if success:
                await self.dapr_service.publish_event(event)
            
            return event_data if success else None
        except Exception as e:
            print(f"Error in create_todo_command: {e}")
            return None
    
    async def update_todo_command(self, session: Session, user_id: UUID, todo_id: str, update_data: Dict[str, Any]) -> bool:
        """Update a todo via command (generates TodoUpdatedEvent)"""
        try:
            # Get current todo state
            current_todo = await self.event_processor.get_todo(todo_id)
            if not current_todo or current_todo.get('user_id') != str(user_id):
                return False
            
            # Prepare event data with changes
            event_data = {
                "id": todo_id,
                "user_id": str(user_id),
                "changes": update_data
            }
            
            # Create the event
            event = TodoUpdatedEvent(
                id=str(uuid.uuid4()),
                source="todo-api",
                user_id=str(user_id),
                todo_id=todo_id,
                data=event_data,
                time=datetime.now()
            )
            
            # Process the event
            success = await self.event_processor.process_event(event)
            
            # Publish the event to Kafka via Dapr
            if success:
                await self.dapr_service.publish_event(event)
            
            return success
        except Exception as e:
            print(f"Error in update_todo_command: {e}")
            return False
    
    async def complete_todo_command(self, session: Session, user_id: UUID, todo_id: str) -> bool:
        """Complete a todo via command (generates TodoCompletedEvent)"""
        try:
            # Get current todo state
            current_todo = await self.event_processor.get_todo(todo_id)
            if not current_todo or current_todo.get('user_id') != str(user_id):
                return False
            
            # Prepare event data
            event_data = {
                "id": todo_id,
                "user_id": str(user_id),
                "completed_at": datetime.now().isoformat()
            }
            
            # Create the event
            event = TodoCompletedEvent(
                id=str(uuid.uuid4()),
                source="todo-api",
                user_id=str(user_id),
                todo_id=todo_id,
                data=event_data,
                time=datetime.now()
            )
            
            # Process the event
            success = await self.event_processor.process_event(event)
            
            # Publish the event to Kafka via Dapr
            if success:
                await self.dapr_service.publish_event(event)
            
            return success
        except Exception as e:
            print(f"Error in complete_todo_command: {e}")
            return False
    
    async def delete_todo_command(self, session: Session, user_id: UUID, todo_id: str) -> bool:
        """Delete a todo via command (generates TodoDeletedEvent)"""
        try:
            # Get current todo state
            current_todo = await self.event_processor.get_todo(todo_id)
            if not current_todo or current_todo.get('user_id') != str(user_id):
                return False
            
            # Prepare event data
            event_data = {
                "id": todo_id,
                "user_id": str(user_id)
            }
            
            # Create the event
            event = TodoDeletedEvent(
                id=str(uuid.uuid4()),
                source="todo-api",
                user_id=str(user_id),
                todo_id=todo_id,
                data=event_data,
                time=datetime.now()
            )
            
            # Process the event
            success = await self.event_processor.process_event(event)
            
            # Publish the event to Kafka via Dapr
            if success:
                await self.dapr_service.publish_event(event)
            
            return success
        except Exception as e:
            print(f"Error in delete_todo_command: {e}")
            return False


class TodoQueryService:
    """
    Query service for CQRS pattern - handles read operations
    """
    
    def __init__(self, event_processor: TodoEventProcessor):
        self.event_processor = event_processor
    
    async def get_todo(self, todo_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific todo from read model"""
        return await self.event_processor.get_todo(todo_id)
    
    async def get_user_todos(self, user_id: str) -> List[Dict[str, Any]]:
        """Get all todos for a user from read model"""
        # In a real implementation, this might use a more sophisticated query
        # For this example, we'll just return all todos for the user
        # (Implementation would depend on how read models are structured)
        return await self.event_processor.get_user_todos(user_id)
    
    async def search_todos(self, user_id: str, query: str) -> List[Dict[str, Any]]:
        """Search todos for a user"""
        # In a real implementation, this would query the read store
        # For this example, we'll return a placeholder
        return []


# Initialize services with Dapr integration
dapr_service = DaprService()
event_store_service = EventStoreService(dapr_service)
event_processor = TodoEventProcessor(dapr_service, event_store_service)
command_service = TodoCommandService(dapr_service, event_processor)
query_service = TodoQueryService(event_processor)