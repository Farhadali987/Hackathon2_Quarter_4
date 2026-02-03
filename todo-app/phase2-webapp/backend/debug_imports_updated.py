#!/usr/bin/env python
# debug_imports.py - Script to test imports and identify issues

import sys
import traceback

print("Python version:", sys.version)
print("Python executable:", sys.executable)

try:
    print("\nTesting import of main app...")
    from src.main import app
    print("[OK] Main app imported successfully")
except Exception as e:
    print("[ERROR] Error importing main app:")
    traceback.print_exc()

try:
    print("\nTesting import of database...")
    from src.database import create_db_and_tables
    print("[OK] Database imported successfully")
except Exception as e:
    print("[ERROR] Error importing database:")
    traceback.print_exc()

try:
    print("\nTesting import of routes...")
    from src.routes import router
    print("[OK] Routes imported successfully")
except Exception as e:
    print("[ERROR] Error importing routes:")
    traceback.print_exc()

try:
    print("\nTesting import of models...")
    from src.models import User, Todo
    print("[OK] Models imported successfully")
except Exception as e:
    print("[ERROR] Error importing models:")
    traceback.print_exc()

try:
    print("\nTesting import of auth_better...")
    from src.auth_better import verify_better_auth_token
    print("[OK] Auth_better imported successfully")
except Exception as e:
    print("[ERROR] Error importing auth_better:")
    traceback.print_exc()

print("\nDebug script completed.")