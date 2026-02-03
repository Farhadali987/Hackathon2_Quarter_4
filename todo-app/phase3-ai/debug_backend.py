import sys
import os
import traceback

# Add the backend directory to the path
backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
backend_src = os.path.join(backend_dir, 'src')

# Change to the backend src directory to ensure proper imports
os.chdir(backend_src)
sys.path.insert(0, backend_dir)
sys.path.insert(0, backend_src)

print(f"Backend dir: {backend_dir}")
print(f"Backend src: {backend_src}")
print(f"Current working directory: {os.getcwd()}")
print(f"Path exists: {os.path.exists(backend_src)}")

try:
    print("Attempting to import main app...")
    # Use importlib to properly handle the module import
    import importlib.util
    spec = importlib.util.spec_from_file_location("main", os.path.join(backend_src, "main.py"))
    main_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(main_module)
    app = main_module.app
    print("Successfully imported app")

    import uvicorn
    print("Successfully imported uvicorn")

    print("Starting server...")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")

except Exception as e:
    print(f"Error occurred: {e}")
    print("Traceback:")
    traceback.print_exc()