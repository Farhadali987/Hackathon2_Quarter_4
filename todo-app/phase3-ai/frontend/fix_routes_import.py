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
    print("Fixing the routes.py file to import authenticate_user...")

    # Read the routes.py file
    routes_path = Path('src/routes.py')
    with open(routes_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add authenticate_user to the auth import if it's not already there
    if 'from .auth import' in content and 'authenticate_user' not in content.split('\n'):
        # Find the auth import line and add authenticate_user to it
        import_line_start = content.find('from .auth import')
        import_line_end = content.find('\n', import_line_start)
        if import_line_end == -1:  # If no newline found, it's the last line
            import_line_end = len(content)
        
        import_line = content[import_line_start:import_line_end]
        
        # Check if authenticate_user is already imported
        if 'authenticate_user' not in import_line:
            # Add authenticate_user to the import
            if '(' in import_line and ')' not in import_line:
                # If it's a multi-line import, find the closing parenthesis
                end_pos = content.find(')', import_line_end)
                if end_pos != -1:
                    # Insert authenticate_user before the closing parenthesis
                    content = content[:end_pos] + ', authenticate_user' + content[end_pos:]
                else:
                    # If no closing parenthesis found, add to the line
                    content = content.replace(import_line, import_line + ', authenticate_user')
            else:
                # If it's a single line import
                if import_line.count(',') > 0:
                    # If there are already multiple imports, add to the end
                    content = content.replace(import_line, import_line + ', authenticate_user')
                else:
                    # If it's just importing one thing, modify the import
                    content = content.replace(
                        'from .auth import',
                        'from .auth import authenticate_user,'
                    )
                    content = content.replace(
                        'from .auth import authenticate_user, ,',
                        'from .auth import authenticate_user,'
                    )

    # Write the fixed content back to the file
    with open(routes_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print("Fixed the routes.py file to import authenticate_user")
    
except Exception as e:
    print(f"Error fixing routes.py: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Restore original working directory
    os.chdir(original_cwd)