import os
import re

# Use absolute path to access the backend routes.py file
backend_routes_path = 'C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src/routes.py'

# Read the routes.py file
with open(backend_routes_path, 'r', encoding='utf-8') as f:
    content = f.read()

print("Current auth import statement:")
for line in content.split('\n'):
    if '.auth import' in line:
        print(line)

# Check if authenticate_user is imported and add it if missing
if 'from .auth import' in content:
    # Check if authenticate_user is already in the import
    if 'authenticate_user' not in content:
        # Find the auth import line and add authenticate_user to it
        content = re.sub(
            r'(from \.auth import\s+([^\n]*))',
            r'from .auth import \2, authenticate_user',
            content
        )
        # Clean up any double commas or extra spaces
        content = content.replace(', ,', ', ').replace('  ', ' ')

# Write the updated content back
with open(backend_routes_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("\nUpdated auth import statement to include authenticate_user")