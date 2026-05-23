@echo off
REM JNTUACEA Chatbot Setup Script for Windows

echo.
echo ========================================
echo JNTUACEA College Chatbot - Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo [1/5] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo [3/5] Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo [4/5] Creating uploads folder...
if not exist "uploads" mkdir uploads

echo [5/5] Setting up .env file...
if not exist ".env" (
    copy .env.example .env
    echo.
    echo ⚠️  IMPORTANT: Edit .env file with your Llama Cloud API key
    echo.
)

echo.
echo ========================================
echo Setup Complete! ✓
echo ========================================
echo.
echo To start the chatbot:
echo   1. Activate virtual environment: venv\Scripts\activate
echo   2. Edit .env with your Llama Cloud API key
echo   3. Run: python app.py
echo.
echo The chatbot will be available at: http://localhost:5000
echo.
pause
