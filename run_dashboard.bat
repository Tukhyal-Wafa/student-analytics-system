@echo off
echo ========================================
echo Student Analytics System
echo ========================================
echo.
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from python.org
    pause
    exit /b 1
)

echo Python found!
echo.
echo Installing/Checking dependencies...
pip install -r requirements.txt >nul 2>&1

echo.
echo Launching dashboard...
echo.
echo Dashboard will open in your browser at http://localhost:8501
echo Press Ctrl+C to stop the server
echo.
streamlit run dashboard.py
