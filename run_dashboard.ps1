# Set error action preference
$ErrorActionPreference = "Continue"

# Check Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Cyan
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ $pythonVersion found" -ForegroundColor Green
} catch {
    Write-Host "✗ Python is not installed or not in PATH" -ForegroundColor Red
    exit 1
}

# Check if streamlit is installed
Write-Host "`nChecking Streamlit installation..." -ForegroundColor Cyan
$streamlit = python -m pip list 2>$null | Select-String "streamlit"

if ($null -eq $streamlit) {
    Write-Host "Streamlit not found. Installing dependencies..." -ForegroundColor Yellow
    
    # Install from requirements.txt if it exists
    if (Test-Path "requirements.txt") {
        Write-Host "Installing from requirements.txt..." -ForegroundColor Cyan
        python -m pip install -r requirements.txt
    } else {
        # Fallback to individual package installation
        Write-Host "Installing individual packages..." -ForegroundColor Cyan
        python -m pip install streamlit pandas numpy matplotlib seaborn plotly
    }
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "✗ Installation failed" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "✓ Streamlit is already installed" -ForegroundColor Green
    Write-Host "  $($streamlit.Line)" -ForegroundColor Green
}

# Run dashboard
Write-Host "`nStarting Streamlit dashboard..." -ForegroundColor Cyan
Write-Host "Dashboard will open at: http://localhost:8501" -ForegroundColor Yellow
Write-Host "Press CTRL+C to stop the dashboard`n" -ForegroundColor Yellow

# Add a small delay
Start-Sleep -Milliseconds 500

# Run streamlit
python -m streamlit run dashboard.py

if ($LASTEXITCODE -ne 0) {
    Write-Host "`n✗ Dashboard failed to start" -ForegroundColor Red
    pause
    exit 1
}
