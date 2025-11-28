"""
Game state management for TankBox
"""
from typing import List, Optional, Dict
from game_objects import Tank, Bullet, GameMap, Vector2
from config import *
import json


class GameState:
    """Manages the overall game state"""
    def __init__(self, num_players: int, game_mode: str, difficulty: str = DIFFICULTY_MEDIUM):
        self.game_mode = game_mode
        self.difficulty = difficulty
        self.num_players = num_players
        self.game_map = GameMap()
        self.tanks: Dict[int, Tank] = {}
        self.bullets: List[Bullet] = []
        self.scores: Dict[int, int] = {}
        self.alive_players = num_players
        self.frame_count = 0
        self.game_over = False
        self.winner_id: Optional[int] = None
        
        # Initialize tanks and scores
        for i in range(num_players):
            spawn_x, spawn_y = self.game_map.get_spawn_point(i)
            tank = Tank(i, spawn_x, spawn_y, i % len(PLAYER_COLORS))
            self.tanks[i] = tank
            self.scores[i] = 0

    def update(self):
        """Update game state"""
        self.frame_count += 1
        
        # Update all tanks
        for tank in self.tanks.values():
            if tank.alive:
                tank.update()
        
        # Update all bullets
        for bullet in self.bullets[:]:
            bullet.update()
            if not bullet.active:
                self.bullets.remove(bullet)
        
        # Check bullet collisions with tanks
        self._check_bullet_tank_collisions()
        
        # Check tank collisions with each other
        self._check_tank_collisions()
        
        # Check game over condition
        self._check_game_over()

    def _check_bullet_tank_collisions(self):
        """Check collisions between bullets and tanks"""
        for bullet in self.bullets[:]:
            if not bullet.active:
                continue
            
            bullet_rect = bullet.get_rect()
            for tank_id, tank in self.tanks.items():
                if not tank.alive or tank_id == bullet.owner_id:
                    continue
                
                tank_rect = tank.get_rect()
                if self._rects_collide(bullet_rect, tank_rect):
                    tank.take_damage(1)
                    self.scores[bullet.owner_id] += 10
                    bullet.active = False
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    break

    def _check_tank_collisions(self):
        """Check collisions between tanks"""
        tanks_list = list(self.tanks.values())
        for i, tank1 in enumerate(tanks_list):
            if not tank1.alive:
                continue
            for tank2 in tanks_list[i + 1:]:
                if not tank2.alive:
                    continue
                if self.game_map.check_tank_collision(tank1, tank2):
                    # Push tanks apart
                    direction = (tank1.position - tank2.position).normalize()
                    tank1.position = tank1.position + direction * 5
                    tank2.position = tank2.position + direction * (-5)

    def _check_game_over(self):
        """Check if game is over"""
        alive_count = sum(1 for tank in self.tanks.values() if tank.alive)
        self.alive_players = alive_count
        
        if alive_count == 1:
            self.game_over = True
            # Find the winner
            for tank_id, tank in self.tanks.items():
                if tank.alive:
                    self.winner_id = tank_id
                    break

    def _rects_collide(self, rect1, rect2) -> bool:
        """Check if two rectangles collide"""
        x1, y1, w1, h1 = rect1
        x2, y2, w2, h2 = rect2
        return (x1 < x2 + w2 and x1 + w1 > x2 and
                y1 < y2 + h2 and y1 + h1 > y2)

    def add_bullet(self, tank_id: int):
        """Add a bullet from a tank"""
        if tank_id in self.tanks and self.tanks[tank_id].alive:
            bullet = self.tanks[tank_id].fire()
            if bullet:
                self.bullets.append(bullet)

    def move_tank_forward(self, tank_id: int):
        """Move a tank forward"""
        if tank_id in self.tanks:
            self.tanks[tank_id].move_forward()

    def move_tank_backward(self, tank_id: int):
        """Move a tank backward"""
        if tank_id in self.tanks:
            self.tanks[tank_id].move_backward()

    def stop_tank(self, tank_id: int):
        """Stop a tank"""
        if tank_id in self.tanks:
            self.tanks[tank_id].stop_moving()

    def rotate_tank_clockwise(self, tank_id: int):
        """Rotate tank clockwise"""
        if tank_id in self.tanks:
            self.tanks[tank_id].rotate_clockwise()

    def rotate_tank_counterclockwise(self, tank_id: int):
        """Rotate tank counterclockwise"""
        if tank_id in self.tanks:
            self.tanks[tank_id].rotate_counterclockwise()

    def get_game_state(self) -> dict:
        """Get current game state for serialization"""
        return {
            'tanks': [tank.serialize() for tank in self.tanks.values()],
            'bullets': [bullet.serialize() for bullet in self.bullets],
            'scores': self.scores,
            'game_over': self.game_over,
            'winner_id': self.winner_id,
            'alive_players': self.alive_players
        }

    def get_tank_state(self, tank_id: int) -> Optional[dict]:
        """Get state of a specific tank"""
        if tank_id in self.tanks:
            return self.tanks[tank_id].serialize()
        return None
