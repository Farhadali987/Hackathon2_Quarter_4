import sys
import os
from pathlib import Path

# Add the backend src directory to the Python path
backend_src_path = Path('C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src')
sys.path.insert(0, str(backend_src_path))

# Change to the backend directory to ensure proper relative imports
original_cwd = os.getcwd()
os.chdir(str(Path('C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend')))

try:
    print("Attempting to create database tables manually...")
    
    # Import the database and model components
    from database import engine
    from models import User, Todo, TodoTagLink  # Import all models to register them with SQLModel
    from sqlmodel import SQLModel
    
    # Create all tables
    print("Creating all tables...")
    SQLModel.metadata.create_all(engine)
    print("Database tables created successfully!")
    
    # Verify tables were created
    from sqlalchemy import inspect
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"Tables in database after creation: {tables}")
    
    if 'user' in [table.lower() for table in tables] or 'users' in [table.lower() for table in tables]:
        print("✓ User table exists")
    else:
        print("✗ User table does not exist")
        
    if 'todo' in [table.lower() for table in tables]:
        print("✓ Todo table exists")
    else:
        print("✗ Todo table does not exist")

except Exception as e:
    print(f"Error creating database tables: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Restore original working directory
    os.chdir(original_cwd)