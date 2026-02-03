"""
Unit tests for the storage module of the Todo Console Application.

This module tests the InMemoryStorage class and its methods.
"""
import pytest
from src.todo_app.models import Task
from src.todo_app.storage import InMemoryStorage


class TestInMemoryStorage:
    """Test cases for the InMemoryStorage class."""

    def setup_method(self):
        """Set up a fresh storage instance for each test."""
        self.storage = InMemoryStorage()

    def test_add_task_success(self):
        """Test adding a task successfully."""
        task = self.storage.add_task("Test Task", "Test Description")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
        assert len(self.storage._tasks) == 1

    def test_add_task_empty_title_error(self):
        """Test that adding a task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            self.storage.add_task("", "Test Description")

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when storage is empty."""
        tasks = self.storage.get_all_tasks()
        
        assert tasks == []

    def test_get_all_tasks_with_data(self):
        """Test getting all tasks when storage has data."""
        task1 = self.storage.add_task("Task 1", "Description 1")
        task2 = self.storage.add_task("Task 2", "Description 2")
        
        tasks = self.storage.get_all_tasks()
        
        assert len(tasks) == 2
        assert task1 in tasks
        assert task2 in tasks

    def test_get_task_found(self):
        """Test getting an existing task."""
        added_task = self.storage.add_task("Test Task", "Test Description")
        
        retrieved_task = self.storage.get_task(added_task.id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title
        assert retrieved_task.description == added_task.description

    def test_get_task_not_found(self):
        """Test getting a non-existing task."""
        retrieved_task = self.storage.get_task(999)
        
        assert retrieved_task is None

    def test_update_task_success(self):
        """Test updating an existing task."""
        task = self.storage.add_task("Original Title", "Original Description")
        
        updated_task = self.storage.update_task(task.id, "New Title", "New Description")
        
        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_partial(self):
        """Test updating only title or description of a task."""
        task = self.storage.add_task("Original Title", "Original Description")
        
        # Update only the title
        updated_task = self.storage.update_task(task.id, title="New Title")
        
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged

    def test_update_task_empty_title_error(self):
        """Test that updating a task with empty title raises ValueError."""
        task = self.storage.add_task("Original Title", "Original Description")
        
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            self.storage.update_task(task.id, title="")

    def test_update_task_not_found(self):
        """Test updating a non-existing task."""
        result = self.storage.update_task(999, "New Title", "New Description")
        
        assert result is None

    def test_delete_task_success(self):
        """Test deleting an existing task."""
        task = self.storage.add_task("Test Task", "Test Description")
        
        result = self.storage.delete_task(task.id)
        
        assert result is True
        assert self.storage.get_task(task.id) is None
        assert len(self.storage._tasks) == 0

    def test_delete_task_not_found(self):
        """Test deleting a non-existing task."""
        result = self.storage.delete_task(999)
        
        assert result is False

    def test_mark_task_status_complete(self):
        """Test marking a task as complete."""
        task = self.storage.add_task("Test Task", "Test Description")
        assert task.completed is False  # Initially not completed
        
        marked_task = self.storage.mark_task_status(task.id, True)
        
        assert marked_task is not None
        assert marked_task.completed is True

    def test_mark_task_status_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.storage.add_task("Test Task", "Test Description")
        # Manually set to completed
        task.completed = True
        assert task.completed is True
        
        marked_task = self.storage.mark_task_status(task.id, False)
        
        assert marked_task is not None
        assert marked_task.completed is False

    def test_mark_task_status_not_found(self):
        """Test marking status of a non-existing task."""
        result = self.storage.mark_task_status(999, True)
        
        assert result is None

    def test_task_id_increment(self):
        """Test that task IDs are incremented properly."""
        task1 = self.storage.add_task("Task 1", "Description 1")
        task2 = self.storage.add_task("Task 2", "Description 2")
        task3 = self.storage.add_task("Task 3", "Description 3")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3