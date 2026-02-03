"""
Storage module for the Todo Console Application.

This module implements the in-memory storage for tasks,
providing methods to add, retrieve, update, and delete tasks.
"""
from typing import Dict, List, Optional
from .models import Task


class InMemoryStorage:
    """
    Implements in-memory storage for tasks.
    
    This class manages a collection of Task objects in memory,
    providing CRUD operations and status updates.
    """
    
    def __init__(self):
        """Initialize the in-memory storage with an empty task dictionary."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the storage.
        
        Args:
            title (str): The title of the task
            description (str): The description of the task (optional)
            
        Returns:
            Task: The newly created task with assigned ID
        """
        if not title:
            raise ValueError("Task title cannot be empty")
        
        task = Task(id=self._next_id, title=title, description=description, completed=False)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks from storage.
        
        Returns:
            List[Task]: A list of all tasks in storage
        """
        return list(self._tasks.values())
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                    description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task.
        
        Args:
            task_id (int): The ID of the task to update
            title (Optional[str]): New title (if provided)
            description (Optional[str]): New description (if provided)
            
        Returns:
            Optional[Task]: The updated task if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            return None
        
        if title is not None:
            if not title:
                raise ValueError("Task title cannot be empty")
            task.title = title
        
        if description is not None:
            task.description = description
        
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def mark_task_status(self, task_id: int, completed: bool) -> Optional[Task]:
        """
        Mark a task as complete or incomplete.
        
        Args:
            task_id (int): The ID of the task to update
            completed (bool): The new completion status
            
        Returns:
            Optional[Task]: The updated task if found, None otherwise
        """
        task = self.get_task(task_id)
        if not task:
            return None
        
        task.completed = completed
        return task