"""
Unit tests for the CLI module of the Todo Console Application.

This module tests the CLI class and its methods.
"""
import pytest
from unittest.mock import Mock
from src.todo_app.models import Task
from src.todo_app.cli import CLI
from src.todo_app.storage import InMemoryStorage


class TestCLI:
    """Test cases for the CLI class."""

    def setup_method(self):
        """Set up a CLI instance with a mock storage for each test."""
        self.storage = InMemoryStorage()
        self.cli = CLI(self.storage)

    def test_format_tasks_table_empty(self):
        """Test formatting an empty list of tasks."""
        result = self.cli._format_tasks_table([])
        
        assert result == "No tasks found."

    def test_format_tasks_table_single_task(self):
        """Test formatting a single task."""
        task = Task(id=1, title="Test Task", description="Test Description", completed=False)
        result = self.cli._format_tasks_table([task])
        
        assert "ID" in result
        assert "Title" in result
        assert "Description" in result
        assert "Status" in result
        assert "1" in result
        assert "Test Task" in result
        assert "Test Description" in result
        assert "pending" in result

    def test_format_tasks_table_multiple_tasks(self):
        """Test formatting multiple tasks."""
        task1 = Task(id=1, title="Task 1", description="Desc 1", completed=False)
        task2 = Task(id=2, title="Task 2", description="Desc 2", completed=True)
        result = self.cli._format_tasks_table([task1, task2])
        
        assert "ID" in result
        assert "Title" in result
        assert "Description" in result
        assert "Status" in result
        assert "1" in result
        assert "2" in result
        assert "Task 1" in result
        assert "Task 2" in result
        assert "Desc 1" in result
        assert "Desc 2" in result
        assert "pending" in result
        assert "completed" in result

    def test_add_task_success(self):
        """Test adding a task successfully."""
        result = self.cli.add_task("New Task", "New Description")
        
        assert "Task added successfully" in result
        assert "ID:" in result
        tasks = self.storage.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "New Task"
        assert tasks[0].description == "New Description"

    def test_add_task_empty_title_error(self):
        """Test adding a task with empty title returns error message."""
        result = self.cli.add_task("", "Description")
        
        assert "Error:" in result
        assert "Task title cannot be empty" in result

    def test_list_tasks_empty(self):
        """Test listing tasks when storage is empty."""
        result = self.cli.list_tasks()
        
        assert result == "No tasks found."

    def test_list_tasks_with_data(self):
        """Test listing tasks when storage has data."""
        self.storage.add_task("Task 1", "Description 1")
        self.storage.add_task("Task 2", "Description 2")
        
        result = self.cli.list_tasks()
        
        assert "Task 1" in result
        assert "Task 2" in result
        assert "Description 1" in result
        assert "Description 2" in result

    def test_update_task_success(self):
        """Test updating a task successfully."""
        task = self.storage.add_task("Old Title", "Old Description")
        
        result = self.cli.update_task(task.id, "New Title", "New Description")
        
        assert f"Task {task.id} updated successfully" in result
        updated_task = self.storage.get_task(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_partial(self):
        """Test partially updating a task."""
        task = self.storage.add_task("Old Title", "Old Description")
        
        result = self.cli.update_task(task.id, title="New Title")
        
        assert f"Task {task.id} updated successfully" in result
        updated_task = self.storage.get_task(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Old Description"  # Should remain unchanged

    def test_update_task_not_found(self):
        """Test updating a non-existing task."""
        result = self.cli.update_task(999, "New Title", "New Description")
        
        assert "Error: Task with ID 999 does not exist" in result

    def test_update_task_empty_title_error(self):
        """Test updating a task with empty title returns error message."""
        task = self.storage.add_task("Old Title", "Old Description")
        
        result = self.cli.update_task(task.id, "")
        
        assert "Error:" in result
        assert "Task title cannot be empty" in result

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        task = self.storage.add_task("Task to Delete", "Description")
        
        result = self.cli.delete_task(task.id)
        
        assert f"Task {task.id} deleted successfully" in result
        assert self.storage.get_task(task.id) is None

    def test_delete_task_not_found(self):
        """Test deleting a non-existing task."""
        result = self.cli.delete_task(999)
        
        assert "Error: Task with ID 999 does not exist" in result

    def test_mark_task_complete_success(self):
        """Test marking a task as complete."""
        task = self.storage.add_task("Test Task", "Description")
        assert task.completed is False  # Initially not completed
        
        result = self.cli.mark_task(task.id, "completed")
        
        assert f"Task {task.id} marked as completed" in result
        updated_task = self.storage.get_task(task.id)
        assert updated_task.completed is True

    def test_mark_task_incomplete_success(self):
        """Test marking a task as incomplete."""
        task = self.storage.add_task("Test Task", "Description")
        # Manually set to completed
        task.completed = True
        assert task.completed is True
        
        result = self.cli.mark_task(task.id, "incomplete")
        
        assert f"Task {task.id} marked as incomplete" in result
        updated_task = self.storage.get_task(task.id)
        assert updated_task.completed is False

    def test_mark_task_invalid_status(self):
        """Test marking a task with invalid status."""
        task = self.storage.add_task("Test Task", "Description")
        
        result = self.cli.mark_task(task.id, "invalid_status")
        
        assert "Error: Status must be 'completed' or 'incomplete'" in result

    def test_mark_task_not_found(self):
        """Test marking status of a non-existing task."""
        result = self.cli.mark_task(999, "completed")
        
        assert "Error: Task with ID 999 does not exist" in result