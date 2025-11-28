#!/bin/bash
# TankBox Server Launch Script
# Start the TankBox game server

cd "$(dirname "$0")"

echo "Starting TankBox Server..."
python3 server/tankbox_server.py

if [ $? -ne 0 ]; then
    echo "Error: Failed to start TankBox Server"
    echo "Make sure Python is installed and requirements are met"
fi
