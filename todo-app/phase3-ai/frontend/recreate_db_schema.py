import sqlite3
import uuid
from datetime import datetime

# Connect to the database
db_path = 'C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/todo_app.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Drop existing tables if they exist
cursor.execute("DROP TABLE IF EXISTS todo;")
cursor.execute("DROP TABLE IF EXISTS user;")

# Create the User table with proper SQLModel schema
user_table_sql = '''
CREATE TABLE user (
    id TEXT PRIMARY KEY,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    name TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
    last_login_at TEXT
);
'''

# Create the Todo table with proper SQLModel schema
todo_table_sql = '''
CREATE TABLE todo (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT 0,
    priority TEXT DEFAULT 'medium',
    due_date TEXT,
    user_id TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES user(id)
);
'''

try:
    print("Creating User table with proper schema...")
    cursor.execute(user_table_sql)
    print("User table created successfully")
    
    print("Creating Todo table with proper schema...")
    cursor.execute(todo_table_sql)
    print("Todo table created successfully")
    
    # Commit the changes
    conn.commit()
    print("Database tables recreated with proper schema successfully!")
    
    # Verify tables were created
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Tables in database: {[table[0] for table in tables]}")
    
    # Describe the user table
    cursor.execute("PRAGMA table_info(user);")
    user_columns = cursor.fetchall()
    print("User table columns:", [col[1] for col in user_columns])
    
    # Describe the todo table
    cursor.execute("PRAGMA table_info(todo);")
    todo_columns = cursor.fetchall()
    print("Todo table columns:", [col[1] for col in todo_columns])

except Exception as e:
    print(f"Error recreating database tables: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Close the connection
    conn.close()