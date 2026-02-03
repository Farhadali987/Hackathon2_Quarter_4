import os
import re

# Use absolute path to access the backend routes.py file
backend_routes_path = 'C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src/routes.py'

# Read the routes.py file
with open(backend_routes_path, 'r', encoding='utf-8') as f:
    content = f.read()

print("Original content preview:")
print(content[:1000])  # Print first 1000 characters

# Look for the login function
login_func_pattern = r'async def login_user.*?session: Session = Depends\(get_session\).*?user = authenticate_user\(session, login_request\.email, login_request\.password\)\s*\n\s*\n\s*user = authenticate_user\(session, email, password\)'
match = re.search(login_func_pattern, content, re.DOTALL)

if match:
    print("\nFound the problematic login function!")
    # Replace the duplicate line
    fixed_content = re.sub(
        r'(user = authenticate_user\(session, login_request\.email, login_request\.password\))\s*\n\s*\n\s*(user = authenticate_user\(session, email, password\))',
        r'\1',
        content
    )
    
    # Ensure authenticate_user is imported
    if 'from .auth import' in fixed_content and 'authenticate_user' not in fixed_content.split():
        # Find the auth import line and add authenticate_user to it
        fixed_content = re.sub(
            r'(from \.auth import\s+)([^\n]+)',
            r'\1\2, authenticate_user',
            fixed_content
        )
        # Clean up any double commas
        fixed_content = fixed_content.replace(', ,', ', ')
    
    # Write the fixed content back to the file
    with open(backend_routes_path, 'w', encoding='utf-8') as f:
        f.write(fixed_content)
    
    print("Fixed the duplicate line issue in the login function and ensured authenticate_user is imported")
else:
    print("\nPattern not found in the file")
    
    # Check if authenticate_user is properly imported
    if 'authenticate_user' not in content:
        print('authenticate_user function is not imported')
        
        # Try to add the import
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('from .auth import'):
                # Add authenticate_user to the import
                lines[i] = line + ', authenticate_user'
                break
        
        # Write the updated content back
        with open(backend_routes_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        
        print("Added authenticate_user to the import statement")