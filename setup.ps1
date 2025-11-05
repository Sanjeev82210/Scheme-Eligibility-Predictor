# Setup Script for AIML Government Scheme Predictor
# Run this script to set up the project environment

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "AIML Government Scheme Predictor Setup" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Check Python version
Write-Host "[1/5] Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found! Please install Python 3.8+" -ForegroundColor Red
    exit 1
}

# Create virtual environment
Write-Host "`n[2/5] Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "  Virtual environment already exists." -ForegroundColor Gray
} else {
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`n[3/5] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host "✓ Virtual environment activated" -ForegroundColor Green

# Install dependencies
Write-Host "`n[4/5] Installing dependencies..." -ForegroundColor Yellow
Write-Host "  This may take a few minutes..." -ForegroundColor Gray
pip install --upgrade pip
pip install -r requirements.txt
Write-Host "✓ Dependencies installed" -ForegroundColor Green

# Create necessary directories
Write-Host "`n[5/5] Creating project directories..." -ForegroundColor Yellow
if (-not (Test-Path "models")) { New-Item -ItemType Directory -Path "models" | Out-Null }
if (-not (Test-Path "static")) { New-Item -ItemType Directory -Path "static" | Out-Null }
if (-not (Test-Path "static/plots")) { New-Item -ItemType Directory -Path "static/plots" | Out-Null }
Write-Host "✓ Directories created" -ForegroundColor Green

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Setup Complete! 🎉" -ForegroundColor Green
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Make sure virtual environment is activated:" -ForegroundColor White
Write-Host "     .\venv\Scripts\Activate.ps1`n" -ForegroundColor Gray
Write-Host "  2. Run the application:" -ForegroundColor White
Write-Host "     python app.py`n" -ForegroundColor Gray
Write-Host "  3. Open your browser to:" -ForegroundColor White
Write-Host "     http://localhost:8000`n" -ForegroundColor Gray

Write-Host "For more information, see README.md" -ForegroundColor Cyan
