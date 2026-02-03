@echo off
echo Starting Todo App Phase II on Windows...

REM Check if concurrently is installed
npm list -g concurrently >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo Installing concurrently globally...
    npm install -g concurrently
)

REM Start both frontend and backend servers
echo Starting frontend and backend development servers...
concurrently --kill-others-on-fail ^
    "cd frontend && npm run dev:win" ^
    "cd backend && python run_server.py"

pause