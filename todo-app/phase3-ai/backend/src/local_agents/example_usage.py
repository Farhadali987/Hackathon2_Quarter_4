"""
Example usage of the specialized agents for the AI-powered Todo Application
Demonstrates integration between chat controller, UI generator, and backend operations
"""

import asyncio
from sqlmodel import create_engine, Session
from backend.src.agents import AgentsManager
from backend.src.database import DATABASE_URL


def setup_example():
    """
    Setup example demonstrating how to initialize and use the agents
    """
    # Create database engine
    engine = create_engine(DATABASE_URL)
    
    # Create a database session
    with Session(engine) as session:
        # Initialize the agents manager
        agents_manager = AgentsManager(session)
        
        # Example: Process a user command
        user_id = "example-user-id"
        command = "Add a high priority task to buy groceries tomorrow"
        
        print("Processing user command...")
        result = asyncio.run(
            agents_manager.process_user_command(
                user_id=user_id,
                command=command
            )
        )
        
        print(f"Success: {result['success']}")
        if 'backend_result' in result:
            print(f"Backend result: {result['backend_result'].dict()}")
        print(f"Chat result: {result['chat_result'].dict()}")
        
        # Example: Generate UI components based on conversation context
        print("\nGenerating UI components...")
        conversation_context = {
            "title": "My Todo Assistant",
            "messages": [
                {"role": "user", "content": command, "timestamp": "2023-01-01T10:00:00Z"},
                {"role": "assistant", "content": "I've added the grocery task for tomorrow", "timestamp": "2023-01-01T10:01:00Z"}
            ],
            "todos": [
                {"id": "1", "title": "Buy groceries", "priority": "high", "status": "pending"}
            ],
            "current_intent": "create_todo",
            "recent_actions": ["create_todo", "update_todo", "complete_todo"]
        }
        
        ui_components = agents_manager.generate_chat_ui(conversation_context)
        print(f"Generated UI components: {list(ui_components.keys())}")
        
        # Example: Get user statistics
        print("\nGetting user statistics...")
        stats = agents_manager.get_user_statistics(user_id)
        print(f"User statistics: {stats}")
        
        # Example: Cleanup resources
        print("\nCleaning up resources...")
        cleanup_result = agents_manager.cleanup_resources()
        print(f"Cleanup result: {cleanup_result}")


async def advanced_example():
    """
    Advanced example showing more complex interactions
    """
    # Create database engine
    engine = create_engine(DATABASE_URL)
    
    # Create a database session
    with Session(engine) as session:
        # Initialize the agents manager
        agents_manager = AgentsManager(session)
        
        # Simulate a conversation with multiple turns
        user_id = "advanced-example-user"
        conversation_id = None
        
        commands = [
            "Add a task to prepare presentation for Friday",
            "Set the priority to high",
            "Update the presentation task to be due on Thursday instead",
            "Mark the presentation task as completed"
        ]
        
        print("Simulating multi-turn conversation...")
        for i, command in enumerate(commands):
            print(f"\nTurn {i+1}: {command}")
            
            result = await agents_manager.process_user_command(
                user_id=user_id,
                command=command,
                conversation_id=conversation_id
            )
            
            if result['success']:
                conversation_id = result['chat_result'].conversation_id
                print(f"  Response: {result['chat_result'].message}")
                print(f"  Action taken: {result['chat_result'].action_taken}")
            else:
                print(f"  Error: {result.get('backend_error', 'Unknown error')}")


def main():
    """
    Main function to run the examples
    """
    print("=== AI-Powered Todo Application Agents Demo ===\n")
    
    print("1. Basic Example:")
    setup_example()
    
    print("\n" + "="*50 + "\n")
    
    print("2. Advanced Example:")
    asyncio.run(advanced_example())
    
    print("\n=== Demo Complete ===")


if __name__ == "__main__":
    main()