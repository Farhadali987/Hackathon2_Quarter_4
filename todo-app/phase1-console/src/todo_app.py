"""
Todo Console Application - Phase I Implementation

This is a simple console-based todo application with in-memory storage.
It implements the core functionality specified in the project specifications.
"""

from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
import uuid
import json


class TodoStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"


class TodoPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Todo:
    def __init__(self, title: str, description: str = "", priority: TodoPriority = TodoPriority.MEDIUM, 
                 due_date: Optional[datetime] = None, tags: Optional[List[str]] = None):
        self.id = str(uuid.uuid4())
        self.title = title
        self.description = description
        self.status = TodoStatus.PENDING
        self.priority = priority
        self.due_date = due_date
        self.completed_at = None
        self.created_at = datetime.now()
        self.updated_at = self.created_at
        self.tags = tags or []
    
    def to_dict(self) -> dict:
        """Convert the Todo object to a dictionary for serialization."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status.value,
            'priority': self.priority.value,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'tags': self.tags
        }
    
    def update(self, title: Optional[str] = None, description: Optional[str] = None, 
               priority: Optional[TodoPriority] = None, due_date: Optional[datetime] = None,
               tags: Optional[List[str]] = None):
        """Update the todo with new values."""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if priority is not None:
            self.priority = priority
        if due_date is not None:
            self.due_date = due_date
        if tags is not None:
            self.tags = tags
        
        self.updated_at = datetime.now()


class TodoValidator:
    """Validates todo properties according to the specifications."""
    
    @staticmethod
    def validate_title(title: str) -> bool:
        """Validate that the title is between 1 and 255 characters."""
        return 1 <= len(title) <= 255
    
    @staticmethod
    def validate_description(description: str) -> bool:
        """Validate that the description is at most 1000 characters."""
        return len(description) <= 1000
    
    @staticmethod
    def validate_tags(tags: List[str]) -> bool:
        """Validate tags according to specifications."""
        if len(tags) > 10:
            return False
        
        for tag in tags:
            if len(tag) > 20:
                return False
        
        return True


class TodoService:
    """Core business logic for todo operations."""
    
    def __init__(self):
        self.todos: Dict[str, Todo] = {}
        self.validator = TodoValidator()
    
    def create_todo(self, title: str, description: str = "", priority: TodoPriority = TodoPriority.MEDIUM, 
                    due_date: Optional[datetime] = None, tags: Optional[List[str]] = None) -> Todo:
        """Create a new todo after validating the input."""
        # Validation
        if not self.validator.validate_title(title):
            raise ValueError("Title must be between 1 and 255 characters")
        
        if not self.validator.validate_description(description):
            raise ValueError("Description must be at most 1000 characters")
        
        if tags and not self.validator.validate_tags(tags):
            raise ValueError("Invalid tags: maximum 10 tags with max 20 characters each")
        
        todo = Todo(title, description, priority, due_date, tags or [])
        self.todos[todo.id] = todo
        return todo
    
    def get_todo(self, todo_id: str) -> Optional[Todo]:
        """Get a specific todo by ID."""
        return self.todos.get(todo_id)
    
    def list_todos(self, status: Optional[TodoStatus] = None, priority: Optional[TodoPriority] = None, 
                   search: Optional[str] = None) -> List[Todo]:
        """List todos with optional filters."""
        todos = list(self.todos.values())
        
        if status:
            todos = [todo for todo in todos if todo.status == status]
        
        if priority:
            todos = [todo for todo in todos if todo.priority == priority]
        
        if search:
            search_lower = search.lower()
            todos = [todo for todo in todos 
                    if search_lower in todo.title.lower() or search_lower in todo.description.lower()]
        
        return todos
    
    def update_todo(self, todo_id: str, title: Optional[str] = None, description: Optional[str] = None,
                    priority: Optional[TodoPriority] = None, due_date: Optional[datetime] = None,
                    tags: Optional[List[str]] = None) -> Optional[Todo]:
        """Update an existing todo."""
        todo = self.get_todo(todo_id)
        if not todo:
            return None
        
        # Validation
        if title and not self.validator.validate_title(title):
            raise ValueError("Title must be between 1 and 255 characters")
        
        if description and not self.validator.validate_description(description):
            raise ValueError("Description must be at most 1000 characters")
        
        if tags and not self.validator.validate_tags(tags):
            raise ValueError("Invalid tags: maximum 10 tags with max 20 characters each")
        
        todo.update(title, description, priority, due_date, tags)
        return todo
    
    def complete_todo(self, todo_id: str) -> Optional[Todo]:
        """Mark a todo as completed."""
        todo = self.get_todo(todo_id)
        if not todo:
            return None
        
        todo.status = TodoStatus.COMPLETED
        todo.completed_at = datetime.now()
        todo.updated_at = datetime.now()
        return todo
    
    def delete_todo(self, todo_id: str) -> bool:
        """Delete a todo by ID."""
        if todo_id in self.todos:
            del self.todos[todo_id]
            return True
        return False
    
    def search_todos(self, query: str) -> List[Todo]:
        """Search todos by keyword in title or description."""
        return self.list_todos(search=query)


class ConsoleUI:
    """Command-line interface for user interaction."""
    
    def __init__(self, todo_service: TodoService):
        self.todo_service = todo_service
        self.running = True
    
    def display_menu(self):
        """Display the main menu."""
        print("\n" + "="*50)
        print("TODO APPLICATION - MAIN MENU")
        print("="*50)
        print("1. List todos")
        print("2. Add todo")
        print("3. Update todo")
        print("4. Complete todo")
        print("5. Delete todo")
        print("6. Search todos")
        print("7. Exit")
        print("-"*50)
    
    def get_user_choice(self) -> str:
        """Get user's menu choice."""
        try:
            choice = input("Enter your choice (1-7): ").strip()
            return choice
        except KeyboardInterrupt:
            print("\nExiting...")
            return "7"
    
    def list_todos(self):
        """Display all todos with filtering options."""
        print("\nFilter options:")
        print("1. All todos")
        print("2. Pending only")
        print("3. In-progress only")
        print("4. Completed only")
        
        try:
            filter_choice = input("Choose filter (1-4): ").strip()
            
            status = None
            if filter_choice == "2":
                status = TodoStatus.PENDING
            elif filter_choice == "3":
                status = TodoStatus.IN_PROGRESS
            elif filter_choice == "4":
                status = TodoStatus.COMPLETED
            
            todos = self.todo_service.list_todos(status=status)
            
            if not todos:
                print("\nNo todos found.")
                return
            
            print(f"\nFound {len(todos)} todo(s):")
            print("-" * 80)
            for todo in todos:
                status_icon = "✓" if todo.status == TodoStatus.COMPLETED else "○"
                priority_char = {
                    TodoPriority.LOW: "L",
                    TodoPriority.MEDIUM: "M", 
                    TodoPriority.HIGH: "H",
                    TodoPriority.URGENT: "!"
                }[todo.priority]
                
                due_date_str = f" (Due: {todo.due_date.strftime('%Y-%m-%d')})" if todo.due_date else ""
                completed_str = f" (Completed: {todo.completed_at.strftime('%Y-%m-%d %H:%M')})" if todo.completed_at else ""
                
                print(f"{status_icon} [{priority_char}] {todo.id[:8]}: {todo.title}{due_date_str}{completed_str}")
                if todo.description:
                    print(f"      {todo.description}")
                if todo.tags:
                    print(f"      Tags: {', '.join(todo.tags)}")
                print()
        
        except Exception as e:
            print(f"Error listing todos: {e}")
    
    def add_todo(self):
        """Add a new todo."""
        try:
            title = input("Enter title: ").strip()
            if not title:
                print("Title cannot be empty.")
                return
            
            description = input("Enter description (optional): ").strip()
            
            print("Select priority:")
            print("1. Low")
            print("2. Medium")
            print("3. High")
            print("4. Urgent")
            priority_choice = input("Choose priority (1-4): ").strip()
            
            priority_map = {
                "1": TodoPriority.LOW,
                "2": TodoPriority.MEDIUM,
                "3": TodoPriority.HIGH,
                "4": TodoPriority.URGENT
            }
            priority = priority_map.get(priority_choice, TodoPriority.MEDIUM)
            
            due_date_input = input("Enter due date (YYYY-MM-DD, optional): ").strip()
            due_date = None
            if due_date_input:
                try:
                    due_date = datetime.strptime(due_date_input, "%Y-%m-%d")
                except ValueError:
                    print("Invalid date format. Using no due date.")
            
            tags_input = input("Enter tags (comma-separated, optional): ").strip()
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()] if tags_input else []
            
            todo = self.todo_service.create_todo(title, description, priority, due_date, tags)
            print(f"Todo '{todo.title}' added successfully with ID: {todo.id[:8]}")
        
        except ValueError as e:
            print(f"Validation error: {e}")
        except Exception as e:
            print(f"Error adding todo: {e}")
    
    def update_todo(self):
        """Update an existing todo."""
        try:
            todo_id = input("Enter todo ID to update: ").strip()
            
            todo = self.todo_service.get_todo(todo_id)
            if not todo:
                print(f"Todo with ID {todo_id} not found.")
                return
            
            print(f"Updating todo: {todo.title}")
            
            # Get new values (or keep existing ones)
            title = input(f"Enter new title (current: '{todo.title}'): ").strip()
            title = title if title else todo.title  # Keep current if empty
            
            description = input(f"Enter new description (current: '{todo.description}'): ").strip()
            description = description if description else todo.description  # Keep current if empty
            
            print("Select new priority (or press Enter to keep current):")
            print("1. Low")
            print("2. Medium")
            print("3. High")
            print("4. Urgent")
            priority_choice = input(f"Current: {todo.priority.value} - Choose priority (1-4, or Enter): ").strip()
            
            priority = todo.priority  # Default to current
            if priority_choice:
                priority_map = {
                    "1": TodoPriority.LOW,
                    "2": TodoPriority.MEDIUM,
                    "3": TodoPriority.HIGH,
                    "4": TodoPriority.URGENT
                }
                priority = priority_map.get(priority_choice, todo.priority)
            
            due_date_input = input(f"Enter new due date (YYYY-MM-DD, current: {todo.due_date.strftime('%Y-%m-%d') if todo.due_date else 'None'}): ").strip()
            due_date = todo.due_date  # Default to current
            if due_date_input:
                try:
                    due_date = datetime.strptime(due_date_input, "%Y-%m-%d")
                except ValueError:
                    print("Invalid date format. Keeping current due date.")
                    due_date = todo.due_date
            
            tags_input = input(f"Enter new tags (comma-separated, current: {', '.join(todo.tags) if todo.tags else 'None'}): ").strip()
            tags = todo.tags  # Default to current
            if tags_input:
                tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
            
            updated_todo = self.todo_service.update_todo(todo_id, title, description, priority, due_date, tags)
            if updated_todo:
                print(f"Todo updated successfully: {updated_todo.title}")
            else:
                print("Failed to update todo.")
        
        except ValueError as e:
            print(f"Validation error: {e}")
        except Exception as e:
            print(f"Error updating todo: {e}")
    
    def complete_todo(self):
        """Mark a todo as completed."""
        try:
            todo_id = input("Enter todo ID to complete: ").strip()
            
            todo = self.todo_service.get_todo(todo_id)
            if not todo:
                print(f"Todo with ID {todo_id} not found.")
                return
            
            if todo.status == TodoStatus.COMPLETED:
                print("Todo is already completed.")
                return
            
            completed_todo = self.todo_service.complete_todo(todo_id)
            if completed_todo:
                print(f"Todo marked as completed: {completed_todo.title}")
            else:
                print("Failed to complete todo.")
        
        except Exception as e:
            print(f"Error completing todo: {e}")
    
    def delete_todo(self):
        """Delete a todo."""
        try:
            todo_id = input("Enter todo ID to delete: ").strip()
            
            if self.todo_service.delete_todo(todo_id):
                print(f"Todo with ID {todo_id} deleted successfully.")
            else:
                print(f"Todo with ID {todo_id} not found.")
        
        except Exception as e:
            print(f"Error deleting todo: {e}")
    
    def search_todos(self):
        """Search todos by keyword."""
        try:
            query = input("Enter search query: ").strip()
            if not query:
                print("Search query cannot be empty.")
                return
            
            todos = self.todo_service.search_todos(query)
            
            if not todos:
                print("No matching todos found.")
                return
            
            print(f"Found {len(todos)} matching todo(s):")
            print("-" * 80)
            for todo in todos:
                status_icon = "✓" if todo.status == TodoStatus.COMPLETED else "○"
                priority_char = {
                    TodoPriority.LOW: "L",
                    TodoPriority.MEDIUM: "M", 
                    TodoPriority.HIGH: "H",
                    TodoPriority.URGENT: "!"
                }[todo.priority]
                
                due_date_str = f" (Due: {todo.due_date.strftime('%Y-%m-%d')})" if todo.due_date else ""
                completed_str = f" (Completed: {todo.completed_at.strftime('%Y-%m-%d %H:%M')})" if todo.completed_at else ""
                
                print(f"{status_icon} [{priority_char}] {todo.id[:8]}: {todo.title}{due_date_str}{completed_str}")
                if todo.description:
                    print(f"      {todo.description}")
                print()
        
        except Exception as e:
            print(f"Error searching todos: {e}")
    
    def run(self):
        """Run the console application."""
        print("Welcome to the Todo Console Application!")
        print("This is Phase I: In-Memory Python Console App")
        
        while self.running:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == "1":
                self.list_todos()
            elif choice == "2":
                self.add_todo()
            elif choice == "3":
                self.update_todo()
            elif choice == "4":
                self.complete_todo()
            elif choice == "5":
                self.delete_todo()
            elif choice == "6":
                self.search_todos()
            elif choice == "7":
                print("Thank you for using the Todo Application. Goodbye!")
                self.running = False
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")


# Main entry point
if __name__ == "__main__":
    # Initialize services
    todo_service = TodoService()
    
    # Pre-populate with some sample todos for demonstration
    todo_service.create_todo(
        title="Implement user authentication",
        description="Create login and registration functionality",
        priority=TodoPriority.HIGH,
        tags=["backend", "security"]
    )
    
    todo_service.create_todo(
        title="Design database schema",
        description="Create tables and relationships for the todo app",
        priority=TodoPriority.MEDIUM,
        tags=["database", "design"]
    )
    
    todo_service.create_todo(
        title="Write unit tests",
        description="Create test suites for all components",
        priority=TodoPriority.LOW,
        tags=["testing", "quality"]
    )
    
    # Start the console UI
    app = ConsoleUI(todo_service)
    app.run()