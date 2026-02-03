"""
Test script for the Chat Controller
"""

import asyncio
import sys
import os
from pathlib import Path

# Add the project root to the path so we can import modules
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from backend.src.services.chat_controller import ChatController
from backend.src.database import get_session
from backend.src.models import User
from sqlmodel import Session
from backend.src.schemas import TodoCreate, TodoPriority


def test_chat_controller():
    """Test the chat controller functionality"""
    print("Testing Chat Controller...")
    
    # Get a database session
    session_gen = get_session()
    session = next(session_gen)
    
    try:
        # Create a test user (or get an existing one)
        # For this test, we'll use a mock user ID
        test_user_id = "123e4567-e89b-12d3-a456-426614174000"  # Example UUID
        
        # Initialize the chat controller
        chat_controller = ChatController(db_session=session)
        
        # Test creating a conversation
        print("\n1. Creating a conversation...")
        conversation = chat_controller.create_conversation(test_user_id)
        print(f"   Created conversation: {conversation.conversation_id}")
        
        # Test processing a message
        print("\n2. Processing a message...")
        message_response = asyncio.run(
            chat_controller.process_message(
                conversation_id=conversation.conversation_id,
                user_id=test_user_id,
                message_content="Add a new task to buy groceries",
            )
        )
        print(f"   Response: {message_response.message}")
        print(f"   Action taken: {message_response.action_taken}")
        
        # Test getting conversation history
        print("\n3. Getting conversation history...")
        history = chat_controller.get_conversation_history(conversation.conversation_id)
        print(f"   Number of messages in history: {len(history)}")
        for i, msg in enumerate(history):
            print(f"   Message {i+1}: [{msg.role}] {msg.content[:50]}...")
        
        # Test ending conversation
        print("\n4. Ending conversation...")
        ended = chat_controller.end_conversation(conversation.conversation_id)
        print(f"   Conversation ended: {ended}")
        
        print("\nChat Controller test completed successfully!")
        
    except Exception as e:
        print(f"Error during testing: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Close the session
        session.close()


if __name__ == "__main__":
    test_chat_controller()