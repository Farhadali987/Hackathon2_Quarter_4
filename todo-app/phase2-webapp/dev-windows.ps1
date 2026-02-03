Write-Host "Starting Todo App Phase II on Windows..." -ForegroundColor Green

# Check if concurrently is installed
$ConcurrentlyInstalled = npm list -g concurrently 2>$null
if (-not $ConcurrentlyInstalled) {
    Write-Host "Installing concurrently globally..." -ForegroundColor Yellow
    npm install -g concurrently
}

# Start both frontend and backend servers
Write-Host "Starting frontend and backend development servers..." -ForegroundColor Yellow

# Define the processes
$FrontendProcess = Start-Process -FilePath "cmd" -ArgumentList "/c", "cd frontend && npm run dev:win" -PassThru
$BackendProcess = Start-Process -FilePath "cmd" -ArgumentList "/c", "cd backend && python run_server.py" -PassThru

Write-Host "Frontend PID: $($FrontendProcess.Id)" -ForegroundColor Cyan
Write-Host "Backend PID: $($BackendProcess.Id)" -ForegroundColor Cyan
Write-Host "Both servers started successfully!" -ForegroundColor Green

# Wait for either process to exit
do {
    Start-Sleep -Seconds 1
    $FrontendRunning = Get-Process -Id $FrontendProcess.Id -ErrorAction SilentlyContinue
    $BackendRunning = Get-Process -Id $BackendProcess.Id -ErrorAction SilentlyContinue
    
    # If either process has exited, terminate the other
    if (-not $FrontendRunning -or -not $BackendRunning) {
        if ($FrontendRunning) {
            Stop-Process -Id $FrontendProcess.Id -Force
            Write-Host "Terminated frontend server" -ForegroundColor Red
        }
        if ($BackendRunning) {
            Stop-Process -Id $BackendProcess.Id -Force
            Write-Host "Terminated backend server" -ForegroundColor Red
        }
        break
    }
} while ($true)

Write-Host "Servers stopped." -ForegroundColor Yellow