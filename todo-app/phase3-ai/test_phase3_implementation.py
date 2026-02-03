"""
Comprehensive test script for Phase III AI Chatbot implementation.
Tests MCP tools, AI integration, and end-to-end functionality.
"""

import asyncio
import sys
import os
from uuid import uuid4

# Add backend to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend', 'src'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'mcp'))

from tools.add_task import add_task
from tools.list_tasks import list_tasks
from tools.complete_task import complete_task
from tools.delete_task import delete_task
from tools.update_task import update_task


async def test_mcp_tools():
    """Test all MCP tools."""
    print("=" * 60)
    print("PHASE III IMPLEMENTATION TEST")
    print("=" * 60)

    # Generate test user ID
    test_user_id = str(uuid4())
    print(f"\nTest User ID: {test_user_id}")
    print("-" * 60)

    # Test 1: Add Task
    print("\n1. Testing add_task tool...")
    result = await add_task(
        user_id=test_user_id,
        title="Buy groceries",
        description="Milk, eggs, bread, and vegetables",
        priority="high",
        tags=["shopping", "urgent"]
    )
    print(f"   Result: {result}")
    assert "error" not in result, f"add_task failed: {result}"
    task_id = result.get("task_id")
    assert task_id, "Task ID not returned"
    print("   ✅ Add task successful")

    # Test 2: List Tasks
    print("\n2. Testing list_tasks tool...")
    result = await list_tasks(
        user_id=test_user_id,
        status="all"
    )
    print(f"   Result: {result}")
    assert "error" not in result, f"list_tasks failed: {result}"
    assert result.get("count", 0) > 0, "No tasks found"
    print("   ✅ List tasks successful")

    # Test 3: Update Task
    print("\n3. Testing update_task tool...")
    result = await update_task(
        user_id=test_user_id,
        task_id=task_id,
        title="Buy groceries for the week",
        priority="medium"
    )
    print(f"   Result: {result}")
    assert "error" not in result, f"update_task failed: {result}"
    print("   ✅ Update task successful")

    # Test 4: Complete Task
    print("\n4. Testing complete_task tool...")
    result = await complete_task(
        user_id=test_user_id,
        task_id=task_id,
        completed=True
    )
    print(f"   Result: {result}")
    assert "error" not in result, f"complete_task failed: {result}"
    assert result.get("completed") == True, "Task not marked as completed"
    print("   ✅ Complete task successful")

    # Test 5: Add another task
    print("\n5. Adding second task...")
    result2 = await add_task(
        user_id=test_user_id,
        title="Schedule doctor appointment",
        priority="medium"
    )
    task_id_2 = result2.get("task_id")
    print(f"   Task 2 ID: {task_id_2}")
    print("   ✅ Second task added")

    # Test 6: List with filters
    print("\n6. Testing list_tasks with filters...")
    result = await list_tasks(
        user_id=test_user_id,
        status="completed"
    )
    print(f"   Completed tasks: {result.get('count', 0)}")
    assert result.get("count", 0) == 1, "Should have 1 completed task"
    print("   ✅ Filtered list successful")

    # Test 7: Delete Task
    print("\n7. Testing delete_task tool...")
    result = await delete_task(
        user_id=test_user_id,
        task_id=task_id_2
    )
    print(f"   Result: {result}")
    assert "error" not in result, f"delete_task failed: {result}"
    print("   ✅ Delete task successful")

    # Verify deletion
    print("\n8. Verifying deletion...")
    result = await list_tasks(user_id=test_user_id)
    print(f"   Remaining tasks: {result.get('count', 0)}")
    assert result.get("count", 0) == 1, "Should have only 1 task remaining"
    print("   ✅ Deletion verified")

    # Test 9: Error handling
    print("\n9. Testing error handling...")
    result = await add_task(user_id=test_user_id, title="")
    assert "error" in result, "Should return error for empty title"
    print(f"   Error handling test: {result.get('error')}")
    print("   ✅ Error handling working")

    print("\n" + "=" * 60)
    print("ALL TESTS PASSED! ✅")
    print("=" * 60)
    print(f"\n✅ MCP Tools Implementation Complete!")
    print(f"   - 5 tools implemented: add, list, complete, delete, update")
    print(f"   - All tools tested successfully")
    print(f"   - Error handling verified")
    print("\nNext steps:")
    print("1. Set up environment variables (DATABASE_URL, OPENAI_API_KEY)")
    print("2. Run MCP server: python mcp/mcp_server.py")
    print("3. Test AI integration with OpenAI Agents SDK")
    print("4. Run backend service with chat endpoint")
    print("5. Integrate with frontend ChatKit UI")


async def main():
    """Main test runner."""
    try:
        # Check environment
        print("Checking environment...")
        if not os.getenv("DATABASE_URL"):
            print("⚠️  Warning: DATABASE_URL not set in environment")
            print("   Using default: postgresql://localhost:5432/todo_app")
            os.environ["DATABASE_URL"] = "postgresql://localhost:5432/todo_app"

        # Run tests
        await test_mcp_tools()

    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
