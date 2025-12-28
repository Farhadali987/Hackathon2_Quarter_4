"""
Dapr integration service for the Todo Application Phase V
Handles event publishing, state management, and service invocation
"""

import asyncio
import json
from typing import Dict, Any, List, Optional
from datetime import datetime
import uuid
import httpx
from .events import Event, TodoEvent, EventType

# Dapr specific constants
DAPR_HTTP_ENDPOINT = "http://localhost:3500"
DAPR_STATE_STORE = "todo-statestore"
DAPR_PUBSUB_NAME = "todo-pubsub"


class DaprService:
    """Service for interacting with Dapr runtime"""
    
    def __init__(self, dapr_http_endpoint: str = DAPR_HTTP_ENDPOINT):
        self.dapr_http_endpoint = dapr_http_endpoint
        self.http_client = httpx.AsyncClient(timeout=httpx.Timeout(30.0))
    
    async def publish_event(self, event: Event, topic: str = "todo-events") -> bool:
        """Publish an event to a Kafka topic via Dapr pub/sub"""
        try:
            # Prepare the event data according to CloudEvents specification
            event_data = {
                "id": event.id,
                "source": event.source,
                "type": event.type,
                "data": event.data,
                "datacontenttype": event.datacontenttype,
                "time": event.time.isoformat()
            }
            
            # Publish to Dapr pub/sub component
            url = f"{self.dapr_http_endpoint}/v1.0/publish/{DAPR_PUBSUB_NAME}/{topic}"
            
            response = await self.http_client.post(
                url,
                json=event_data,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                return True
            else:
                print(f"Failed to publish event: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"Error publishing event: {e}")
            return False
    
    async def save_state(self, key: str, value: Any) -> bool:
        """Save state to Dapr state store"""
        try:
            url = f"{self.dapr_http_endpoint}/v1.0/state/{DAPR_STATE_STORE}"
            
            state_item = {
                "key": key,
                "value": value
            }
            
            response = await self.http_client.post(
                url,
                json=[state_item],  # Dapr expects an array of state items
                headers={"Content-Type": "application/json"}
            )
            
            return response.status_code == 200
        except Exception as e:
            print(f"Error saving state: {e}")
            return False
    
    async def get_state(self, key: str) -> Optional[Any]:
        """Get state from Dapr state store"""
        try:
            url = f"{self.dapr_http_endpoint}/v1.0/state/{DAPR_STATE_STORE}/{key}"
            
            response = await self.http_client.get(url)
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                return None
            else:
                print(f"Failed to get state: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"Error getting state: {e}")
            return None
    
    async def delete_state(self, key: str) -> bool:
        """Delete state from Dapr state store"""
        try:
            url = f"{self.dapr_http_endpoint}/v1.0/state/{DAPR_STATE_STORE}/{key}"
            
            response = await self.http_client.delete(url)
            
            return response.status_code == 200
        except Exception as e:
            print(f"Error deleting state: {e}")
            return False
    
    async def invoke_service(self, app_id: str, method: str, data: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """Invoke another service via Dapr service invocation"""
        try:
            url = f"{self.dapr_http_endpoint}/v1.0/invoke/{app_id}/method/{method}"
            
            response = await self.http_client.post(
                url,
                json=data or {},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Failed to invoke service: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"Error invoking service: {e}")
            return None
    
    async def get_secret(self, store_name: str, key: str) -> Optional[str]:
        """Get secret from Dapr secret store"""
        try:
            url = f"{self.dapr_http_endpoint}/v1.0/secrets/{store_name}/{key}"
            
            response = await self.http_client.get(url)
            
            if response.status_code == 200:
                secrets = response.json()
                return secrets.get(key)
            else:
                print(f"Failed to get secret: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"Error getting secret: {e}")
            return None


class EventStoreService:
    """Service for managing event sourcing"""
    
    def __init__(self, dapr_service: DaprService):
        self.dapr_service = dapr_service
    
    async def save_event(self, event: TodoEvent) -> bool:
        """Save an event to the event store"""
        # In a real implementation, we would store events in a more persistent way
        # For this example, we'll use the Dapr state store to simulate an event store
        event_key = f"event_{event.id}"
        return await self.dapr_service.save_state(event_key, event.dict())
    
    async def get_events_for_aggregate(self, aggregate_id: str) -> List[TodoEvent]:
        """Get all events for a specific aggregate (todo)"""
        # This is a simplified implementation
        # In a real system, you would query the actual event store
        # For this example, we'll return a placeholder
        
        # In a real implementation, this would query Kafka or a dedicated event store
        # and reconstruct the event stream for the aggregate
        return []
    
    async def get_event_stream(self, aggregate_type: str, aggregate_id: str) -> List[Event]:
        """Get the complete event stream for an aggregate"""
        # Placeholder implementation
        # In a real system, this would stream events from Kafka
        return []


class TodoEventProcessor:
    """Processor for todo events, implementing CQRS pattern"""
    
    def __init__(self, dapr_service: DaprService, event_store_service: EventStoreService):
        self.dapr_service = dapr_service
        self.event_store_service = event_store_service
    
    async def process_event(self, event: TodoEvent) -> bool:
        """Process a todo event and update read models"""
        try:
            # Save the event to the event store
            event_saved = await self.event_store_service.save_event(event)
            if not event_saved:
                return False
            
            # Update the appropriate read model based on event type
            if event.type == EventType.TODO_CREATED:
                return await self._handle_todo_created(event)
            elif event.type == EventType.TODO_UPDATED:
                return await self._handle_todo_updated(event)
            elif event.type == EventType.TODO_COMPLETED:
                return await self._handle_todo_completed(event)
            elif event.type == EventType.TODO_DELETED:
                return await self._handle_todo_deleted(event)
            else:
                # For other event types, just store the event
                return True
                
        except Exception as e:
            print(f"Error processing event: {e}")
            return False
    
    async def _handle_todo_created(self, event: TodoEvent) -> bool:
        """Handle todo created event"""
        # Update read model for the new todo
        todo_key = f"todo_{event.todo_id}"
        return await self.dapr_service.save_state(todo_key, event.data)
    
    async def _handle_todo_updated(self, event: TodoEvent) -> bool:
        """Handle todo updated event"""
        # Update read model with the changes
        todo_key = f"todo_{event.todo_id}"
        
        # Get current todo state
        current_todo = await self.dapr_service.get_state(todo_key)
        
        if current_todo:
            # Apply changes from the event
            updated_todo = current_todo.copy()
            updated_todo.update(event.data)
            updated_todo['updated_at'] = datetime.now().isoformat()
            
            # Save updated todo
            return await self.dapr_service.save_state(todo_key, updated_todo)
        else:
            # If todo doesn't exist, create it
            event_data = event.data.copy()
            event_data['updated_at'] = datetime.now().isoformat()
            return await self.dapr_service.save_state(todo_key, event_data)
    
    async def _handle_todo_completed(self, event: TodoEvent) -> bool:
        """Handle todo completed event"""
        # Update the todo's status to completed
        todo_key = f"todo_{event.todo_id}"
        
        # Get current todo state
        current_todo = await self.dapr_service.get_state(todo_key)
        
        if current_todo:
            # Update status to completed
            current_todo['status'] = 'completed'
            current_todo['completed_at'] = datetime.now().isoformat()
            current_todo['updated_at'] = datetime.now().isoformat()
            
            # Save updated todo
            return await self.dapr_service.save_state(todo_key, current_todo)
        
        return False
    
    async def _handle_todo_deleted(self, event: TodoEvent) -> bool:
        """Handle todo deleted event"""
        # Remove the todo from the read model
        todo_key = f"todo_{event.todo_id}"
        return await self.dapr_service.delete_state(todo_key)
    
    async def get_todo(self, todo_id: str) -> Optional[Dict[str, Any]]:
        """Get todo from read model"""
        todo_key = f"todo_{todo_id}"
        return await self.dapr_service.get_state(todo_key)
    
    async def get_user_todos(self, user_id: str) -> List[Dict[str, Any]]:
        """Get all todos for a user from read model"""
        # In a real implementation, this would query the read store
        # For this example, we'll return a placeholder
        # The actual implementation would depend on how you index your read models
        return []