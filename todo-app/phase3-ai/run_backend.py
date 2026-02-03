import os
import sys
import threading
import time

# Add the project root to the Python path
project_root = os.path.dirname(os.path.abspath(__file__))
backend_src = os.path.join(project_root, 'backend', 'src')

sys.path.insert(0, project_root)
sys.path.insert(0, backend_src)

# Change the working directory to the backend src
os.chdir(backend_src)

def run_server():
    try:
        # Import the app after adjusting the path
        from main import app
        import uvicorn
        
        print("Starting server on http://127.0.0.1:8000")
        print("Press Ctrl+C to stop the server")
        
        # Run the server
        uvicorn.run(
            app, 
            host="127.0.0.1", 
            port=8000, 
            log_level="info"
        )
    except Exception as e:
        print(f"Error starting server: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_server()