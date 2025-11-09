@echo off
REM AgriDetect - Launch Script for Windows
REM This script starts both the backend API and frontend Streamlit app

echo 🌾 Starting AgriDetect System...
echo.

REM Check if .env exists
if not exist .env (
    echo ⚠️  .env file not found. Creating from .env.example...
    copy .env.example .env
    echo 📝 Please update .env with your OpenWeather API key
)

REM Create necessary directories
if not exist uploads mkdir uploads
if not exist models mkdir models

REM Start backend in background
echo 🚀 Starting Backend API (FastAPI) on http://localhost:8000...
start "AgriDetect Backend" cmd /k "cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"

REM Wait for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend
echo 🚀 Starting Frontend (Streamlit) on http://localhost:8501...
streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0

pause

