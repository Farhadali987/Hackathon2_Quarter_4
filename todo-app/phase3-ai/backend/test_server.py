import sys
import os

# Add the backend directory to the Python path so relative imports work
backend_dir = os.path.dirname(os.path.abspath(__file__))  # This is the backend directory
sys.path.insert(0, backend_dir)

print('Testing imports...')

try:
    from src.config import settings
    print('[OK] Config imported successfully')
except Exception as e:
    print(f'[ERROR] Config import failed: {e}')

try:
    from src.database import create_db_and_tables
    print('[OK] Database module imported successfully')
except Exception as e:
    print(f'[ERROR] Database import failed: {e}')

try:
    from src.routes import router
    print('[OK] Routes module imported successfully')
except Exception as e:
    print(f'[ERROR] Routes import failed: {e}')

try:
    from src.main import app
    print('[OK] Main app imported successfully')

    import uvicorn
    print('[OK] Uvicorn imported successfully')

    print('Starting server on http://127.0.0.1:8000')
    print('Server is now running. Press Ctrl+C to stop.')
    uvicorn.run(app, host='127.0.0.1', port=8000, log_level='info')
except Exception as e:
    print(f'[ERROR] Main app import failed: {e}')
    import traceback
    traceback.print_exc()