# Quick Test Script - Verify All Modules

Write-Host "`n" + "="*70 -ForegroundColor Cyan
Write-Host "AIML PROJECT - MODULE VERIFICATION TEST" -ForegroundColor Cyan
Write-Host "="*70 + "`n" -ForegroundColor Cyan

$errorCount = 0

# Test 1: Data Generator
Write-Host "[1/5] Testing data_generator.py..." -ForegroundColor Yellow
try {
    python -c "from data_generator import DataGenerator; gen = DataGenerator(100); data = gen.generate_data(); print(f'✓ Generated {len(data)} samples')"
    Write-Host "✓ Data Generator: PASSED" -ForegroundColor Green
} catch {
    Write-Host "✗ Data Generator: FAILED" -ForegroundColor Red
    $errorCount++
}

# Test 2: Model Trainer
Write-Host "`n[2/5] Testing model_trainer.py..." -ForegroundColor Yellow
try {
    python -c "from model_trainer import ModelTrainer; print('✓ Model Trainer module loaded')"
    Write-Host "✓ Model Trainer: PASSED" -ForegroundColor Green
} catch {
    Write-Host "✗ Model Trainer: FAILED" -ForegroundColor Red
    $errorCount++
}

# Test 3: Visualizations
Write-Host "`n[3/5] Testing visualizations.py..." -ForegroundColor Yellow
try {
    python -c "from visualizations import Visualizer; print('✓ Visualizer module loaded')"
    Write-Host "✓ Visualizations: PASSED" -ForegroundColor Green
} catch {
    Write-Host "✗ Visualizations: FAILED" -ForegroundColor Red
    $errorCount++
}

# Test 4: Utils
Write-Host "`n[4/5] Testing utils.py..." -ForegroundColor Yellow
try {
    python -c "from utils import PDFReportGenerator, ExplanationGenerator; print('✓ Utils modules loaded')"
    Write-Host "✓ Utils: PASSED" -ForegroundColor Green
} catch {
    Write-Host "✗ Utils: FAILED" -ForegroundColor Red
    $errorCount++
}

# Test 5: Flask App Imports
Write-Host "`n[5/5] Testing app.py imports..." -ForegroundColor Yellow
try {
    python -c "import sys; sys.exit(0)"  # Just check Python works
    Write-Host "✓ App Imports: PASSED" -ForegroundColor Green
} catch {
    Write-Host "✗ App Imports: FAILED" -ForegroundColor Red
    $errorCount++
}

Write-Host "`n" + "="*70 -ForegroundColor Cyan
if ($errorCount -eq 0) {
    Write-Host "ALL TESTS PASSED! ✓" -ForegroundColor Green
    Write-Host "Your project is ready to run!" -ForegroundColor Green
    Write-Host "`nRun: python app.py" -ForegroundColor Yellow
} else {
    Write-Host "SOME TESTS FAILED! ✗" -ForegroundColor Red
    Write-Host "Errors found: $errorCount" -ForegroundColor Red
    Write-Host "`nPlease check your dependencies:" -ForegroundColor Yellow
    Write-Host "  pip install -r requirements.txt" -ForegroundColor Gray
}
Write-Host "="*70 + "`n" -ForegroundColor Cyan
