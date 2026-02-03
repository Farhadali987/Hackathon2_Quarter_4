import sys
import os

# Add the project root and backend/src to the Python path
project_root = os.path.dirname(os.path.abspath(__file__))
backend_src = os.path.join(project_root, 'backend', 'src')

sys.path.insert(0, project_root)
sys.path.insert(0, backend_src)

# Change to the backend/src directory to ensure proper relative imports
original_cwd = os.getcwd()
os.chdir(backend_src)

try:
    from main import app
    import uvicorn

    print("Starting server on http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
finally:
    # Restore original working directory
    os.chdir(original_cwd)