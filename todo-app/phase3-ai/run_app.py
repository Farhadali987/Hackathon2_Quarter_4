import subprocess
import sys
import os
import threading
import time
from pathlib import Path

def run_backend():
    """Run the backend server in a separate thread"""
    try:
        # Change to the backend directory
        backend_dir = Path(__file__).parent / "backend" / "src"
        os.chdir(backend_dir)
        
        # Add the current directory to Python path
        sys.path.insert(0, str(backend_dir))
        
        # Import and run the app
        from main import app
        import uvicorn
        
        print("Starting AI Todo Chatbot backend server on http://127.0.0.1:8000")
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
        
    except ImportError as e:
        print(f"Import error in backend: {e}")
        # Try to fix the import by patching sys.modules
        import importlib.util
        spec = importlib.util.spec_from_file_location("main", "main.py")
        main_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(main_module)
        
        app = main_module.app
        import uvicorn
        print("Starting AI Todo Chatbot backend server on http://127.0.0.1:8000")
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
    except Exception as e:
        print(f"Error running backend: {e}")
        import traceback
        traceback.print_exc()

def run_frontend():
    """Run the frontend server"""
    try:
        frontend_dir = Path(__file__).parent / "frontend"
        os.chdir(frontend_dir)
        
        # Ensure the environment variable is set
        env = os.environ.copy()
        env["PORT"] = "3000"
        env["NEXT_PUBLIC_BACKEND_URL"] = "http://localhost:8000"
        
        print("Starting AI Todo Chatbot frontend server on http://localhost:3000")
        subprocess.run(["npx", "next", "dev", "-p", "3000"], env=env)
    except Exception as e:
        print(f"Error running frontend: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("Starting AI Todo Chatbot Application...")
    print("=====================================")
    
    # Start backend in a separate thread
    backend_thread = threading.Thread(target=run_backend, daemon=True)
    backend_thread.start()
    
    # Wait a bit for the backend to start
    time.sleep(5)
    
    # Start frontend in the main process
    run_frontend()