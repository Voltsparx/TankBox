@echo off
REM TankBox Server Launch Script
REM Start the TankBox game server

cd /d "%~dp0"

echo Starting TankBox Server...
python server/tankbox_server.py

if errorlevel 1 (
    echo Error: Failed to start TankBox Server
    echo Make sure Python is installed and requirements are met
    pause
)
