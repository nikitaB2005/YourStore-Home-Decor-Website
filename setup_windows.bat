@echo off
echo ========================================
echo   YourStore - Windows Setup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python from https://python.org
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo [1/5] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment!
    pause
    exit /b 1
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies!
    pause
    exit /b 1
)

echo [4/5] Running database migrations...
python manage.py migrate

echo [5/5] Setting up store (categories, products, admin)...
python manage.py setup_store

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Admin Login:
echo   URL: http://127.0.0.1:8000/admin-panel/login/
echo   Username: admin
echo   Password: admin123
echo.
echo Starting server...
echo Press Ctrl+C to stop the server.
echo.
python manage.py runserver
