# TankBox Game

A feature-rich multiplayer tank game inspired by classic Tank Battle games.

**Game Name:** TankBox  
**Author:** Voltsparx  
**Contact:** voltsparx@gmail.com  
**Version:** 1.0.0

## Features

### Game Modes
1. **Single Player** - Play against AI tanks with 3 difficulty levels (Easy, Medium, Hard)
2. **Multiplayer WiFi LAN** - Up to 6 players on local network
3. **Multiplayer Bluetooth** - Bluetooth connectivity for mobile devices (framework ready)

### Gameplay Features
- **Large Game Area** - 1600x900 pixel map that supports 6 simultaneous players
- **Tank Health** - Each tank has 5 hit points
- **Dynamic Obstacles** - Procedurally generated obstacles for varied gameplay
- **Score Tracking** - Real-time score updates
- **AI Opponents** - Intelligent AI with difficulty scaling
- **Smooth Controls** - WASD or Arrow keys for movement and rotation
- **Fast-Paced Combat** - Bullets, collisions, and tank mechanics

### Player Count
- Minimum: 2 players
- Maximum: 6 players

### Difficulty Levels
- **Easy** - Slower reaction time, less accurate AI
- **Medium** - Balanced difficulty
- **Hard** - Fast reactions, highly accurate AI

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup

1. Navigate to the TankBox directory:
```bash
cd TankBox
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Game

### Single Player Mode
```bash
python client/tankbox_client.py
```

Then select:
1. Single Player mode
2. Number of players (2-6)
3. Difficulty level (Easy, Medium, Hard)

### Multiplayer LAN Mode (Server)
```bash
python server/tankbox_server.py
```

Then select:
1. WiFi LAN mode
2. Number of players
3. Difficulty level

### Multiplayer LAN Mode (Client)
```bash
python client/tankbox_client.py
```

Then select:
1. Multiplayer - WiFi LAN
2. Number of players
3. Connect to server

## Controls

### Keyboard Controls
- **Arrow Keys / WASD** - Move tank
  - Up/W - Move forward
  - Down/S - Move backward
  - Left/A - Rotate left
  - Right/D - Rotate right
- **Space** - Fire bullets
- **ESC** - Return to menu
- **Q** - Quit from main menu

## Game Mechanics

### Combat
- Tanks move in the direction they're facing
- Rotation is independent of movement
- Bullets travel in a straight line until they leave the map
- Hitting an enemy tank with a bullet deals 1 damage
- Each tank has 5 health points
- Last tank standing wins

### Scoring
- +10 points per successful hit on enemy tank
- Final score based on total hits

### Map
- Procedurally generated obstacles
- Boundaries with walls
- Spawn points for all players
- Collision detection with obstacles and tanks

## Project Structure

```
TankBox/
├── client/
│   ├── tankbox_client.py      # Main client application
│   ├── network_client.py      # Network communication
│   ├── renderer.py            # Pygame rendering
│   └── __init__.py
├── server/
│   ├── tankbox_server.py      # Main server application
│   ├── network_server.py      # Server logic
│   └── __init__.py
├── game_objects.py            # Tank, Bullet, Map classes
├── game_state.py              # Game state management
├── ai_controller.py           # AI tank controller
├── config.py                  # Game configuration
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Configuration

Edit `config.py` to customize:
- Screen resolution
- Map size
- Tank speed and health
- Bullet properties
- Network settings
- Colors and UI

## Dependencies

- **pygame** - Graphics and input handling
- **numpy** - Mathematical operations
- **pybluez** - Bluetooth support (framework)
- **dataclasses-json** - JSON serialization

## Technical Details

### Networking Protocol
- JSON-based message format
- TCP sockets for WiFi LAN
- Message framing with length prefix

### Game Loop
- 60 FPS target
- Separate network update rate
- Server-side game state with client prediction

### AI System
- Behavior tree-like decision making
- Difficulty-based accuracy and reaction time
- Target detection and engagement

## Future Enhancements

- [ ] Actual Bluetooth implementation
- [ ] Power-ups and special weapons
- [ ] More tank abilities
- [ ] Game statistics and leaderboards
- [ ] Replay system
- [ ] Custom map editor
- [ ] Tank customization
- [ ] Sound effects and music
- [ ] Network lag compensation
- [ ] Chat system for multiplayer

## Troubleshooting

### Cannot connect to server
- Ensure server is running on correct host/port
- Check firewall settings
- Verify network connectivity

### Game runs slowly
- Check GPU usage
- Lower screen resolution in config.py
- Close other applications

### Pygame import error
- Reinstall pygame: `pip install --upgrade pygame`
- Check Python version compatibility

## License

This project is provided as-is for personal and educational use.

## Support

For issues, questions, or suggestions, contact: voltsparx@gmail.com

---

Enjoy TankBox!
