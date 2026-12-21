@echo off
setlocal
echo ============================================
echo   Protein Management - first time setup
echo   (run this once if you copied the folder to a new PC)
echo ============================================
cd /d "%~dp0"

rem --- check whether the bundled .venv still works on this PC ---
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -c "import sys" >nul 2>&1
  if errorlevel 1 (
    echo [1/3] Bundled .venv does not work on this PC, rebuilding it ...
    rmdir /s /q .venv
  )
)

if not exist ".venv\Scripts\python.exe" (
  echo [1/3] Creating Python virtual environment .venv ...
  python -m venv .venv
  if errorlevel 1 (
    echo.
    echo [ERROR] Python was not found.
    echo Please install Python 3.11+ from https://www.python.org/downloads/
    echo and tick "Add python.exe to PATH" during setup, then run this bat again.
    pause
    exit /b 1
  )
)

echo [2/3] Installing backend packages ...
".venv\Scripts\python.exe" -m pip install -r backend\requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

cd /d "%~dp0frontend"
echo [3/3] Installing frontend packages ...
if not exist "node_modules" call npm install --registry=https://registry.npmmirror.com

echo.
echo All done. Now double-click the one-click preview bat file.
pause