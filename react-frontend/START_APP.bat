@echo off
echo Starting AgroVision React Dashboard...
cd /d %~dp0
call npm install
call npm run dev
pause

