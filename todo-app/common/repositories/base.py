"""Base repository pattern interface for data access."""

from abc import ABC, abstractmethod
from typing import Generic, List, Optional, TypeVar, Union

from todo_app.common.models.task import Task
from todo_app.common.models.user import User


T = TypeVar('T')


class BaseRepository(ABC, Generic[T]):
    """Abstract base class defining the repository pattern interface."""
    
    @abstractmethod
    async def create(self, item: T) -> T:
        """Create a new item in the repository."""
        pass
    
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[T]:
        """Retrieve an item by its ID."""
        pass
    
    @abstractmethod
    async def get_all(self) -> List[T]:
        """Retrieve all items from the repository."""
        pass
    
    @abstractmethod
    async def update(self, id: int, item: T) -> Optional[T]:
        """Update an existing item in the repository."""
        pass
    
    @abstractmethod
    async def delete(self, id: int) -> bool:
        """Delete an item from the repository by ID."""
        pass
    
    @abstractmethod
    async def exists(self, id: int) -> bool:
        """Check if an item exists in the repository by ID."""
        pass


class TaskRepository(BaseRepository[Task]):
    """Abstract interface for task data access operations."""
    
    @abstractmethod
    async def get_by_user_id(self, user_id: int) -> List[Task]:
        """Retrieve all tasks for a specific user."""
        pass
    
    @abstractmethod
    async def get_completed_tasks(self) -> List[Task]:
        """Retrieve all completed tasks."""
        pass
    
    @abstractmethod
    async def get_pending_tasks(self) -> List[Task]:
        """Retrieve all pending tasks."""
        pass
    
    @abstractmethod
    async def mark_complete(self, task_id: int) -> Optional[Task]:
        """Mark a task as complete."""
        pass
    
    @abstractmethod
    async def mark_incomplete(self, task_id: int) -> Optional[Task]:
        """Mark a task as incomplete."""
        pass


class UserRepository(BaseRepository[User]):
    """Abstract interface for user data access operations."""
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        """Retrieve a user by their email address."""
        pass
    
    @abstractmethod
    async def get_by_username(self, username: str) -> Optional[User]:
        """Retrieve a user by their username."""
        pass
    
    @abstractmethod
    async def activate_user(self, user_id: int) -> Optional[User]:
        """Activate a user account."""
        pass
    
    @abstractmethod
    async def deactivate_user(self, user_id: int) -> Optional[User]:
        """Deactivate a user account."""
        pass