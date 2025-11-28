# TankBox - Documentation Index

Welcome to TankBox! This is your central hub for all documentation and resources.

## 🎮 Quick Links

### Getting Started (First Time Users)
1. **[QUICKSTART.md](QUICKSTART.md)** - Quick start guide (5 min read)
   - What is TankBox?
   - How to play
   - Game controls
   - First-time setup

2. **[INSTALL.md](INSTALL.md)** - Installation guide
   - Step-by-step setup for Windows/Linux/Mac
   - Troubleshooting installation issues
   - System requirements

3. **[README.md](README.md)** - Full user guide
   - Complete feature list
   - Game mechanics
   - Configuration basics
   - FAQ section

### Configuration & Customization
- **[CONFIG_GUIDE.md](CONFIG_GUIDE.md)** - Detailed configuration options
  - All settings explained
  - Example configurations
  - Performance tuning
  - Difficulty adjustment

### Advanced Topics
- **[EXAMPLES_AND_EXTENSIONS.md](EXAMPLES_AND_EXTENSIONS.md)** - Code examples
  - Running different game modes
  - Customization examples
  - Python code snippets
  - How to extend the game

- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Technical overview
  - Complete feature list
  - Project structure
  - Technical specifications
  - Code statistics

### Reference
- **[CHANGELOG.md](CHANGELOG.md)** - Version history
  - v1.0.0 features
  - Future roadmap
  - Bug fixes
  - Known limitations

---

## 📁 File Structure

```
TankBox/
├── 📖 Documentation Files
│   ├── README.md                    ← Full documentation
│   ├── QUICKSTART.md                ← Quick reference
│   ├── INSTALL.md                   ← Installation guide
│   ├── CONFIG_GUIDE.md              ← Configuration guide
│   ├── EXAMPLES_AND_EXTENSIONS.md   ← Code examples
│   ├── PROJECT_SUMMARY.md           ← Technical overview
│   ├── CHANGELOG.md                 ← Version history
│   └── INDEX.md                     ← This file
│
├── 🎮 Launch Scripts
│   ├── launch_client.bat            ← Windows client
│   ├── launch_server.bat            ← Windows server
│   ├── launch_client.sh             ← Linux/Mac client
│   └── launch_server.sh             ← Linux/Mac server
│
├── ⚙️ Setup & Testing
│   ├── setup.py                     ← Automated setup
│   ├── test_install.py              ← Verify installation
│   ├── requirements.txt             ← Dependencies
│   └── config.py                    ← Game configuration
│
├── 🎯 Core Game Code
│   ├── game_objects.py              ← Tank, Bullet, Map classes
│   ├── game_state.py                ← Game state management
│   ├── ai_controller.py             ← AI for single player
│   └── utils.py                     ← Utility functions
│
├── 🖥️ Client Code (in client/)
│   ├── tankbox_client.py            ← Main client application
│   ├── network_client.py            ← Network communication
│   ├── renderer.py                  ← Pygame graphics
│   └── __init__.py
│
├── 🖧 Server Code (in server/)
│   ├── tankbox_server.py            ← Server launcher
│   ├── network_server.py            ← Server logic
│   └── __init__.py
│
└── 📦 Assets (in assets/)
    ├── sprites/                     ← Game sprites (empty)
    └── sounds/                      ← Sound files (empty)
```

---

## 🚀 Quick Start (1 Minute)

### Windows
```cmd
cd TankBox
python setup.py
python client/tankbox_client.py
```

### Linux/Mac
```bash
cd TankBox
python3 setup.py
python3 client/tankbox_client.py
```

Then select Single Player and start playing!

---

## 📚 Documentation Guide

### I want to...

#### Play the Game
→ **[QUICKSTART.md](QUICKSTART.md)**
- How to start playing immediately
- Game controls
- Game modes explained

#### Install TankBox
→ **[INSTALL.md](INSTALL.md)**
- Platform-specific installation
- Troubleshooting
- System requirements

#### Configure the Game
→ **[CONFIG_GUIDE.md](CONFIG_GUIDE.md)**
- Change tank speed
- Adjust difficulty
- Customize colors
- Performance tuning

#### Understand the Code
→ **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)**
- Architecture overview
- Class structure
- File organization
- Technical specs

#### Write Code Extensions
→ **[EXAMPLES_AND_EXTENSIONS.md](EXAMPLES_AND_EXTENSIONS.md)**
- Code examples
- How to add features
- API documentation
- Extension patterns

#### Learn Full Details
→ **[README.md](README.md)**
- Complete feature reference
- Detailed mechanics
- Troubleshooting
- FAQ

#### Track Changes
→ **[CHANGELOG.md](CHANGELOG.md)**
- What's new in v1.0.0
- Planned features
- Known issues

---

## 🎮 Game Modes

### Single Player
- Play against 1-5 AI opponents
- 3 difficulty levels (Easy, Medium, Hard)
- Single player only

**How to play:**
1. Launch: `python client/tankbox_client.py`
2. Select: "3. Single Player"
3. Choose number of AI opponents
4. Select difficulty level
5. Start playing!

### Multiplayer WiFi LAN
- 2-6 human players
- Play on local network
- Server + Client model

**Server setup:**
```
python server/tankbox_server.py
→ Select "1. WiFi LAN"
→ Enter number of players
→ Select difficulty
```

**Client setup (on each player's computer):**
```
python client/tankbox_client.py
→ Select "1. Multiplayer - WiFi LAN"
→ Enter server IP address
```

### Multiplayer Bluetooth (Framework Ready)
- Intended for mobile devices
- Framework implemented
- Full implementation planned for v2.0

---

## 🎮 Game Mechanics

### Objective
Be the last tank standing! Destroy all enemy tanks.

### Controls
| Key | Action |
|-----|--------|
| ↑/W | Forward |
| ↓/S | Backward |
| ←/A | Rotate left |
| →/D | Rotate right |
| SPACE | Fire |
| ESC | Menu |

### Tank Combat
- **Movement**: Forward/backward in facing direction
- **Rotation**: Independent 360° turning
- **Firing**: Direct projectiles dealing 1 damage
- **Health**: 5 hit points per tank
- **Scoring**: +10 points per successful hit

### Map Features
- **Size**: 1600x900 pixels
- **Obstacles**: Random walls for cover
- **Spawn Points**: 6 unique starting locations
- **Boundaries**: Map edges with walls

---

## ⚙️ System Requirements

### Minimum
- Python 3.8+
- 512 MB RAM
- 100 MB disk space
- Any graphics card

### Recommended
- Python 3.9+
- 1 GB RAM
- 500 MB disk space
- Modern graphics card
- Stable internet (for multiplayer)

### Supported Platforms
- ✓ Windows 7, 8, 10, 11
- ✓ Ubuntu 18.04+
- ✓ Debian, Fedora, CentOS
- ✓ macOS 10.12+

---

## 🔧 Common Tasks

### Task: Change Tank Speed
1. Open `config.py`
2. Find: `TANK_SPEED = 3`
3. Change to desired value (e.g., `5` for faster)
4. Save and restart game

See **[CONFIG_GUIDE.md](CONFIG_GUIDE.md)** for more options.

### Task: Host a Network Game
1. Start server: `python server/tankbox_server.py`
2. Select "1. WiFi LAN"
3. Enter number of players
4. Clients connect to your IP address

See **[QUICKSTART.md](QUICKSTART.md)** for details.

### Task: Add Game Features
1. Read **[EXAMPLES_AND_EXTENSIONS.md](EXAMPLES_AND_EXTENSIONS.md)**
2. Follow code examples
3. Modify relevant files
4. Test with `python test_install.py`

### Task: Fix Installation Issues
1. Run: `python test_install.py`
2. Check error messages
3. See **[INSTALL.md](INSTALL.md)** troubleshooting
4. Reinstall dependencies if needed

---

## 💡 Tips & Tricks

### Gameplay Tips
- Use obstacles for cover
- Circle strafe (move while rotating) for harder targets
- Lead your shots ahead of moving enemies
- Watch health bars (green under tanks)
- In team games, coordinate with teammates

### Performance Tips
- Close other applications
- Lower screen resolution in config.py
- Reduce FPS slightly if needed
- Update graphics drivers

### Network Tips
- Use wired internet for best connection
- Check firewall allows port 9999
- Get correct server IP with `ipconfig` (Windows) or `ifconfig` (Linux)
- Test with 2-3 players first

### Customization Tips
- Start with small changes to config.py
- Make notes of original values
- Test after each change
- Use example configurations from CONFIG_GUIDE.md

---

## 🐛 Troubleshooting

### Problem: Game won't start
→ Run `python test_install.py` and check output

### Problem: Python not found
→ See **[INSTALL.md](INSTALL.md)** Python installation section

### Problem: Cannot connect to server
→ See **[INSTALL.md](INSTALL.md)** Network troubleshooting section

### Problem: Game runs slowly
→ See **[CONFIG_GUIDE.md](CONFIG_GUIDE.md)** Performance section

### Problem: Not sure how to use a feature
→ Check **[README.md](README.md)** or **[QUICKSTART.md](QUICKSTART.md)**

---

## 📞 Support & Contact

### Getting Help
1. Check relevant documentation page above
2. Review **[README.md](README.md)** FAQ section
3. Check **[INSTALL.md](INSTALL.md)** troubleshooting
4. Run `python test_install.py` to diagnose issues

### Reporting Issues
1. Note exact error message
2. Include steps to reproduce
3. State your platform (Windows/Linux/Mac)
4. Provide Python version (`python --version`)
5. Email: **voltsparx@gmail.com**

### Suggestions & Feedback
- Feature requests welcome
- Gameplay feedback appreciated
- Code improvements accepted
- Email: **voltsparx@gmail.com**

---

## 📋 Version Information

- **Game**: TankBox
- **Version**: 1.0.0
- **Author**: Voltsparx
- **Contact**: voltsparx@gmail.com
- **Status**: Production Ready

---

## 📚 Additional Resources

### Inside This Project
- Game code in `game_objects.py` and `game_state.py`
- Client code in `client/` directory
- Server code in `server/` directory
- Configuration in `config.py`
- Tests in `test_install.py`

### External Resources
- Pygame: https://www.pygame.org/
- Python: https://www.python.org/
- Networking: https://docs.python.org/3/library/socket.html

---

## 🎯 Learning Path

### Beginner (Just want to play)
1. Read **[QUICKSTART.md](QUICKSTART.md)** (5 min)
2. Run setup and launch game
3. Play!

### Intermediate (Want to customize)
1. Read **[README.md](README.md)** (20 min)
2. Read **[CONFIG_GUIDE.md](CONFIG_GUIDE.md)** (15 min)
3. Modify config.py
4. Play with custom settings

### Advanced (Want to extend)
1. Read **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** (30 min)
2. Read **[EXAMPLES_AND_EXTENSIONS.md](EXAMPLES_AND_EXTENSIONS.md)** (30 min)
3. Study code in game_objects.py, game_state.py
4. Write extensions and mods

---

## ✅ Checklist: First Time Setup

- [ ] Python 3.8+ installed
- [ ] Python added to PATH
- [ ] TankBox downloaded
- [ ] dependencies installed (`python setup.py`)
- [ ] Installation verified (`python test_install.py`)
- [ ] Game launched (`python client/tankbox_client.py`)
- [ ] Single player game completed
- [ ] Difficulty levels tested
- [ ] Ready to play multiplayer!

---

## 🎉 You're All Set!

Everything is ready to play. Choose your starting point:

**Want to play now?**
→ [QUICKSTART.md](QUICKSTART.md)

**Need help installing?**
→ [INSTALL.md](INSTALL.md)

**Want to customize?**
→ [CONFIG_GUIDE.md](CONFIG_GUIDE.md)

**Ready to code?**
→ [EXAMPLES_AND_EXTENSIONS.md](EXAMPLES_AND_EXTENSIONS.md)

**Want full details?**
→ [README.md](README.md)

---

**Welcome to TankBox! Enjoy the game! 🎮**

For questions: voltsparx@gmail.com
