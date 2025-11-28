@echo off
REM TankBox Setup Script for Windows
REM This script sets up TankBox for the first time

echo.
echo ============================================
echo TankBox - Game Installation
echo Author: Voltsparx
echo ============================================
echo.

REM Check if Python is installed
python --version > nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please download Python 3.8+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo Python found:
python --version
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo Error: Failed to install dependencies
    echo Try running: pip install --upgrade pip
    pause
    exit /b 1
)

echo.
echo Verifying installation...
python test_install.py

if errorlevel 1 (
    echo.
    echo Warning: Installation verification failed
    echo Try running: python test_install.py
    pause
    exit /b 1
)

echo.
echo ============================================
echo Setup Complete!
echo ============================================
echo.
echo You can now run:
echo   launch_client.bat  - Single player game
echo   launch_server.bat  - Multiplayer server
echo.
echo For more information, read:
echo   README.md          - Full documentation
echo   QUICKSTART.md      - Quick start guide
echo   INSTALL.md         - Installation help
echo.
pause
