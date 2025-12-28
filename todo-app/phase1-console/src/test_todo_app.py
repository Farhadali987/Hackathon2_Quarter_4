"""
Unit tests for the Todo Console Application - Phase I
Testing core functionality according to specifications
"""
import pytest
from datetime import datetime
from todo_app import Todo, TodoService, TodoStatus, TodoPriority


class TestTodo:
    """Test the Todo class functionality."""
    
    def test_create_todo(self):
        """Test creating a basic todo."""
        todo = Todo("Test title", "Test description")
        
        assert todo.title == "Test title"
        assert todo.description == "Test description"
        assert todo.status == TodoStatus.PENDING
        assert todo.priority == TodoPriority.MEDIUM
        assert todo.id is not None
        assert len(todo.id) > 0
        assert todo.created_at is not None
        assert todo.updated_at == todo.created_at
        assert todo.completed_at is None
        assert todo.tags == []
    
    def test_create_todo_with_all_params(self):
        """Test creating a todo with all parameters."""
        due_date = datetime(2023, 12, 31)
        todo = Todo(
            title="Test title",
            description="Test description",
            priority=TodoPriority.HIGH,
            due_date=due_date,
            tags=["work", "important"]
        )
        
        assert todo.title == "Test title"
        assert todo.description == "Test description"
        assert todo.priority == TodoPriority.HIGH
        assert todo.due_date == due_date
        assert "work" in todo.tags
        assert "important" in todo.tags
    
    def test_update_todo(self):
        """Test updating a todo."""
        todo = Todo("Original title")
        
        original_updated_at = todo.updated_at
        todo.update(title="Updated title", description="Updated description")
        
        assert todo.title == "Updated title"
        assert todo.description == "Updated description"
        assert todo.updated_at > original_updated_at  # Ensure updated_at is changed
    
    def test_todo_to_dict(self):
        """Test converting todo to dictionary."""
        todo = Todo("Test title", "Test description")
        todo_dict = todo.to_dict()
        
        assert "id" in todo_dict
        assert todo_dict["title"] == "Test title"
        assert todo_dict["description"] == "Test description"
        assert todo_dict["status"] == "pending"
        assert todo_dict["priority"] == "medium"
        assert "created_at" in todo_dict
        assert "updated_at" in todo_dict


class TestTodoService:
    """Test the TodoService functionality."""
    
    def setup_method(self):
        """Setup a fresh service for each test."""
        self.service = TodoService()
    
    def test_create_todo(self):
        """Test creating a todo through the service."""
        todo = self.service.create_todo("Test title")
        
        assert todo.title == "Test title"
        assert len(self.service.todos) == 1
        assert todo.id in self.service.todos
    
    def test_create_todo_validation(self):
        """Test validation in todo creation."""
        # Test title validation
        with pytest.raises(ValueError):
            self.service.create_todo("")  # Empty title
        
        with pytest.raises(ValueError):
            self.service.create_todo("a" * 256)  # Title too long
        
        # Test description validation
        with pytest.raises(ValueError):
            self.service.create_todo("Valid title", "a" * 1001)  # Description too long
    
    def test_get_todo(self):
        """Test getting a specific todo."""
        created_todo = self.service.create_todo("Test title")
        retrieved_todo = self.service.get_todo(created_todo.id)
        
        assert retrieved_todo is not None
        assert retrieved_todo.id == created_todo.id
        assert retrieved_todo.title == "Test title"
    
    def test_get_todo_not_found(self):
        """Test getting a non-existent todo."""
        todo = self.service.get_todo("non-existent-id")
        assert todo is None
    
    def test_list_todos(self):
        """Test listing todos."""
        self.service.create_todo("Todo 1")
        self.service.create_todo("Todo 2", priority=TodoPriority.HIGH)
        
        all_todos = self.service.list_todos()
        assert len(all_todos) == 2
        
        high_priority_todos = self.service.list_todos(priority=TodoPriority.HIGH)
        assert len(high_priority_todos) == 1
        assert high_priority_todos[0].priority == TodoPriority.HIGH
    
    def test_update_todo(self):
        """Test updating a todo."""
        original_todo = self.service.create_todo("Original title")
        original_id = original_todo.id
        
        updated_todo = self.service.update_todo(original_id, title="Updated title")
        
        assert updated_todo is not None
        assert updated_todo.title == "Updated title"
        assert self.service.todos[original_id].title == "Updated title"
    
    def test_update_todo_not_found(self):
        """Test updating a non-existent todo."""
        result = self.service.update_todo("non-existent-id", title="Updated title")
        assert result is None
    
    def test_complete_todo(self):
        """Test completing a todo."""
        todo = self.service.create_todo("Test title")
        assert todo.status == TodoStatus.PENDING
        
        completed_todo = self.service.complete_todo(todo.id)
        assert completed_todo is not None
        assert completed_todo.status == TodoStatus.COMPLETED
        assert completed_todo.completed_at is not None
    
    def test_complete_todo_not_found(self):
        """Test completing a non-existent todo."""
        result = self.service.complete_todo("non-existent-id")
        assert result is None
    
    def test_delete_todo(self):
        """Test deleting a todo."""
        todo = self.service.create_todo("Test title")
        assert len(self.service.todos) == 1
        
        result = self.service.delete_todo(todo.id)
        assert result is True
        assert len(self.service.todos) == 0
    
    def test_delete_todo_not_found(self):
        """Test deleting a non-existent todo."""
        result = self.service.delete_todo("non-existent-id")
        assert result is False
    
    def test_search_todos(self):
        """Test searching todos."""
        self.service.create_todo("Implement login", "Create user authentication")
        self.service.create_todo("Design UI", "Create user interface")
        
        results = self.service.search_todos("login")
        assert len(results) == 1
        assert results[0].title == "Implement login"
        
        results = self.service.search_todos("user")
        assert len(results) == 2  # Both contain "user" in title or description


class TestTodoValidator:
    """Test the TodoValidator functionality."""
    
    def test_validate_title(self):
        """Test title validation."""
        validator = TodoValidator()
        
        # Valid titles
        assert validator.validate_title("a") is True
        assert validator.validate_title("a" * 255) is True
        
        # Invalid titles
        assert validator.validate_title("") is False
        assert validator.validate_title("a" * 256) is False
    
    def test_validate_description(self):
        """Test description validation."""
        validator = TodoValidator()
        
        # Valid descriptions
        assert validator.validate_description("a") is True
        assert validator.validate_description("a" * 1000) is True
        
        # Invalid descriptions
        assert validator.validate_description("a" * 1001) is False
    
    def test_validate_tags(self):
        """Test tags validation."""
        validator = TodoValidator()
        
        # Valid tag sets
        assert validator.validate_tags(["tag1", "tag2"]) is True
        assert validator.validate_tags(["t"] * 10) is True  # Exactly 10 tags
        assert validator.validate_tags(["a" * 20]) is True  # Exactly 20 chars
        
        # Invalid tag sets
        assert validator.validate_tags(["a"] * 11) is False  # Too many tags
        assert validator.validate_tags(["a" * 21]) is False  # Tag too long


if __name__ == "__main__":
    pytest.main()