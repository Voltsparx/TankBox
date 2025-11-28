#!/bin/bash
# TankBox Client Launch Script
# Start the TankBox game client

cd "$(dirname "$0")"

echo "Starting TankBox Client..."
python3 client/tankbox_client.py

if [ $? -ne 0 ]; then
    echo "Error: Failed to start TankBox Client"
    echo "Make sure Python is installed and requirements are met"
fi
