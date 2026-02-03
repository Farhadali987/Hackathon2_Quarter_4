import subprocess
import sys
import os

# Change to the backend directory
backend_dir = "C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend"

print("Testing backend server startup...")
try:
    # Try to run the backend server and capture output
    result = subprocess.run([
        sys.executable, "-c", 
        "from src.main import app; print('App loaded successfully')"
    ], cwd=backend_dir, capture_output=True, text=True)
    
    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)
    print("Return code:", result.returncode)
    
    if result.returncode != 0:
        print("Error loading the app. Let's check for import issues...")
        
        # Check if required modules are available
        modules_to_check = ['fastapi', 'sqlmodel', 'passlib', 'jose', 'uuid', 'datetime']
        for module in modules_to_check:
            try:
                __import__(module)
                print(f"✓ {module} is available")
            except ImportError as e:
                print(f"✗ {module} is NOT available: {e}")
                
        # Check if the auth module is working
        try:
            sys.path.insert(0, os.path.join(backend_dir, 'src'))
            from auth import authenticate_user
            print("✓ auth module is working")
        except Exception as e:
            print(f"✗ auth module has issues: {e}")
            
        # Check if the services module is working
        try:
            from services import UserService
            print("✓ services module is working")
        except Exception as e:
            print(f"✗ services module has issues: {e}")
            
except Exception as e:
    print(f"Error running test: {e}")