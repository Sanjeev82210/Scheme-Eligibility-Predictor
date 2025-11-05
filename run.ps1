# Quick Start Script - Run the AIML Application

Write-Host "`n>> Starting AIML Government Scheme Predictor...`n" -ForegroundColor Cyan

# Check if virtual environment exists
if (-not (Test-Path "venv")) {
    Write-Host "[!] Virtual environment not found!" -ForegroundColor Yellow
    Write-Host "Please run setup.ps1 first:`n" -ForegroundColor White
    Write-Host "  .\setup.ps1`n" -ForegroundColor Gray
    exit 1
}

# Run the application using venv Python directly (no activation needed)
Write-Host "Starting Flask server...`n" -ForegroundColor Yellow
Write-Host "=" -Repeat 50 -ForegroundColor Cyan
Write-Host "Application will be available at: http://localhost:8000" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host "=" -Repeat 50 -ForegroundColor Cyan
Write-Host ""

.\venv\Scripts\python.exe app_quick.py
