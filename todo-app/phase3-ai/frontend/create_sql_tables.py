import sqlite3
import os

# Connect to the database
db_path = 'C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/todo_app.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create the User table if it doesn't exist
user_table_sql = '''
CREATE TABLE IF NOT EXISTS user (
    id TEXT PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login_at TIMESTAMP
);
'''

# Create the Todo table if it doesn't exist
todo_table_sql = '''
CREATE TABLE IF NOT EXISTS todo (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT 0,
    user_id TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES user(id)
);
'''

try:
    print("Creating User table...")
    cursor.execute(user_table_sql)
    print("User table created successfully")
    
    print("Creating Todo table...")
    cursor.execute(todo_table_sql)
    print("Todo table created successfully")
    
    # Commit the changes
    conn.commit()
    print("Database tables created successfully!")
    
    # Verify tables were created
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Tables in database: {[table[0] for table in tables]}")
    
    if 'user' in [table[0] for table in tables]:
        print("OK User table exists")
    else:
        print("XX User table does not exist")
        
    if 'todo' in [table[0] for table in tables]:
        print("OK Todo table exists")
    else:
        print("XX Todo table does not exist")

except Exception as e:
    print(f"Error creating database tables: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Close the connection
    conn.close()