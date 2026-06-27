@echo off
echo.
echo  =============================================
echo   JARVIS AI Desktop Assistant — Setup
echo  =============================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found. Install from python.org
    pause
    exit /b 1
)
echo [OK] Python found

:: Create virtual environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)
echo [OK] Virtual environment ready

:: Activate venv
call venv\Scripts\activate.bat

:: Install dependencies
echo.
echo Installing dependencies (this takes 2-3 minutes)...
pip install -r requirements.txt --quiet

:: Install Playwright browsers
echo Installing Playwright browsers...
playwright install chromium --quiet

:: Setup .env file
if not exist ".env" (
    copy .env.example .env
    echo.
    echo [ACTION NEEDED] Open .env file and add your GROQ_API_KEY
    echo Get it FREE from: https://console.groq.com
    notepad .env
)

echo.
echo  =============================================
echo   Setup Complete! 
echo  =============================================
echo.
echo  To run Jarvis:
echo    1. Make sure .env has your GROQ_API_KEY
echo    2. Run: python jarvis.py
echo    3. Say "Jarvis" + your command
echo.
pause
