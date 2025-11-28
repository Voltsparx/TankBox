"""
Core game objects for TankBox - Tank, Bullet, and Map classes
"""
import math
import random
from dataclasses import dataclass
from typing import List, Tuple, Optional
from config import *


@dataclass
class Vector2:
    """2D Vector class for positions and directions"""
    x: float
    y: float

    def __add__(self, other):
        return Vector2(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector2(self.x * scalar, self.y * scalar)

    def distance_to(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def normalize(self):
        length = math.sqrt(self.x ** 2 + self.y ** 2)
        if length == 0:
            return Vector2(0, 0)
        return Vector2(self.x / length, self.y / length)


class Bullet:
    """Bullet class for tank projectiles"""
    def __init__(self, x: float, y: float, angle: float, owner_id: int):
        self.position = Vector2(x, y)
        self.angle = angle
        self.owner_id = owner_id
        self.lifetime = BULLET_LIFETIME
        self.active = True
        
        # Calculate velocity
        rad = math.radians(angle)
        self.velocity = Vector2(
            math.cos(rad) * BULLET_SPEED,
            math.sin(rad) * BULLET_SPEED
        )

    def update(self):
        """Update bullet position and lifetime"""
        self.position = self.position + self.velocity
        self.lifetime -= 1
        
        if self.lifetime <= 0:
            self.active = False
        
        # Check boundaries
        if (self.position.x < 0 or self.position.x > MAP_WIDTH * TILE_SIZE or
            self.position.y < 0 or self.position.y > MAP_HEIGHT * TILE_SIZE):
            self.active = False

    def get_rect(self):
        """Get collision rectangle"""
        return (self.position.x - BULLET_SIZE // 2,
                self.position.y - BULLET_SIZE // 2,
                BULLET_SIZE, BULLET_SIZE)

    def serialize(self) -> dict:
        """Serialize bullet data for networking"""
        return {
            'x': self.position.x,
            'y': self.position.y,
            'angle': self.angle,
            'owner_id': self.owner_id,
            'lifetime': self.lifetime
        }


class Tank:
    """Tank class representing a player-controlled or AI tank"""
    def __init__(self, tank_id: int, x: float, y: float, color_index: int = 0):
        self.id = tank_id
        self.position = Vector2(x, y)
        self.angle = 0  # 0 = up, 90 = right, 180 = down, 270 = left
        self.color_index = color_index
        self.health = TANK_HEALTH
        self.alive = True
        self.fire_cooldown = 0
        self.velocity = Vector2(0, 0)

    def update(self):
        """Update tank position and state"""
        # Update position
        self.position = self.position + self.velocity
        
        # Clamp position to map bounds
        self.position.x = max(TANK_SIZE // 2, min(MAP_WIDTH * TILE_SIZE - TANK_SIZE // 2, self.position.x))
        self.position.y = max(TANK_SIZE // 2, min(MAP_HEIGHT * TILE_SIZE - TANK_SIZE // 2, self.position.y))
        
        # Update fire cooldown
        if self.fire_cooldown > 0:
            self.fire_cooldown -= 1

    def move_forward(self):
        """Move tank forward in the direction it's facing"""
        rad = math.radians(self.angle)
        self.velocity = Vector2(
            math.cos(rad) * TANK_SPEED,
            math.sin(rad) * TANK_SPEED
        )

    def move_backward(self):
        """Move tank backward"""
        rad = math.radians(self.angle)
        self.velocity = Vector2(
            -math.cos(rad) * TANK_SPEED,
            -math.sin(rad) * TANK_SPEED
        )

    def stop_moving(self):
        """Stop tank movement"""
        self.velocity = Vector2(0, 0)

    def rotate_clockwise(self, amount: float = TANK_ROTATION_SPEED):
        """Rotate tank clockwise"""
        self.angle = (self.angle + amount) % 360

    def rotate_counterclockwise(self, amount: float = TANK_ROTATION_SPEED):
        """Rotate tank counterclockwise"""
        self.angle = (self.angle - amount) % 360

    def can_fire(self) -> bool:
        """Check if tank can fire"""
        return self.fire_cooldown == 0

    def fire(self) -> Optional[Bullet]:
        """Fire a bullet"""
        if self.can_fire():
            self.fire_cooldown = TANK_FIRE_COOLDOWN
            bullet_x = self.position.x + math.cos(math.radians(self.angle)) * (TANK_SIZE // 2)
            bullet_y = self.position.y + math.sin(math.radians(self.angle)) * (TANK_SIZE // 2)
            return Bullet(bullet_x, bullet_y, self.angle, self.id)
        return None

    def take_damage(self, damage: int = 1):
        """Take damage"""
        self.health -= damage
        if self.health <= 0:
            self.alive = False

    def heal(self, amount: int = 1):
        """Heal tank"""
        self.health = min(TANK_HEALTH, self.health + amount)

    def get_rect(self):
        """Get collision rectangle"""
        return (self.position.x - TANK_SIZE // 2,
                self.position.y - TANK_SIZE // 2,
                TANK_SIZE, TANK_SIZE)

    def distance_to(self, other):
        """Calculate distance to another tank"""
        return self.position.distance_to(other.position)

    def serialize(self) -> dict:
        """Serialize tank data for networking"""
        return {
            'id': self.id,
            'x': self.position.x,
            'y': self.position.y,
            'angle': self.angle,
            'health': self.health,
            'alive': self.alive,
            'color_index': self.color_index
        }

    @staticmethod
    def deserialize(data: dict) -> 'Tank':
        """Deserialize tank data from networking"""
        tank = Tank(data['id'], data['x'], data['y'], data['color_index'])
        tank.angle = data['angle']
        tank.health = data['health']
        tank.alive = data['alive']
        return tank


class GameMap:
    """Game map with obstacles and terrain"""
    def __init__(self):
        self.width = MAP_WIDTH
        self.height = MAP_HEIGHT
        self.obstacles = self._generate_obstacles()
        self.spawn_points = self._generate_spawn_points()

    def _generate_obstacles(self) -> List[Tuple[int, int, int, int]]:
        """Generate random obstacles on the map"""
        obstacles = []
        
        # Generate border walls
        wall_thickness = TILE_SIZE
        # Top and bottom walls
        for x in range(0, MAP_WIDTH * TILE_SIZE, TILE_SIZE * 2):
            obstacles.append((x, 0, TILE_SIZE, wall_thickness))
            obstacles.append((x, MAP_HEIGHT * TILE_SIZE - wall_thickness, TILE_SIZE, wall_thickness))
        
        # Left and right walls
        for y in range(0, MAP_HEIGHT * TILE_SIZE, TILE_SIZE * 2):
            obstacles.append((0, y, wall_thickness, TILE_SIZE))
            obstacles.append((MAP_WIDTH * TILE_SIZE - wall_thickness, y, wall_thickness, TILE_SIZE))
        
        # Generate random interior obstacles
        random.seed(42)  # Consistent map generation
        for _ in range(30):
            x = random.randint(2, MAP_WIDTH - 3) * TILE_SIZE
            y = random.randint(2, MAP_HEIGHT - 3) * TILE_SIZE
            width = random.choice([TILE_SIZE, TILE_SIZE * 2])
            height = random.choice([TILE_SIZE, TILE_SIZE * 2])
            obstacles.append((x, y, width, height))
        
        return obstacles

    def _generate_spawn_points(self) -> List[Tuple[float, float]]:
        """Generate spawn points for players"""
        spawn_points = [
            (100, 100),
            (MAP_WIDTH * TILE_SIZE - 100, 100),
            (100, MAP_HEIGHT * TILE_SIZE - 100),
            (MAP_WIDTH * TILE_SIZE - 100, MAP_HEIGHT * TILE_SIZE - 100),
            (MAP_WIDTH * TILE_SIZE // 2, 100),
            (MAP_WIDTH * TILE_SIZE // 2, MAP_HEIGHT * TILE_SIZE - 100)
        ]
        return spawn_points

    def get_spawn_point(self, player_index: int) -> Tuple[float, float]:
        """Get spawn point for a player"""
        if player_index < len(self.spawn_points):
            return self.spawn_points[player_index]
        # If more players than spawn points, use random position
        return (random.randint(100, MAP_WIDTH * TILE_SIZE - 100),
                random.randint(100, MAP_HEIGHT * TILE_SIZE - 100))

    def check_collision_with_obstacles(self, rect: Tuple) -> bool:
        """Check if a rectangle collides with obstacles"""
        x, y, w, h = rect
        for obs_x, obs_y, obs_w, obs_h in self.obstacles:
            if (x < obs_x + obs_w and x + w > obs_x and
                y < obs_y + obs_h and y + h > obs_y):
                return True
        return False

    def check_tank_collision(self, tank1: Tank, tank2: Tank) -> bool:
        """Check collision between two tanks"""
        return tank1.distance_to(tank2) < TANK_SIZE

    def get_obstacles(self) -> List[Tuple[int, int, int, int]]:
        """Get all obstacles"""
        return self.obstacles
