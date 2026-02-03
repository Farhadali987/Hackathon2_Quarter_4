import sys
import os
from pathlib import Path

# Add the project root and backend/src to the Python path
project_root = Path(__file__).parent
backend_src = project_root / "backend" / "src"

sys.path.insert(0, str(project_root))
sys.path.insert(0, str(backend_src))

# Change to the backend src directory
os.chdir(backend_src)

# Import and run the application
try:
    from main import app
    import uvicorn

    print("AI Todo Chatbot backend server starting on http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server")
    
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info"
    )
except ImportError as e:
    print(f"Import error: {e}")
    print("Trying alternative import method...")
    
    # Alternative approach: patch the modules
    import importlib.util
    import sys
    
    # Load main.py as a module
    spec = importlib.util.spec_from_file_location("main", "./main.py")
    main_module = importlib.util.module_from_spec(spec)
    
    # Execute the module
    spec.loader.exec_module(main_module)
    
    # Get the app instance
    app = main_module.app
    
    import uvicorn
    print("AI Todo Chatbot backend server starting on http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server")
    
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