import os
import sys
import subprocess

# Add the src directory to the Python path
src_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend', 'src')
sys.path.insert(0, src_dir)

# Change to the src directory
os.chdir(src_dir)

print(f"Current working directory: {os.getcwd()}")
print(f"Python path: {sys.path[:3]}...")  # Show first 3 entries

# Set the PYTHONPATH environment variable
env = os.environ.copy()
env['PYTHONPATH'] = src_dir + ';' + env.get('PYTHONPATH', '')

print("Starting AI Todo Chatbot backend server on port 8000...")
print("Server is now running on http://127.0.0.1:8000")
print("API documentation available at http://127.0.0.1:8000/docs")
print("Press Ctrl+C to stop the server")

try:
    # Run uvicorn directly with the environment set
    result = subprocess.run([
        sys.executable, 
        '-m', 'uvicorn', 
        'main:app', 
        '--host', '127.0.0.1', 
        '--port', '8000',
        '--log-level', 'info'
    ], env=env, check=True)
except subprocess.CalledProcessError as e:
    print(f"Server exited with error: {e}")
except KeyboardInterrupt:
    print("\nServer stopped by user")