@echo off
echo Starting Todo App Phase II on Windows...

REM Navigate to frontend directory and clear Next.js cache
echo Clearing Next.js cache...
cd frontend
if exist .next rmdir /s /q .next

REM Start the Next.js development server
echo Starting frontend development server...
start cmd /k "npm run dev"

REM Navigate to backend directory and start the backend
echo Starting backend development server...
cd ../backend
start cmd /k "uvicorn main:app --reload --host 0.0.0.0 --port 8000"

echo Both servers started successfully!
pause