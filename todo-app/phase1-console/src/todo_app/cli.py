"""
CLI module for the Todo Console Application.

This module implements the command-line interface for interacting
with the todo application, handling user commands and displaying output.
"""
import argparse
from typing import List, Optional
from .models import Task
from .storage import InMemoryStorage


class CLI:
    """
    Command-line interface for the todo application.
    
    This class handles parsing and executing user commands for
    managing tasks in the application.
    """
    
    def __init__(self, storage: InMemoryStorage):
        """
        Initialize the CLI with a storage instance.
        
        Args:
            storage (InMemoryStorage): The storage instance to use
        """
        self.storage = storage
    
    def _format_tasks_table(self, tasks: List[Task]) -> str:
        """
        Format a list of tasks into a table string.
        
        Args:
            tasks (List[Task]): The list of tasks to format
            
        Returns:
            str: Formatted table string
        """
        if not tasks:
            return "No tasks found."
        
        # Calculate column widths
        id_width = max(2, len("ID"))
        title_width = max(5, len("Title"))
        desc_width = max(11, len("Description"))
        status_width = max(6, len("Status"))
        
        for task in tasks:
            id_width = max(id_width, len(str(task.id)))
            title_width = max(title_width, len(task.title))
            desc_width = max(desc_width, len(task.description))
            status_width = max(status_width, len("completed" if task.completed else "pending"))
        
        # Create header
        header = (
            f"{'ID':<{id_width}}  "
            f"{'Title':<{title_width}}  "
            f"{'Description':<{desc_width}}  "
            f"{'Status':<{status_width}}"
        )
        
        # Create separator
        separator = (
            f"{'-' * id_width}  "
            f"{'-' * title_width}  "
            f"{'-' * desc_width}  "
            f"{'-' * status_width}"
        )
        
        # Create rows
        rows = []
        for task in tasks:
            status = "completed" if task.completed else "pending"
            row = (
                f"{task.id:<{id_width}}  "
                f"{task.title:<{title_width}}  "
                f"{task.description:<{desc_width}}  "
                f"{status:<{status_width}}"
            )
            rows.append(row)
        
        return "\n".join([header, separator] + rows)
    
    def add_task(self, title: str, description: str = "") -> str:
        """
        Add a new task.
        
        Args:
            title (str): The title of the task
            description (str): The description of the task (optional)
            
        Returns:
            str: Success or error message
        """
        try:
            task = self.storage.add_task(title, description)
            return f"Task added successfully with ID: {task.id}"
        except ValueError as e:
            return f"Error: {str(e)}"
    
    def list_tasks(self) -> str:
        """
        List all tasks.
        
        Returns:
            str: Formatted table of tasks
        """
        tasks = self.storage.get_all_tasks()
        return self._format_tasks_table(tasks)
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                    description: Optional[str] = None) -> str:
        """
        Update a task.
        
        Args:
            task_id (int): The ID of the task to update
            title (Optional[str]): New title (if provided)
            description (Optional[str]): New description (if provided)
            
        Returns:
            str: Success or error message
        """
        try:
            task = self.storage.update_task(task_id, title, description)
            if task:
                return f"Task {task.id} updated successfully"
            else:
                return f"Error: Task with ID {task_id} does not exist"
        except ValueError as e:
            return f"Error: {str(e)}"
    
    def delete_task(self, task_id: int) -> str:
        """
        Delete a task.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            str: Success or error message
        """
        success = self.storage.delete_task(task_id)
        if success:
            return f"Task {task_id} deleted successfully"
        else:
            return f"Error: Task with ID {task_id} does not exist"
    
    def mark_task(self, task_id: int, status: str) -> str:
        """
        Mark a task as complete or incomplete.
        
        Args:
            task_id (int): The ID of the task to update
            status (str): The desired status ('completed' or 'incomplete')
            
        Returns:
            str: Success or error message
        """
        if status.lower() not in ['completed', 'incomplete']:
            return "Error: Status must be 'completed' or 'incomplete'"
        
        completed = (status.lower() == 'completed')
        task = self.storage.mark_task_status(task_id, completed)
        
        if task:
            return f"Task {task.id} marked as {status.lower()}"
        else:
            return f"Error: Task with ID {task_id} does not exist"
    
    def handle_command(self, args: argparse.Namespace) -> str:
        """
        Handle a parsed command.
        
        Args:
            args (argparse.Namespace): Parsed command arguments
            
        Returns:
            str: Command result or error message
        """
        if args.command == 'add':
            return self.add_task(args.title, getattr(args, 'description', ''))
        elif args.command == 'list':
            return self.list_tasks()
        elif args.command == 'update':
            title = getattr(args, 'title', None)
            description = getattr(args, 'description', None)
            return self.update_task(args.task_id, title, description)
        elif args.command == 'delete':
            return self.delete_task(args.task_id)
        elif args.command == 'mark':
            return self.mark_task(args.task_id, args.status)
        else:
            return "Unknown command"