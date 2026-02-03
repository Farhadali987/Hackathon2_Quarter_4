import sys
import os

# Add the src directory to the Python path
src_path = os.path.join(os.getcwd(), 'src')
sys.path.insert(0, src_path)

print(f"Current working directory: {os.getcwd()}")
print(f"Looking for src in: {src_path}")

# Check if the main.py file exists
main_file = os.path.join(src_path, 'main.py')
print(f"Main file exists: {os.path.exists(main_file)}")

try:
    # Try importing the main module
    from src import main
    print("Successfully imported src.main")
    
    # Try accessing the app
    app = main.app
    print(f"Successfully accessed app: {type(app)}")
    
    # Try importing other modules to check for errors
    from src import database
    print("Successfully imported src.database")
    
    from src import models
    print("Successfully imported src.models")
    
    from src import routes
    print("Successfully imported src.routes")
    
    print("\nAll modules imported successfully!")
    
except ImportError as e:
    print(f"Import error: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"Other error: {e}")
    import traceback
    traceback.print_exc()