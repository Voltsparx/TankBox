# TankBox - Quick Start Guide

## What is TankBox?

TankBox is a multiplayer tank battle game inspired by classic Tank Battle games. Destroy your opponents' tanks and be the last one standing!

## First Time Setup

### Windows
1. Double-click `setup.bat` (if available) or open Command Prompt and run:
   ```
   python setup.py
   ```
2. Wait for dependencies to install

### Linux/Mac
1. Open Terminal and run:
   ```
   python3 setup.py
   ```
2. Wait for dependencies to install

## How to Play

### Single Player (vs AI)
1. Launch the game:
   - **Windows**: Double-click `launch_client.bat`
   - **Linux/Mac**: Run `./launch_client.sh`
2. Select "3. Single Player"
3. Choose number of AI opponents (2-6 players total)
4. Select difficulty: Easy, Medium, or Hard
5. Start playing!

### Multiplayer on Local Network (LAN)
**Server Setup:**
1. Run `launch_server.bat/launch_server.sh`
2. Select "1. WiFi LAN"
3. Enter number of players
4. Choose difficulty
5. Wait for players to connect

**Client Setup:**
1. Run `launch_client.bat/launch_client.sh` on each player's computer
2. Select "1. Multiplayer - WiFi LAN"
3. Enter number of players
4. Enter server IP address
5. Start playing!

## Game Controls

| Key | Action |
|-----|--------|
| **↑ / W** | Move Forward |
| **↓ / S** | Move Backward |
| **← / A** | Rotate Left |
| **→ / D** | Rotate Right |
| **SPACE** | Fire |
| **ESC** | Menu |
| **Q** | Quit |

## Game Mechanics

### Objective
- Be the last tank standing!
- Destroy enemy tanks to earn points

### Tank Info
- **Health**: 5 hit points per tank
- **Speed**: Tanks move in the direction they face
- **Firing**: Bullets deal 1 damage
- **Score**: +10 points per successful hit

### Map Features
- **Large Play Area**: 1600x900 pixels
- **Obstacles**: Randomly placed structures to hide behind
- **Spawning**: Each player starts at a spawn point
- **Boundaries**: Map edges have walls

## Difficulty Levels

### Easy
- AI has slower reaction time
- Less accurate shooting
- Good for beginners

### Medium
- Balanced difficulty
- Moderate AI intelligence
- Recommended for most players

### Hard
- AI reacts quickly
- Highly accurate shooting
- Challenge for experts

## Multiplayer Tips

1. **Use Obstacles**: Hide behind obstacles to avoid enemy fire
2. **Circle Strafe**: Move and rotate simultaneously for harder targets
3. **Aim Ahead**: Fire where enemies are moving, not where they are
4. **Team Up**: In FFA (Free For All), the last survivor wins
5. **Watch Health**: Keep an eye on your health bar (green bar under tank)

## Network Multiplayer

### LAN Setup Requirements
- All computers on same network
- Both can reach each other via IP
- Port 9999 must be open
- No firewall blocking the connection

### Finding Server IP
- **Windows**: `ipconfig` (look for IPv4 Address)
- **Linux/Mac**: `ifconfig` or `ip addr`

### Example Network Game
1. Server computer IP: 192.168.1.100
2. Start server on Server PC
3. On each client, connect to 192.168.1.100
4. All players connect successfully

## Game Over

When only one tank remains:
- Winner is announced
- Final scores shown
- Press SPACE to return to menu

## Customization

Edit `config.py` to customize:
- Screen size
- Tank speed
- Bullet damage
- Colors
- Network settings
- And more!

## Troubleshooting

### Game Won't Start
- Check Python is installed: `python --version`
- Reinstall dependencies: `pip install -r requirements.txt`
- Check for error messages

### Cannot Connect Online
- Verify server is running
- Check firewall settings
- Use correct server IP
- Ensure both on same network

### Game Runs Slowly
- Close other applications
- Lower screen resolution in config.py
- Update graphics drivers

### Tanks Move Slowly
- Check `TANK_SPEED` in config.py
- Verify FPS is 60

## Advanced Settings

See `config.py` for:
- Game resolution (SCREEN_WIDTH, SCREEN_HEIGHT)
- Tank properties (TANK_SPEED, TANK_HEALTH)
- Bullet properties (BULLET_SPEED)
- Network settings (SERVER_HOST, SERVER_PORT)
- Colors (PLAYER_COLORS)

## FAQ

**Q: Can I play with console controllers?**
A: Currently keyboard/mouse only. Controllers can be added in future versions.

**Q: How many players can play?**
A: 2-6 players per game.

**Q: Is there a replay system?**
A: Not in v1.0, planned for future versions.

**Q: Can I create custom maps?**
A: Not yet, but map editor is planned.

**Q: Is there a chat system?**
A: Not in v1.0, planned for future versions.

## Getting Help

- Check README.md for full documentation
- Review INSTALL.md for installation issues
- Contact: voltsparx@gmail.com

## Version Info

- **Game**: TankBox v1.0.0
- **Author**: Voltsparx
- **Contact**: voltsparx@gmail.com

---

**Have fun playing TankBox! 🎮**
