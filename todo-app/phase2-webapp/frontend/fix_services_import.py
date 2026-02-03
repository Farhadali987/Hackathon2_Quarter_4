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
    print("Checking and fixing the services.py file...")

    # Read the services.py file
    services_path = Path('src/services.py')
    with open(services_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Check if get_password_hash is imported
    if 'get_password_hash' not in content:
        # Add import from auth module
        if 'from .auth import' in content:
            # Find the auth import line and add get_password_hash to it
            import_line_start = content.find('from .auth import')
            import_line_end = content.find('\n', import_line_start)
            if import_line_end == -1:  # If no newline found, it's the last line
                import_line_end = len(content)
            
            import_line = content[import_line_start:import_line_end]
            
            # Check if get_password_hash is already imported
            if 'get_password_hash' not in import_line:
                # Add get_password_hash to the import
                content = content.replace(import_line, import_line + ', get_password_hash')
                content = content.replace(', ,', ', ')  # Clean up any double commas
        else:
            # Add the import at the top
            import_statement = 'from .auth import get_password_hash\n'
            # Find the first import line and add after it
            first_import_pos = content.find('import')
            if first_import_pos != -1:
                # Find the end of the first import block
                end_of_block = content.find('\n\n', first_import_pos)
                if end_of_block == -1:
                    end_of_block = len(content)
                content = content[:end_of_block] + '\n' + import_statement + content[end_of_block:]

    # Write the fixed content back to the file
    with open(services_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print("Fixed the services.py file to import get_password_hash")
    
except Exception as e:
    print(f"Error fixing services.py: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Restore original working directory
    os.chdir(original_cwd)