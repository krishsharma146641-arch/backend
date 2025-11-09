@echo off
title AgriDetect Backend Server
color 0B
echo ========================================
echo   Starting AgriDetect Backend Server
echo ========================================
echo.
echo Backend API will run on: http://localhost:8000
echo API Docs will be at: http://localhost:8000/docs
echo.
echo Keep this window open while using the application.
echo.
echo ========================================
echo.

cd /d "%~dp0"
call venv\Scripts\activate.bat
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000

pause

