@echo off
title AgriDetect - Starting Servers
color 0A
echo ========================================
echo   AgriDetect Application Launcher
echo ========================================
echo.

REM Check if venv exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv venv
    pause
    exit /b 1
)

echo [1/3] Activating virtual environment...
call venv\Scripts\activate.bat

echo [2/3] Starting Backend Server (port 8000)...
start "AgriDetect Backend" /min cmd /c "cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"

echo [3/3] Starting Frontend Server (port 8501)...
timeout /t 2 /nobreak >nul
start "AgriDetect Frontend" /min cmd /c "streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0"

echo.
echo ========================================
echo   Servers are starting...
echo ========================================
echo.
echo Waiting for servers to be ready...
timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo   OPEN YOUR BROWSER AND GO TO:
echo.
echo   http://localhost:8501
echo.
echo ========================================
echo.
echo Opening browser now...
timeout /t 1 /nobreak >nul
start http://localhost:8501

echo.
echo ========================================
echo   IMPORTANT:
echo ========================================
echo.
echo - Use: http://localhost:8501
echo - DO NOT use: 0.0.0.0:8501
echo.
echo - Backend API: http://localhost:8000
echo - API Docs: http://localhost:8000/docs
echo.
echo ========================================
echo.
echo Servers are running in minimized windows.
echo Close this window to keep servers running.
echo.
pause

