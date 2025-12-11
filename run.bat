@echo off
chcp 65001 >nul
echo Audio Renamer Tool
echo ==================

REM Check if virtual environment exists
if not exist .venv (
    echo Error: Virtual environment does not exist, please run setup.bat first
    pause
    exit /b 1
)

REM Check if Python script exists
if not exist audio_renamer.py (
    echo Error: audio_renamer.py file not found
    pause
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo Error: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Run program
echo Executing: python audio_renamer.py %*
echo.
python audio_renamer.py %*

echo.
echo Program execution completed