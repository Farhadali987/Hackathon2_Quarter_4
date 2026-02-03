Write-Host "Starting Todo App Phase II on Windows..." -ForegroundColor Green

# Navigate to frontend directory and clear Next.js cache
Set-Location -Path "frontend"
Write-Host "Clearing Next.js cache..." -ForegroundColor Yellow
if (Test-Path ".next") {
    Remove-Item -Recurse -Force ".next"
}

# Start the Next.js development server in a new PowerShell window
Write-Host "Starting frontend development server..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "npm run dev"

# Navigate to backend directory and start the backend in a new PowerShell window
Write-Host "Starting backend development server..." -ForegroundColor Yellow
Set-Location -Path "../backend"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "uvicorn main:app --reload --host 0.0.0.0 --port 8000"

Write-Host "Both servers started successfully!" -ForegroundColor Green