@echo off
echo ========================================
echo Student Analytics System - CLI Mode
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
python student_system.py
pause
