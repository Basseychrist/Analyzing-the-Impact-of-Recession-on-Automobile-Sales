@echo off
REM filepath: run_dashboard.bat
REM Batch file to run Streamlit dashboard on Windows

echo.
echo ========================================
echo Automobile Sales Analysis Dashboard
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if streamlit is installed
python -m pip list | find "streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing Streamlit and dependencies...
    if exist requirements.txt (
        python -m pip install -r requirements.txt
    ) else (
        python -m pip install streamlit pandas numpy matplotlib seaborn plotly
    )
    if errorlevel 1 (
        echo Error: Installation failed
        pause
        exit /b 1
    )
) else (
    echo Streamlit is already installed
)

echo.
echo Starting Streamlit dashboard...
echo Dashboard will open at: http://localhost:8501
echo Press CTRL+C to stop the dashboard
echo.

timeout /t 2

python -m streamlit run dashboard.py

if errorlevel 1 (
    echo Error: Dashboard failed to start
    pause
    exit /b 1
)
