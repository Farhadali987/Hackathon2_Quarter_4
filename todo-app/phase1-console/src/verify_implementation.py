"""
Test script to verify the Phase I Todo App implementation.
"""
from src.todo_app.models import Task
from src.todo_app.storage import InMemoryStorage
from src.todo_app.cli import CLI


def test_implementation():
    print("Testing Phase I Todo Application Implementation...")
    
    # Initialize storage and CLI
    storage = InMemoryStorage()
    cli = CLI(storage)
    
    # Test 1: Add a task
    print("\n1. Testing add_task command...")
    result = cli.add_task("Buy groceries", "Milk, eggs, bread")
    print(f"Result: {result}")
    assert "Task added successfully" in result
    
    # Test 2: List tasks
    print("\n2. Testing list_tasks command...")
    result = cli.list_tasks()
    print(f"Result:\n{result}")
    assert "Buy groceries" in result
    
    # Test 3: Add another task
    print("\n3. Adding another task...")
    result = cli.add_task("Finish report", "Complete the quarterly report")
    print(f"Result: {result}")
    
    # Test 4: List all tasks
    print("\n4. Listing all tasks...")
    result = cli.list_tasks()
    print(f"Result:\n{result}")
    assert "Buy groceries" in result
    assert "Finish report" in result
    
    # Test 5: Update a task
    print("\n5. Testing update_task command...")
    result = cli.update_task(1, "Buy groceries and cook dinner", "Milk, eggs, bread, chicken")
    print(f"Result: {result}")
    assert "updated successfully" in result
    
    # Verify the update
    result = cli.list_tasks()
    print(f"Updated tasks:\n{result}")
    assert "Buy groceries and cook dinner" in result
    
    # Test 6: Mark a task as completed
    print("\n6. Testing mark_task command...")
    result = cli.mark_task(1, "completed")
    print(f"Result: {result}")
    assert "marked as completed" in result
    
    # Verify the status change
    result = cli.list_tasks()
    print(f"Tasks after marking as completed:\n{result}")
    assert "completed" in result
    
    # Test 7: Mark a task as incomplete
    print("\n7. Testing mark_task command (incomplete)...")
    result = cli.mark_task(1, "incomplete")
    print(f"Result: {result}")
    assert "marked as incomplete" in result
    
    # Verify the status change
    result = cli.list_tasks()
    print(f"Tasks after marking as incomplete:\n{result}")
    assert "pending" in result
    
    # Test 8: Delete a task
    print("\n8. Testing delete_task command...")
    result = cli.delete_task(2)
    print(f"Result: {result}")
    assert "deleted successfully" in result
    
    # Verify the deletion
    result = cli.list_tasks()
    print(f"Tasks after deletion:\n{result}")
    assert "Finish report" not in result
    assert "Buy groceries and cook dinner" in result
    
    # Test 9: Error handling - invalid task ID
    print("\n9. Testing error handling for invalid task ID...")
    result = cli.update_task(999, "Non-existent task")
    print(f"Result: {result}")
    assert "does not exist" in result
    
    result = cli.delete_task(999)
    print(f"Result: {result}")
    assert "does not exist" in result
    
    result = cli.mark_task(999, "completed")
    print(f"Result: {result}")
    assert "does not exist" in result
    
    # Test 10: Error handling - empty title
    print("\n10. Testing error handling for empty title...")
    result = cli.add_task("", "This should fail")
    print(f"Result: {result}")
    assert "Error:" in result
    
    print("\nAll tests completed successfully! Phase I implementation is working correctly.")


if __name__ == "__main__":
    test_implementation()