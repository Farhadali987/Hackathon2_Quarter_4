"""
Test suite for the Todo Application Phase II
Verifies authentication and user isolation functionality
"""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select
from unittest.mock import patch
import uuid
from datetime import datetime
from jose import jwt

from backend.src.main import app
from backend.src.database import engine, get_session
from backend.src.models import User, Todo, TodoStatus, TodoPriority
from backend.src.auth_better import SECRET_KEY, ALGORITHM


# Override the get_session dependency for testing
@pytest.fixture(scope="module")
def test_client():
    with TestClient(app) as client:
        yield client


@pytest.fixture(scope="function")
def db_session():
    with Session(engine) as session:
        yield session


def create_mock_token(user_id: str, email: str) -> str:
    """Create a mock JWT token for testing purposes"""
    data = {
        "userId": user_id,
        "email": email,
        "exp": datetime.utcnow().timestamp() + 3600  # Token expires in 1 hour
    }
    token = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
    return token


def test_authentication_required_for_todos_endpoint(test_client, db_session):
    """Test that accessing todos endpoint requires authentication"""
    response = test_client.get("/api/v1/todos")
    assert response.status_code == 401  # Unauthorized


def test_user_isolation_in_todos_retrieval(test_client, db_session):
    """Test that users can only access their own todos"""
    # Create two users
    user1 = User(
        id=uuid.uuid4(),
        email="user1@example.com",
        name="User 1",
        password_hash="$2b$12$dummy_hash_for_testing"
    )
    user2 = User(
        id=uuid.uuid4(),
        email="user2@example.com",
        name="User 2",
        password_hash="$2b$12$dummy_hash_for_testing"
    )
    
    db_session.add(user1)
    db_session.add(user2)
    db_session.commit()
    
    # Create todos for user1
    todo1 = Todo(
        id=uuid.uuid4(),
        title="User 1 Todo 1",
        description="Description for user 1",
        status=TodoStatus.PENDING,
        priority=TodoPriority.MEDIUM,
        user_id=user1.id
    )
    todo2 = Todo(
        id=uuid.uuid4(),
        title="User 1 Todo 2",
        description="Another description for user 1",
        status=TodoStatus.COMPLETED,
        priority=TodoPriority.HIGH,
        user_id=user1.id
    )
    
    # Create todos for user2
    todo3 = Todo(
        id=uuid.uuid4(),
        title="User 2 Todo 1",
        description="Description for user 2",
        status=TodoStatus.PENDING,
        priority=TodoPriority.LOW,
        user_id=user2.id
    )
    
    db_session.add(todo1)
    db_session.add(todo2)
    db_session.add(todo3)
    db_session.commit()
    
    # Create tokens for both users
    token1 = create_mock_token(str(user1.id), user1.email)
    token2 = create_mock_token(str(user2.id), user2.email)
    
    # Test user1 can only see their own todos
    response1 = test_client.get(
        "/api/v1/todos",
        headers={"Authorization": f"Bearer {token1}"}
    )
    assert response1.status_code == 200
    data1 = response1.json()
    user1_todos = data1.get("items", data1)  # Handle both paginated and non-paginated responses
    assert len(user1_todos) == 2
    for todo in user1_todos:
        assert todo["user_id"] == str(user1.id)
    
    # Test user2 can only see their own todos
    response2 = test_client.get(
        "/api/v1/todos",
        headers={"Authorization": f"Bearer {token2}"}
    )
    assert response2.status_code == 200
    data2 = response2.json()
    user2_todos = data2.get("items", data2)  # Handle both paginated and non-paginated responses
    assert len(user2_todos) == 1
    for todo in user2_todos:
        assert todo["user_id"] == str(user2.id)
    
    # Clean up
    db_session.delete(todo1)
    db_session.delete(todo2)
    db_session.delete(todo3)
    db_session.delete(user1)
    db_session.delete(user2)
    db_session.commit()


def test_user_cannot_access_other_users_todo(test_client, db_session):
    """Test that a user cannot access another user's todo"""
    # Create two users
    user1 = User(
        id=uuid.uuid4(),
        email="user1@example.com",
        name="User 1",
        password_hash="$2b$12$dummy_hash_for_testing"
    )
    user2 = User(
        id=uuid.uuid4(),
        email="user2@example.com",
        name="User 2",
        password_hash="$2b$12$dummy_hash_for_testing"
    )
    
    db_session.add(user1)
    db_session.add(user2)
    db_session.commit()
    
    # Create a todo for user2
    todo = Todo(
        id=uuid.uuid4(),
        title="User 2's Private Todo",
        description="This should not be accessible to user1",
        status=TodoStatus.PENDING,
        priority=TodoPriority.MEDIUM,
        user_id=user2.id
    )
    
    db_session.add(todo)
    db_session.commit()
    
    # Get token for user1
    token1 = create_mock_token(str(user1.id), user1.email)
    
    # Try to access user2's todo with user1's token
    response = test_client.get(
        f"/api/v1/todos/{todo.id}",
        headers={"Authorization": f"Bearer {token1}"}
    )
    
    # Should return 404 since user1 doesn't own this todo
    assert response.status_code == 404
    
    # Clean up
    db_session.delete(todo)
    db_session.delete(user1)
    db_session.delete(user2)
    db_session.commit()


def test_user_can_access_own_todo(test_client, db_session):
    """Test that a user can access their own todo"""
    # Create a user
    user = User(
        id=uuid.uuid4(),
        email="testuser@example.com",
        name="Test User",
        password_hash="$2b$12$dummy_hash_for_testing"
    )
    
    db_session.add(user)
    db_session.commit()
    
    # Create a todo for the user
    todo = Todo(
        id=uuid.uuid4(),
        title="User's Own Todo",
        description="This should be accessible to the user",
        status=TodoStatus.PENDING,
        priority=TodoPriority.MEDIUM,
        user_id=user.id
    )
    
    db_session.add(todo)
    db_session.commit()
    
    # Get token for the user
    token = create_mock_token(str(user.id), user.email)
    
    # Access user's own todo
    response = test_client.get(
        f"/api/v1/todos/{todo.id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Should return 200 since user owns this todo
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == str(todo.id)
    assert data["user_id"] == str(user.id)
    
    # Clean up
    db_session.delete(todo)
    db_session.delete(user)
    db_session.commit()


if __name__ == "__main__":
    pytest.main([__file__])