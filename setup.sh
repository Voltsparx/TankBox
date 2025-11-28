#!/bin/bash
# TankBox Setup Script for Linux/Mac
# This script sets up TankBox for the first time

echo ""
echo "============================================"
echo "TankBox - Game Installation"
echo "Author: Voltsparx"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ using your package manager"
    echo "Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "macOS: brew install python3"
    exit 1
fi

echo "Python found:"
python3 --version
echo ""

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "Error: Failed to install dependencies"
    echo "Try running: pip3 install --upgrade pip"
    exit 1
fi

echo ""
echo "Verifying installation..."
python3 test_install.py

if [ $? -ne 0 ]; then
    echo ""
    echo "Warning: Installation verification failed"
    echo "Try running: python3 test_install.py"
    exit 1
fi

echo ""
echo "============================================"
echo "Setup Complete!"
echo "============================================"
echo ""
echo "You can now run:"
echo "  ./launch_client.sh - Single player game"
echo "  ./launch_server.sh - Multiplayer server"
echo ""
echo "Make launch scripts executable first:"
echo "  chmod +x launch_*.sh"
echo ""
echo "For more information, read:"
echo "  README.md          - Full documentation"
echo "  QUICKSTART.md      - Quick start guide"
echo "  INSTALL.md         - Installation help"
echo ""
