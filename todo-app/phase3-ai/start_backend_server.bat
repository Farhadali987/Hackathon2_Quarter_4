@echo off
REM Batch file to start the AI Todo Chatbot backend server

echo Starting AI Todo Chatbot backend server...
echo.

REM Navigate to the backend source directory
cd /d "E:\hack2\my-res\todo-app\phase3-ai\backend\src"

REM Start the FastAPI server
echo Attempting to start server on port 8000...
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload

pause