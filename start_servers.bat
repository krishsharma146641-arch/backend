@echo off
echo Starting AgriDetect Servers...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start backend in new window
echo Starting Backend API on http://localhost:8000...
start "AgriDetect Backend" cmd /k "cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"

REM Wait for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in new window
echo Starting Frontend UI on http://localhost:8501...
start "AgriDetect Frontend" cmd /k "streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0"

REM Wait a bit more
timeout /t 5 /nobreak >nul

REM Open browser
echo Opening browser...
timeout /t 2 /nobreak >nul
start http://localhost:8501

echo.
echo Servers are starting in separate windows.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:8501
echo.
echo Press any key to exit this window (servers will continue running)...
pause >nul

