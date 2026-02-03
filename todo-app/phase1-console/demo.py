#!/usr/bin/env python3
"""
Demo script for the Todo Console Application.

This script demonstrates all the functionality of the console application
by executing a series of operations in sequence.
"""

import subprocess
import sys
import time


def run_command(cmd):
    """Run a command and print the output."""
    print(f"$ {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    print("-" * 50)
    return result


def main():
    """Run the demo sequence."""
    print("Evolution of Todo - Phase I Demo")
    print("=" * 50)
    
    # Show help
    print("\n1. Showing help information:")
    run_command([sys.executable, "-m", "src.todo_app.main", "--help"])
    time.sleep(1)
    
    # Add some tasks
    print("\n2. Adding tasks:")
    run_command([sys.executable, "-m", "src.todo_app.main", "add", "Buy groceries", "Milk, bread, eggs"])
    time.sleep(1)
    
    run_command([sys.executable, "-m", "src.todo_app.main", "add", "Complete project", "Finish the todo app implementation"])
    time.sleep(1)
    
    run_command([sys.executable, "-m", "src.todo_app.main", "add", "Call dentist", "Schedule annual checkup"])
    time.sleep(1)
    
    # List all tasks
    print("\n3. Listing all tasks:")
    run_command([sys.executable, "-m", "src.todo_app.main", "list"])
    time.sleep(1)
    
    # Update a task
    print("\n4. Updating a task:")
    run_command([sys.executable, "-m", "src.todo_app.main", "update", "2", "Complete Phase I", "Finish the console app implementation"])
    time.sleep(1)
    
    # List tasks again to see the update
    print("\n5. Listing tasks after update:")
    run_command([sys.executable, "-m", "src.todo_app.main", "list"])
    time.sleep(1)
    
    # Mark a task as complete
    print("\n6. Marking a task as complete:")
    run_command([sys.executable, "-m", "src.todo_app.main", "mark", "1", "completed"])
    time.sleep(1)
    
    # List tasks again to see the status change
    print("\n7. Listing tasks after marking one as complete:")
    run_command([sys.executable, "-m", "src.todo_app.main", "list"])
    time.sleep(1)
    
    # Mark another task as incomplete
    print("\n8. Marking a task as incomplete:")
    run_command([sys.executable, "-m", "src.todo_app.main", "mark", "3", "incomplete"])
    time.sleep(1)
    
    # List tasks again
    print("\n9. Listing tasks after marking one as incomplete:")
    run_command([sys.executable, "-m", "src.todo_app.main", "list"])
    time.sleep(1)
    
    # Delete a task
    print("\n10. Deleting a task:")
    run_command([sys.executable, "-m", "src.todo_app.main", "delete", "2"])
    time.sleep(1)
    
    # List tasks to see the deletion
    print("\n11. Listing tasks after deletion:")
    run_command([sys.executable, "-m", "src.todo_app.main", "list"])
    time.sleep(1)
    
    # Show error handling - try to update a non-existent task
    print("\n12. Demonstrating error handling (updating non-existent task):")
    run_command([sys.executable, "-m", "src.todo_app.main", "update", "999", "Non-existent task"])
    time.sleep(1)
    
    # Show error handling - try to mark a non-existent task
    print("\n13. Demonstrating error handling (marking non-existent task):")
    run_command([sys.executable, "-m", "src.todo_app.main", "mark", "999", "completed"])
    time.sleep(1)
    
    print("\nDemo completed!")
    print("\nThis demo showed all the core functionality of the console application:")
    print("- Adding tasks with title and description")
    print("- Listing all tasks in a formatted table")
    print("- Updating existing tasks")
    print("- Deleting tasks")
    print("- Marking tasks as complete/incomplete")
    print("- Error handling for invalid operations")


if __name__ == "__main__":
    main()