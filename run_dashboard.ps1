# Check if streamlit is installed
$streamlit = python -m pip list | findstr streamlit

if ($null -eq $streamlit) {
    Write-Host "Installing Streamlit and dependencies..." -ForegroundColor Yellow
    python -m pip install streamlit pandas numpy matplotlib seaborn plotly
} else {
    Write-Host "Streamlit is already installed" -ForegroundColor Green
}

# Run dashboard
Write-Host "Starting Streamlit dashboard..." -ForegroundColor Cyan
python -m streamlit run dashboard.py
