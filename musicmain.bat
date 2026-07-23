@echo off
REM Music Mania - Startup Script for Windows

echo.
echo 🎵 Starting Music Mania...
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed. Please install Python 3.8+
    pause
    exit /b 1
)

REM Check Node.js
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed. Please install Node.js
    pause
    exit /b 1
)

echo ✅ Python and Node.js detected
echo.

REM Run the Python startup script
python musicmain.py

pause
