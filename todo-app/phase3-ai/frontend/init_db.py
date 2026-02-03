import os
import sys
from pathlib import Path

# Add the backend src directory to the Python path
backend_src_path = Path('C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src')
sys.path.insert(0, str(backend_src_path))

# Change to the backend directory to ensure proper relative imports
original_cwd = os.getcwd()
os.chdir(str(Path('C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend')))

try:
    print("Initializing database tables...")
    
    # Import and run the database initialization
    from database import create_db_and_tables
    create_db_and_tables()
    
    print("Database tables created successfully!")
    
    # Verify tables were created by checking the database
    from database import engine
    from sqlalchemy import inspect
    
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"Tables in database: {tables}")
    
    if 'user' in [table.lower() for table in tables] or 'users' in [table.lower() for table in tables]:
        print("✓ User table exists")
    else:
        print("⚠ User table does not exist")
        
    if 'todo' in [table.lower() for table in tables]:
        print("✓ Todo table exists")
    else:
        print("⚠ Todo table does not exist")

except Exception as e:
    print(f"Error during database initialization: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Restore original working directory
    os.chdir(original_cwd)