# TankBox - Examples and Extensions

This document provides examples and guidance for extending TankBox.

## Table of Contents
1. [Running the Game](#running-the-game)
2. [Game Customization](#game-customization)
3. [Code Examples](#code-examples)
4. [Extending Features](#extending-features)

---

## Running the Game

### Example 1: Single Player Game

**Windows:**
```batch
python client/tankbox_client.py
```

**Steps:**
1. Select "3. Single Player"
2. Select "2. 3 Players" (1 human + 2 AI)
3. Select "2. Medium" difficulty
4. Start playing!

### Example 2: Local Network Game

**On Server Computer:**
```
python server/tankbox_server.py
```
- Select "1. WiFi LAN"
- Select "3. 4 Players"
- Select "2. Medium"
- Wait for clients to connect

**On Each Client Computer:**
```
python client/tankbox_client.py
```
- Select "1. Multiplayer - WiFi LAN"
- Select "3. 4 Players"
- Enter server IP (e.g., 192.168.1.100)
- Connect and play!

---

## Game Customization

### Example 1: Tweak Tank Speed

Edit `config.py`:

```python
# Original
TANK_SPEED = 3

# Change to faster tanks
TANK_SPEED = 5
```

### Example 2: Increase Fire Rate

Edit `config.py`:

```python
# Original - 10 frames between shots
TANK_FIRE_COOLDOWN = 10

# Change to rapid fire
TANK_FIRE_COOLDOWN = 3
```

### Example 3: More Health (Longer Games)

Edit `config.py`:

```python
# Original
TANK_HEALTH = 5

# Make tanks tougher
TANK_HEALTH = 10
```

### Example 4: Change Player Colors

Edit `config.py`:

```python
# Add custom colors
COLOR_PINK = (255, 192, 203)
COLOR_BROWN = (165, 42, 42)

# Update player colors list
PLAYER_COLORS = [
    COLOR_RED,
    COLOR_BLUE,
    COLOR_GREEN,
    COLOR_YELLOW,
    COLOR_PINK,
    COLOR_BROWN,
]
```

### Example 5: Lower Resolution for Speed

Edit `config.py`:

```python
# Original
SCREEN_WIDTH = 1600
SCREEN_HEIGHT = 900

# Change to lower resolution
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
```

---

## Code Examples

### Example 1: Create a Tank Programmatically

```python
from game_objects import Tank
from config import PLAYER_COLORS

# Create a tank
tank = Tank(tank_id=1, x=100, y=100, color_index=0)

# Modify tank
tank.move_forward()
tank.rotate_clockwise(45)
tank.take_damage(1)

# Get tank information
print(f"Tank ID: {tank.id}")
print(f"Position: ({tank.position.x}, {tank.position.y})")
print(f"Health: {tank.health}")
print(f"Color: {PLAYER_COLORS[tank.color_index]}")
```

### Example 2: Create and Update Game State

```python
from game_state import GameState
from config import GAME_MODE_SINGLE_PLAYER, DIFFICULTY_MEDIUM

# Create game with 4 players
game = GameState(4, GAME_MODE_SINGLE_PLAYER, DIFFICULTY_MEDIUM)

# Move tank 0
game.move_tank_forward(0)
game.rotate_tank_clockwise(0)

# Fire bullet from tank 0
game.add_bullet(0)

# Update game state (called every frame)
game.update()

# Check game status
print(f"Frame: {game.frame_count}")
print(f"Alive players: {game.alive_players}")
print(f"Game over: {game.game_over}")

# Get scores
scores = game.scores
print(f"Scores: {scores}")
```

### Example 3: Create AI Controller

```python
from ai_controller import AIController
from game_objects import Tank
from config import DIFFICULTY_HARD

# Create tank
tank = Tank(1, 100, 100)

# Create AI controller with hard difficulty
ai = AIController(tank, DIFFICULTY_HARD)

# In your game loop:
all_tanks = {tank.id: tank}  # Dictionary of all tanks
game_map = game.game_map     # Game map object

# Update AI each frame
ai.update(all_tanks, game_map)
action = ai.get_action()

if action == 'forward':
    tank.move_forward()
elif action == 'fire':
    tank.fire()
```

### Example 4: Network Client Connection

```python
from client.network_client import NetworkClient
import time

# Create client
client = NetworkClient(host="192.168.1.100", port=9999)

# Connect to server
if client.connect():
    print("Connected!")
    
    # Send commands
    client.send_move_forward()
    time.sleep(0.1)
    client.send_rotate_clockwise()
    time.sleep(0.1)
    client.send_fire()
    
    # Get game state
    state = client.get_game_state()
    if state:
        print(f"Scores: {state.get('scores')}")
    
    # Disconnect
    client.disconnect()
else:
    print("Failed to connect!")
```

### Example 5: Custom Game Loop

```python
import pygame
from game_state import GameState
from client.renderer import GameRenderer
from config import *

# Setup
pygame.init()
game = GameState(2, GAME_MODE_SINGLE_PLAYER, DIFFICULTY_MEDIUM)
renderer = GameRenderer()
renderer.initialize()

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Get input
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        game.move_tank_forward(0)
    if keys[pygame.K_SPACE]:
        game.add_bullet(0)
    
    # Update game
    game.update()
    
    # Render
    game_state = game.get_game_state()
    renderer.render_game(
        game_state,
        game.game_map.get_obstacles()
    )
    
    # Frame rate
    clock.tick(FPS)

pygame.quit()
```

---

## Extending Features

### Adding Power-ups

Create a new file `powerups.py`:

```python
from enum import Enum
from config import *

class PowerUpType(Enum):
    HEALTH = 1
    RAPID_FIRE = 2
    SPEED = 3

class PowerUp:
    def __init__(self, x, y, power_type):
        self.x = x
        self.y = y
        self.type = power_type
        self.active = True
    
    def apply_to_tank(self, tank):
        if self.type == PowerUpType.HEALTH:
            tank.heal(2)
        elif self.type == PowerUpType.RAPID_FIRE:
            # Reduce fire cooldown temporarily
            pass
        elif self.type == PowerUpType.SPEED:
            # Increase speed temporarily
            pass
```

### Adding Sound Effects

Extend `config.py`:

```python
ENABLE_SOUND = True
VOLUME = 0.7

SOUND_FIRE = "assets/sounds/fire.wav"
SOUND_EXPLOSION = "assets/sounds/explosion.wav"
SOUND_HIT = "assets/sounds/hit.wav"
```

Extend `renderer.py`:

```python
import pygame.mixer

class GameRenderer:
    def __init__(self):
        # ... existing code ...
        self.sounds = {}
    
    def load_sounds(self):
        self.sounds['fire'] = pygame.mixer.Sound(SOUND_FIRE)
        self.sounds['explosion'] = pygame.mixer.Sound(SOUND_EXPLOSION)
    
    def play_sound(self, sound_name):
        if ENABLE_SOUND and sound_name in self.sounds:
            self.sounds[sound_name].play()
```

### Adding Game Statistics

Create `game_stats.py`:

```python
class GameStatistics:
    def __init__(self):
        self.shots_fired = {}
        self.shots_hit = {}
        self.damage_dealt = {}
        self.damage_taken = {}
    
    def record_shot(self, player_id):
        if player_id not in self.shots_fired:
            self.shots_fired[player_id] = 0
        self.shots_fired[player_id] += 1
    
    def record_hit(self, attacker_id, target_id):
        if attacker_id not in self.shots_hit:
            self.shots_hit[attacker_id] = 0
        self.shots_hit[attacker_id] += 1
    
    def get_accuracy(self, player_id):
        if player_id not in self.shots_fired or self.shots_fired[player_id] == 0:
            return 0
        hits = self.shots_hit.get(player_id, 0)
        return (hits / self.shots_fired[player_id]) * 100
```

### Adding Game Modes

Extend `config.py`:

```python
GAME_MODE_TEAM_DEATHMATCH = "team_deathmatch"
GAME_MODE_KING_OF_THE_HILL = "king_of_the_hill"
GAME_MODE_CAPTURE_FLAG = "capture_flag"
```

### Adding Difficulty Customization

Create `difficulty.py`:

```python
class DifficultySettings:
    def __init__(self, difficulty_name):
        self.settings = {
            'easy': {
                'reaction_time': 60,
                'accuracy': 0.3,
                'fire_frequency': 0.3,
                'tank_speed': 2,
                'tank_health': 6
            },
            'medium': {
                'reaction_time': 30,
                'accuracy': 0.6,
                'fire_frequency': 0.6,
                'tank_speed': 3,
                'tank_health': 5
            },
            'hard': {
                'reaction_time': 15,
                'accuracy': 0.9,
                'fire_frequency': 0.8,
                'tank_speed': 4,
                'tank_health': 4
            }
        }
        self.current = self.settings[difficulty_name]
```

---

## Testing Your Extensions

### Example: Test Power-up System

```python
def test_powerups():
    from game_objects import Tank
    from powerups import PowerUp, PowerUpType
    
    # Create tank
    tank = Tank(1, 100, 100)
    print(f"Initial health: {tank.health}")
    
    # Create and apply health power-up
    powerup = PowerUp(100, 100, PowerUpType.HEALTH)
    powerup.apply_to_tank(tank)
    print(f"After health powerup: {tank.health}")
    
    assert tank.health > 5, "Health powerup should increase health"
    print("✓ Power-up test passed!")

if __name__ == "__main__":
    test_powerups()
```

---

## Advanced Customization

### Modifying Game Balance

```python
# In config.py - Tournament Mode
TANK_HEALTH = 7
TANK_SPEED = 2
TANK_FIRE_COOLDOWN = 15
BULLET_SPEED = 5
BULLET_LIFETIME = 400
```

### Adding Debug Visualization

In `renderer.py`:

```python
DEBUG_MODE = True

def render_debug_info(self, game_state):
    if DEBUG_MODE:
        for tank_data in game_state['tanks']:
            # Draw line to nearest enemy
            # Draw tank ID
            # Draw velocity vector
            pass
```

---

## Compilation & Distribution

### Creating Executable (Windows)

```bash
pip install pyinstaller
pyinstaller --onefile --windowed client/tankbox_client.py
# Output: dist/tankbox_client.exe
```

### Creating Installer

Use tools like NSIS or Inno Setup to create setup.exe

### macOS App Bundle

```bash
pyinstaller --onefile --windowed --icon=icon.icns client/tankbox_client.py
```

---

## Performance Optimization

### Example: Reduce Obstacle Count

```python
# In game_objects.py - GameMap class
def _generate_obstacles(self):
    obstacles = []
    # Reduce from 30 to 20 obstacles
    for _ in range(20):  # Changed from 30
        # ... rest of code ...
```

### Example: Optimize Network Updates

```python
# In config.py
NETWORK_UPDATE_RATE = 30  # Instead of 60 Hz
```

---

## Documentation Template

For your extensions:

```python
"""
Module: my_extension.py
Description: Adds [feature] to TankBox
Author: [Your name]
Date: [Date]
Version: 1.0

Classes:
    - MyClass: [Description]

Functions:
    - my_function(): [Description]

Usage:
    from my_extension import MyClass
    obj = MyClass()
    obj.method()
"""
```

---

## Support & Resources

- **Main Docs**: README.md
- **Configuration**: CONFIG_GUIDE.md
- **Installation**: INSTALL.md
- **Quick Start**: QUICKSTART.md
- **Contact**: voltsparx@gmail.com

---

**Happy extending! 🎮**
