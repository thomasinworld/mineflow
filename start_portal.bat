@echo off
REM MineFlow Portal Start Script

echo ======================================
echo   MineFlow - GPU Mining Portal
echo ======================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/update requirements
echo Installing dependencies...
pip install -r requirements.txt --quiet

REM Run migrations
echo Running database migrations...
python manage.py migrate --noinput

REM Check if .env exists
if not exist ".env" (
    echo.
    echo WARNING: .env file not found!
    echo Creating .env from example...
    copy env.example .env
    echo.
    echo Please edit .env and add your YEC dev wallet address
    echo.
    pause
)

REM Start server
echo.
echo Starting MineFlow portal...
echo Visit: http://127.0.0.1:8000
echo.
python manage.py runserver
pause

