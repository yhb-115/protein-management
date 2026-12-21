@echo off
setlocal
echo ============================================
echo   Protein Management - one click preview
echo ============================================
cd /d "%~dp0"

rem --- make sure the python env works on this PC (otherwise ask to run first time setup) ---
if not exist ".venv\Scripts\python.exe" (
  echo [1/3] Python env not found. Please double-click the first time setup bat first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -c "import fastapi, uvicorn" >nul 2>&1
if errorlevel 1 (
  echo [1/3] Python env is not ready on this PC.
  echo Please double-click the first time setup bat first, then run this again.
  pause
  exit /b 1
)

cd /d "%~dp0frontend"
if not exist "node_modules" (
  echo [1/3] Installing frontend packages, please wait...
  call npm install --registry=https://registry.npmmirror.com
)
echo [2/3] Building frontend...
call npm run build
if errorlevel 1 (
  echo Frontend build failed. Press any key to exit.
  pause
  exit /b 1
)
echo [3/3] Starting server: http://127.0.0.1:8000
echo Keep this window open. Press Ctrl+C to stop the server.
start "" "http://127.0.0.1:8000"
cd /d "%~dp0backend"
"%~dp0.venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000
pause