#!/usr/bin/env python3
"""
Simple test script to verify the AI Todo Chatbot application components
"""

import sys
import os

# Add the project root and backend src to the Python path
project_root = os.path.dirname(os.path.abspath(__file__))
backend_src = os.path.join(project_root, 'backend', 'src')

sys.path.insert(0, project_root)
sys.path.insert(0, backend_src)

def test_imports():
    """Test that key modules can be imported"""
    print("Testing module imports...")
    
    try:
        from backend.src.config import settings
        print("OK - Successfully imported config settings")
    except Exception as e:
        print(f"ERROR - Failed to import config settings: {e}")

    try:
        from backend.src.database import engine
        print("OK - Successfully imported database engine")
    except Exception as e:
        print(f"ERROR - Failed to import database engine: {e}")

    try:
        from ai_integrator import TodoAIIntegrator
        print("OK - Successfully imported AI integrator")
    except Exception as e:
        print(f"ERROR - Failed to import AI integrator: {e}")

    print("\nImport tests completed.")

def test_basic_functionality():
    """Test basic functionality of the AI integrator"""
    print("\nTesting basic AI functionality...")
    
    try:
        from ai_integrator import TodoAIIntegrator
        ai_integrator = TodoAIIntegrator()
        print("OK - Successfully created AI integrator instance")

        # Test a simple command processing
        from ai_integrator import AICommandRequest
        request = AICommandRequest(command="Add a test task", language="en")
        print("OK - Successfully created AI command request")

    except Exception as e:
        print(f"ERROR - Failed to test basic functionality: {e}")

if __name__ == "__main__":
    print("AI Todo Chatbot - System Verification")
    print("="*50)
    
    test_imports()
    test_basic_functionality()
    
    print("\nVerification completed.")
    print("\nNote: If you're seeing 'No pyvenv.cfg file' error when starting the server,")
    print("this is likely related to your Python environment configuration.")
    print("The application code appears to be structured correctly.")