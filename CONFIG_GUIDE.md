# TankBox Configuration Guide

This guide explains all the configuration options in `config.py`.

## Table of Contents
1. [Game Information](#game-information)
2. [Screen Settings](#screen-settings)
3. [Game Objects](#game-objects)
4. [Game Modes](#game-modes)
5. [Network Settings](#network-settings)
6. [Colors](#colors)

---

## Game Information

```python
GAME_NAME = "TankBox"
AUTHOR = "Voltsparx"
CONTACT = "voltsparx@gmail.com"
VERSION = "1.0.0"
```

Basic information displayed in menus and windows.

---

## Screen Settings

```python
SCREEN_WIDTH = 1600      # Window width in pixels
SCREEN_HEIGHT = 900      # Window height in pixels
FPS = 60                 # Target frames per second
TILE_SIZE = 40          # Size of map tiles in pixels
```

### Adjusting Performance
- **Lower SCREEN_WIDTH/HEIGHT** if game runs slowly
- **Increase FPS** for smoother gameplay (may use more CPU)
- **TILE_SIZE** affects obstacle sizes (not recommended to change)

### Example Resolutions
- **1920x1080** - High quality (requires good GPU)
- **1600x900** - Default (recommended)
- **1280x720** - Lower quality (faster on old computers)

---

## Map Settings

```python
MAP_WIDTH = 40      # Map width in tiles (1600 pixels)
MAP_HEIGHT = 22     # Map height in tiles (880 pixels)
```

The map is 1600x880 pixels total, supporting 6 players comfortably.

**Note**: Changing these values requires adjusting SCREEN_WIDTH/HEIGHT proportionally.

---

## Tank Settings

```python
TANK_SIZE = 32              # Tank diameter in pixels
TANK_HEALTH = 5             # Hit points per tank
TANK_SPEED = 3              # Pixels per frame
TANK_ROTATION_SPEED = 5     # Degrees per frame
TANK_FIRE_COOLDOWN = 10     # Frames between shots
```

### Adjusting Difficulty
- **Increase TANK_SPEED** for faster gameplay
- **Decrease TANK_FIRE_COOLDOWN** for more rapid fire (minimum ~5)
- **Increase TANK_HEALTH** for longer games
- **Increase TANK_ROTATION_SPEED** for tighter controls

### Example Difficulty Presets

**Easy Gameplay** (High health, slow firing)
```python
TANK_HEALTH = 8
TANK_FIRE_COOLDOWN = 20
TANK_SPEED = 2
```

**Hard Gameplay** (Low health, fast firing)
```python
TANK_HEALTH = 3
TANK_FIRE_COOLDOWN = 5
TANK_SPEED = 4
```

---

## Bullet Settings

```python
BULLET_SPEED = 7           # Pixels per frame
BULLET_SIZE = 8            # Diameter in pixels
BULLET_LIFETIME = 300      # Frames before disappearing
```

### Adjusting Combat
- **Increase BULLET_SPEED** for faster bullets
- **Increase BULLET_LIFETIME** for longer range
- Longer lifetime and higher speed = more powerful

---

## Game Modes

```python
GAME_MODE_SINGLE_PLAYER = "single_player"
GAME_MODE_BLUETOOTH = "bluetooth"
GAME_MODE_WIFI_LAN = "wifi_lan"

MIN_PLAYERS = 2
MAX_PLAYERS = 6
```

### Player Count Options
- Single Player: 1 human + 1-5 AI
- Multiplayer: 2-6 human players

---

## Single Player Settings

```python
DIFFICULTY_EASY = "easy"
DIFFICULTY_MEDIUM = "medium"
DIFFICULTY_HARD = "hard"
DIFFICULTIES = [DIFFICULTY_EASY, DIFFICULTY_MEDIUM, DIFFICULTY_HARD]
```

Available difficulty levels for single player mode.

---

## Network Settings

```python
SERVER_HOST = "0.0.0.0"    # Listen on all interfaces
SERVER_PORT = 9999         # Port to connect on
BLUETOOTH_PORT = 3         # Bluetooth channel
NETWORK_UPDATE_RATE = 60   # Hz (updates per second)
```

### Customizing Network

**Change server port** (if 9999 is in use):
```python
SERVER_PORT = 5555  # Any port 1024-65535
```

**Firewall Configuration**:
- Ensure PORT is open in firewall
- Allow both TCP/UDP if applicable

---

## Colors

```python
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_RED = (255, 0, 0)
COLOR_BLUE = (0, 0, 255)
COLOR_GREEN = (0, 255, 0)
COLOR_YELLOW = (255, 255, 0)
COLOR_CYAN = (0, 255, 255)
COLOR_MAGENTA = (255, 0, 255)
COLOR_GRAY = (128, 128, 128)
COLOR_DARK_GRAY = (64, 64, 64)

PLAYER_COLORS = [
    COLOR_RED, 
    COLOR_BLUE, 
    COLOR_GREEN, 
    COLOR_YELLOW, 
    COLOR_CYAN, 
    COLOR_MAGENTA
]
```

### Customizing Colors

Edit colors as RGB tuples (0-255 each):
```python
COLOR_PURPLE = (128, 0, 128)
COLOR_ORANGE = (255, 165, 0)
```

Add to PLAYER_COLORS:
```python
PLAYER_COLORS = [
    COLOR_RED,
    COLOR_BLUE,
    COLOR_GREEN,
    COLOR_YELLOW,
    COLOR_CYAN,
    COLOR_MAGENTA,
    COLOR_PURPLE,
    COLOR_ORANGE
]
```

---

## Advanced Configuration Examples

### Fast-Paced Game
```python
TANK_SPEED = 4
TANK_FIRE_COOLDOWN = 5
BULLET_SPEED = 10
BULLET_LIFETIME = 250
```

### Slow Strategic Game
```python
TANK_SPEED = 1
TANK_FIRE_COOLDOWN = 30
BULLET_SPEED = 3
BULLET_LIFETIME = 400
```

### Deathmatch (Respawning would need code changes)
```python
TANK_HEALTH = 2
TANK_FIRE_COOLDOWN = 8
BULLET_SPEED = 8
```

### Tournament (High health, careful play)
```python
TANK_HEALTH = 10
TANK_FIRE_COOLDOWN = 15
TANK_SPEED = 2
```

---

## Troubleshooting Configuration

**Game too slow?**
- Decrease FPS slightly (not below 30)
- Decrease SCREEN_WIDTH/HEIGHT
- Increase BULLET_LIFETIME (fewer bullets on screen)

**Game too hard?**
- Increase TANK_HEALTH
- Increase TANK_SPEED
- Decrease TANK_FIRE_COOLDOWN (easier to kill enemies)

**Network issues?**
- Try different SERVER_PORT (1024-65535)
- Check firewall allows the port
- Use local IP address, not localhost

**AI too easy?**
- Use DIFFICULTY_HARD in single player
- Or modify AIController behavior in code

**Graphics issues?**
- Try fullscreen (requires code change)
- Lower SCREEN_WIDTH/HEIGHT
- Update GPU drivers

---

## Resetting to Defaults

If you mess up config.py, reset to defaults:

1. Delete config.py
2. Copy from README.md or reinstall project
3. Or manually reset values shown in this guide

---

## Contact

For configuration help: voltsparx@gmail.com

---

**Happy gaming! 🎮**
