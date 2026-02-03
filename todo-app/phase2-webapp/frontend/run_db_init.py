import subprocess
import sys
import os
from pathlib import Path

# Path to the backend src directory
backend_src_path = Path('C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src')

# Python code to create database tables
create_tables_code = '''
from database import engine
from models import User, Todo, TodoTagLink  # Import all models to register them with SQLModel
from sqlmodel import SQLModel
from sqlalchemy import inspect

def create_database_tables():
    """Create all database tables"""
    print("Creating all database tables...")
    SQLModel.metadata.create_all(engine)
    print("Database tables created successfully!")
    
    # Verify tables were created
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"Tables in database after creation: {tables}")
    
    if "user" in [table.lower() for table in tables] or "users" in [table.lower() for table in tables]:
        print("OK User table exists")
    else:
        print("XX User table does not exist")

    if "todo" in [table.lower() for table in tables]:
        print("OK Todo table exists")
    else:
        print("XX Todo table does not exist")
    
    return tables

if __name__ == "__main__":
    create_database_tables()
'''

# Write the code to a temporary file in the backend src directory
temp_script_path = Path('C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src/temp_init_db.py')

with open(temp_script_path, 'w') as f:
    f.write(create_tables_code)

print("Running database initialization in backend directory...")

# Run the script in the backend src directory
result = subprocess.run([
    sys.executable, str(temp_script_path)
], cwd=str(backend_src_path), capture_output=True, text=True)

print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)

# Clean up the temporary file
try:
    temp_script_path.unlink()
    print("Temporary file cleaned up")
except:
    print("Could not clean up temporary file")