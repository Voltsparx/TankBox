# TankBox Installation Guide

## Quick Start (Windows)

### Step 1: Install Python
- Download Python 3.8+ from https://www.python.org/downloads/
- **IMPORTANT**: Check "Add Python to PATH" during installation

### Step 2: Install Dependencies
1. Open Command Prompt (cmd.exe)
2. Navigate to the TankBox folder:
   ```
   cd path\to\TankBox
   ```
3. Run the setup script:
   ```
   python setup.py
   ```
   Or manually install:
   ```
   pip install -r requirements.txt
   ```

### Step 3: Run the Game
- **Single Player**: Double-click `launch_client.bat`
- **Server**: Double-click `launch_server.bat`
- **Client**: Double-click `launch_client.bat`

## Quick Start (Linux/Mac)

### Step 1: Install Python
```bash
# Ubuntu/Debian
sudo apt-get install python3 python3-pip

# macOS (using Homebrew)
brew install python3
```

### Step 2: Install Dependencies
```bash
cd ~/Documents/Projects/Chat/TankBox
python3 setup.py
```

Or manually:
```bash
pip3 install -r requirements.txt
```

### Step 3: Run the Game
```bash
# Single Player
chmod +x launch_client.sh
./launch_client.sh

# Server
chmod +x launch_server.sh
./launch_server.sh
```

## Troubleshooting

### Python Not Found
- **Windows**: Reinstall Python and ensure "Add Python to PATH" is checked
- **Linux/Mac**: Use `python3` instead of `python`

### Pygame Import Error
```bash
# Reinstall pygame
pip install --upgrade pygame
```

### Permission Denied (Linux/Mac)
```bash
chmod +x launch_*.sh
```

### Cannot Connect to Server
1. Ensure server is running
2. Check firewall allows port 9999
3. Verify both machines are on same network
4. Use correct server IP address

### Game Runs Slowly
- Close other applications
- Reduce screen resolution in config.py
- Check GPU drivers are up to date

## Manual Installation

If you prefer to run without setup.py:

```bash
# Windows
pip install pygame numpy pybluez socket3 dataclasses-json

# Linux/Mac
pip3 install pygame numpy socket3 dataclasses-json
```

Then run directly:
```bash
# Windows
python client/tankbox_client.py

# Linux/Mac
python3 client/tankbox_client.py
```

## System Requirements

- **Python**: 3.8 or higher
- **RAM**: 512 MB minimum
- **GPU**: Any graphics card supporting OpenGL
- **Network**: For multiplayer (WiFi or Ethernet)

## File Structure After Installation

```
TankBox/
├── client/
│   ├── tankbox_client.py
│   ├── network_client.py
│   ├── renderer.py
│   └── __init__.py
├── server/
│   ├── tankbox_server.py
│   ├── network_server.py
│   └── __init__.py
├── assets/
│   ├── sprites/
│   └── sounds/
├── game_objects.py
├── game_state.py
├── ai_controller.py
├── config.py
├── utils.py
├── setup.py
├── requirements.txt
├── README.md
├── INSTALL.md (this file)
├── launch_client.bat
├── launch_server.bat
├── launch_client.sh
└── launch_server.sh
```

## Verifying Installation

After installation, verify everything works:

```bash
# Check Python version
python --version  # Should be 3.8+

# Check installed packages
pip list | grep pygame
pip list | grep numpy

# Or run import test
python -c "import pygame; import numpy; print('✓ All dependencies installed')"
```

## Getting Started

1. **Single Player**: Launch client and select "Single Player"
2. **Multiplayer**:
   - Start server on one computer with `launch_server.bat`
   - Start client on all computers with `launch_client.bat`
   - Enter server IP address when prompted

## Support

If you encounter issues:
1. Check this guide
2. Review README.md
3. Check config.py for settings
4. Contact: voltsparx@gmail.com

---

Enjoy TankBox!
