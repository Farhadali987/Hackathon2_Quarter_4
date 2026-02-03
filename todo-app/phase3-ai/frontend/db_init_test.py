import sys
import os

# Add the backend src directory to the Python path
sys.path.insert(0, 'C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src')

try:
    print("Attempting to initialize the database...")
    
    # Import the main app to trigger the startup event
    from main import on_startup
    
    print("Calling on_startup()...")
    on_startup()
    print("Database initialization completed successfully!")
    
    # Now try to check if tables exist by querying the database
    from database import engine
    from sqlalchemy import inspect
    
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"Tables in database: {tables}")
    
except Exception as e:
    print(f"Error during database initialization: {e}")
    import traceback
    traceback.print_exc()