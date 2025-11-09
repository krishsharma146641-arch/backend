@echo off
title AgriDetect - Starting Both Servers
color 0A
cls
echo ========================================
echo   AgriDetect - Starting Servers
echo ========================================
echo.

REM Change to script directory
cd /d "%~dp0"

REM Check virtual environment
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv venv
    pause
    exit /b 1
)

echo [1/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo [2/4] Starting Backend Server (port 8000)...
echo        This window will stay open for backend.
start "AgriDetect Backend" cmd /k "cd /d %~dp0 && %~dp0venv\Scripts\python.exe -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000"

echo [3/4] Waiting for backend to start...
timeout /t 5 /nobreak >nul

echo [4/4] Starting Frontend Server (port 8501)...
echo        This window will stay open for frontend.
start "AgriDetect Frontend" cmd /k "cd /d %~dp0 && %~dp0venv\Scripts\streamlit.exe run frontend/app.py --server.port 8501 --server.address 0.0.0.0"

echo.
echo ========================================
echo   Servers Starting...
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:8501
echo.
echo Waiting a few seconds for servers to be ready...
timeout /t 8 /nobreak >nul

echo.
echo Opening browser...
start http://localhost:8501

echo.
echo ========================================
echo   IMPORTANT:
echo ========================================
echo.
echo 1. TWO windows opened (Backend and Frontend)
echo 2. KEEP BOTH WINDOWS OPEN while using the app
echo 3. If you close them, the servers stop
echo.
echo ========================================
echo.
echo Press any key to close this launcher window.
echo (Servers will keep running in their own windows)
pause >nul

