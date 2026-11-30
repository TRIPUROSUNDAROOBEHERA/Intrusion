@echo off
cd /d "%~dp0"
echo Activating virtual environment...
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

echo Checking available port...
netstat -ano | findstr :8000 | findstr LISTENING >nul
if %ERRORLEVEL% EQU 0 (
    echo Port 8000 is in use. Starting Intrusion Detection System on http://127.0.0.1:8002 ...
    python manage.py runserver 127.0.0.1:8002
) else (
    echo Starting Intrusion Detection System on http://127.0.0.1:8000 ...
    python manage.py runserver 127.0.0.1:8000
)
pause