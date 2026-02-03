@echo off
REM Backend startup script for Windows
REM This script starts the FastAPI backend server

echo Starting Todo App Backend Server...
echo.

cd /d "%~dp0"

REM Check if we're in the backend directory
if not exist "src\main.py" (
    echo Error: src\main.py not found. Make sure you're running this from the backend directory.
    pause
    exit /b 1
)

REM Start the server without --reload to avoid Windows multiprocessing issues
echo Backend server starting on http://localhost:8001
echo API documentation available at http://localhost:8001/docs
echo.
echo Press Ctrl+C to stop the server
echo.

uvicorn src.main:app --host 0.0.0.0 --port 8001

pause
