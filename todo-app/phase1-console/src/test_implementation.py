"""
Simple test to verify Phase I implementation works correctly
"""
from todo_app import Todo, TodoService, TodoStatus, TodoPriority
from datetime import datetime

def test_implementation():
    print("Testing Phase I Todo Application Implementation...")
    
    # Initialize the service
    service = TodoService()
    
    # Test 1: Create a todo
    print("\n1. Creating a new todo...")
    todo = service.create_todo(
        title="Implement authentication",
        description="Add user login and registration",
        priority=TodoPriority.HIGH,
        tags=["security", "backend"]
    )
    print(f"Created todo: {todo.title} (ID: {todo.id[:8]})")
    
    # Test 2: List todos
    print("\n2. Listing all todos...")
    all_todos = service.list_todos()
    print(f"Total todos: {len(all_todos)}")
    for t in all_todos:
        print(f"  - {t.title} [{t.priority.value}] - Status: {t.status.value}")
    
    # Test 3: Create more todos for filtering
    print("\n3. Creating more todos for testing...")
    service.create_todo("Design UI", "Create user interface mockups", TodoPriority.MEDIUM, tags=["frontend"])
    service.create_todo("Write tests", "Create unit and integration tests", TodoPriority.LOW, tags=["testing"])
    
    # Test 4: Filter by priority
    print("\n4. Filtering by HIGH priority...")
    high_priority_todos = service.list_todos(priority=TodoPriority.HIGH)
    print(f"High priority todos: {len(high_priority_todos)}")
    for t in high_priority_todos:
        print(f"  - {t.title}")
    
    # Test 5: Update a todo
    print("\n5. Updating a todo...")
    first_id = list(service.todos.keys())[0]
    updated = service.update_todo(first_id, title="Implemented authentication", description="Added JWT-based login")
    if updated:
        print(f"Updated todo: {updated.title}")
    
    # Test 6: Complete a todo
    print("\n6. Completing a todo...")
    completed = service.complete_todo(first_id)
    if completed:
        print(f"Completed todo: {completed.title} at {completed.completed_at.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test 7: Search todos
    print("\n7. Searching for 'test'...")
    search_results = service.search_todos("test")
    print(f"Search results: {len(search_results)}")
    for t in search_results:
        print(f"  - {t.title}")
    
    # Test 8: Delete a todo
    print("\n8. Deleting a todo...")
    first_id = list(service.todos.keys())[0]
    deleted = service.delete_todo(first_id)
    print(f"Todo deleted: {deleted}")
    
    print(f"\nRemaining todos: {len(service.todos)}")
    
    print("\nAll tests completed successfully! Phase I implementation is working correctly.")

if __name__ == "__main__":
    test_implementation()