@echo off
echo Opening AgriDetect Application...
start http://localhost:8501
echo.
echo If the page doesn't load, make sure servers are running:
echo   Backend: http://localhost:8000
echo   Frontend: http://localhost:8501
echo.
echo Run start_servers.bat if servers are not running.
pause

