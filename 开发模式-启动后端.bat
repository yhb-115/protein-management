@echo off
echo Starting backend (dev mode, auto-reload): http://127.0.0.1:8000/docs
cd /d "%~dp0backend"
"%~dp0.venv\Scripts\python.exe" -m uvicorn app.main:app --reload
pause