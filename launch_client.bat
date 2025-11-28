@echo off
REM TankBox Client Launch Script
REM Start the TankBox game client

cd /d "%~dp0"

echo Starting TankBox Client...
python client/tankbox_client.py

if errorlevel 1 (
    echo Error: Failed to start TankBox Client
    echo Make sure Python is installed and requirements are met
    pause
)
