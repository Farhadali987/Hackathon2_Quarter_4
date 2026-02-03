import sys
import os
from contextlib import redirect_stderr
from io import StringIO

# Add the backend src directory to the Python path
sys.path.insert(0, 'C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src')

# Capture stderr to see any import errors
stderr_capture = StringIO()
try:
    with redirect_stderr(stderr_capture):
        # Import the necessary modules
        from database import get_session
        from models import User
        from schemas import UserCreate
        from services import UserService
        from sqlmodel import Session, select
        from auth import get_password_hash
        
    print("Modules imported successfully")
    
    # Test creating a user directly
    print("Testing user creation...")
    
    # Create a session
    session_gen = get_session()
    session = next(session_gen)
    
    try:
        # Create a test user
        user_data = UserCreate(email="test@example.com", password="securepassword123")
        
        # Check if user already exists
        existing_user = session.exec(select(User).where(User.email == user_data.email)).first()
        if existing_user:
            print("User already exists, deleting...")
            session.delete(existing_user)
            session.commit()
        
        # Create the user
        hashed_password = get_password_hash(user_data.password)
        db_user = User(
            email=user_data.email,
            password_hash=hashed_password
        )
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
        
        print(f"User created successfully: {db_user.email}")
        
    except Exception as e:
        print(f"Error creating user: {e}")
        import traceback
        traceback.print_exc()
    finally:
        session.close()
        
except Exception as e:
    print(f"Error during test: {e}")
    print("Captured stderr:")
    print(stderr_capture.getvalue())
    import traceback
    traceback.print_exc()