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
    print("Fixing the auth.py file to handle password length...")

    # Read the auth.py file
    auth_path = Path('src/auth.py')
    with open(auth_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the get_password_hash function and modify it to truncate passwords if needed
    if 'def get_password_hash' in content:
        # Replace the get_password_hash function to handle long passwords
        new_function = '''
def get_password_hash(password: str) -> str:
    """
    Generate a hash for a plain password, truncating if longer than 72 bytes
    """
    # Bcrypt has a 72-byte password length limit
    # Truncate the password if it exceeds this limit
    if len(password.encode('utf-8')) > 72:
        # Truncate to 72 bytes while preserving character boundaries
        truncated = password.encode('utf-8')[:72].decode('utf-8', errors='ignore')
        return pwd_context.hash(truncated)
    return pwd_context.hash(password)
'''
        
        # Replace the existing function
        import re
        content = re.sub(
            r'def get_password_hash\(.*?\).*?\n(?:\s+.*?\n)*?(?=\n\s*def|\n\s*[^ \t#]|$)',
            new_function,
            content,
            flags=re.DOTALL
        )

    # Write the fixed content back to the file
    with open(auth_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print("Fixed the auth.py file to handle password length")
    
except Exception as e:
    print(f"Error fixing auth.py: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Restore original working directory
    os.chdir(original_cwd)