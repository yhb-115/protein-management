@echo off
echo Starting frontend (dev mode): http://localhost:5173
cd /d "%~dp0frontend"
if not exist "node_modules" call npm install --registry=https://registry.npmmirror.com
call npm run dev
pause