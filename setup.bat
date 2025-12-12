@echo off
chcp 65001 >nul
echo Audio Renamer - Environment Setup
echo ==================================

echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python not found, please install Python 3.6+
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version

echo.
echo Creating virtual environment...
if exist .venv (
    echo Virtual environment already exists, skipping creation
) else (
    python -m venv .venv
    if %errorlevel% neq 0 (
        echo Error: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully
)

echo.
echo Activating virtual environment...
call .venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo Error: Failed to activate virtual environment
    pause
    exit /b 1
)

echo.
echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Warning: Error occurred while installing dependencies
    echo Please check requirements.txt or run: pip install mutagen
)

echo.
echo ==================================
echo Virtual environment setup complete!
echo.
echo Usage:
echo 1. Run program: run.bat --help
echo 2. Preview rename: run.bat /path/to/music --dry-run
echo 3. Execute rename: run.bat /path/to/music
echo.
echo To manually activate virtual environment, run:
echo call .venv\Scripts\activate.bat
echo.
pause
@echo off
chcp 65001 >nul
echo Audio Renamer - Environment Setup
echo ==================================

echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python not found, please install Python 3.6+
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version

echo.
echo Creating virtual environment...
if exist .venv (
    echo Virtual environment already exists, skipping creation
) else (
    python -m venv .venv
    if %errorlevel% neq 0 (
        echo Error: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully
)

echo.
echo Activating virtual environment...
call .venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo Error: Failed to activate virtual environment
    pause
    exit /b 1
)

echo.
echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Warning: Error occurred while installing dependencies
    echo Please check requirements.txt or run: pip install mutagen
)

echo.
echo ==================================
echo Virtual environment setup complete!
echo.
echo Usage:
echo 1. Run program: run.bat --help
echo 2. Preview rename: run.bat /path/to/music --dry-run
echo 3. Execute rename: run.bat /path/to/music
echo.
echo To manually activate virtual environment, run:
echo call .venv\Scripts\activate.bat
echo.
pause