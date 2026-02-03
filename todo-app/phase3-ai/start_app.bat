@echo off
REM Startup script for the AI Todo Chatbot application

echo Starting AI Todo Chatbot Application...

REM Start the backend server in a new window
start "AI Todo Chatbot Backend" cmd /k "cd /d E:\hack2\my-res\todo-app\phase3-ai\backend\src && py -3.12 -c \"import sys; sys.path.insert(0, '.'); from main import app; import uvicorn; print('AI Todo Chatbot backend server starting on http://127.0.0.1:8000'); print('Press Ctrl+C to stop the server'); uvicorn.run(app, host='127.0.0.1', port=8000, log_level='info')\""

timeout /t 5 /nobreak > nul

REM Start the frontend server in a new window
start "AI Todo Chatbot Frontend" cmd /k "cd /d E:\hack2\my-res\todo-app\phase3-ai\frontend && npx next dev -p 3000"

echo.
echo AI Todo Chatbot Application is starting!
echo.
echo Backend API: http://127.0.0.1:8000
echo Frontend UI: http://localhost:3000
echo Chat Interface: http://localhost:3000/chat
echo.
echo Servers are starting in separate windows.
pause