"""
AI Tank Controller for single-player mode with difficulty levels
"""
import random
import math
from typing import Optional
from game_objects import Tank, Vector2
from config import *


class AIController:
    """Controls AI tank behavior"""
    def __init__(self, tank: Tank, difficulty: str = DIFFICULTY_MEDIUM):
        self.tank = tank
        self.difficulty = difficulty
        self.action_timer = 0
        self.decision_timer = 0
        self.target_tank: Optional[Tank] = None
        self.current_action = None
        
        # AI parameters based on difficulty
        if difficulty == DIFFICULTY_EASY:
            self.reaction_time = random.randint(30, 60)
            self.decision_frequency = random.randint(60, 120)
            self.accuracy = 0.3
            self.fire_frequency = 0.3
        elif difficulty == DIFFICULTY_MEDIUM:
            self.reaction_time = random.randint(15, 30)
            self.decision_frequency = random.randint(30, 60)
            self.accuracy = 0.6
            self.fire_frequency = 0.6
        else:  # HARD
            self.reaction_time = random.randint(5, 15)
            self.decision_frequency = random.randint(15, 30)
            self.accuracy = 0.9
            self.fire_frequency = 0.8

    def update(self, all_tanks, game_map):
        """Update AI decisions and actions"""
        self.action_timer += 1
        self.decision_timer += 1
        
        if not self.tank.alive:
            return
        
        # Periodically make new decisions
        if self.decision_timer >= self.decision_frequency:
            self._make_decision(all_tanks, game_map)
            self.decision_timer = 0
        
        # Execute current action
        self._execute_action()

    def _make_decision(self, all_tanks, game_map):
        """Decide what action to take"""
        # Find nearest living enemy tank
        enemies = [t for t in all_tanks.values() if t.alive and t.id != self.tank.id]
        
        if not enemies:
            self.current_action = 'wander'
            return
        
        # Find closest enemy
        closest_enemy = min(enemies, key=lambda t: self.tank.distance_to(t))
        distance = self.tank.distance_to(closest_enemy)
        
        # Decide action based on distance and difficulty
        if distance < 200:
            self.current_action = 'attack'
            self.target_tank = closest_enemy
        elif distance < 400:
            self.current_action = 'approach'
            self.target_tank = closest_enemy
        else:
            self.current_action = 'wander'
            self.target_tank = None

    def _execute_action(self):
        """Execute the current action"""
        if self.current_action == 'attack':
            self._attack()
        elif self.current_action == 'approach':
            self._approach()
        elif self.current_action == 'wander':
            self._wander()

    def _attack(self):
        """Attack the target tank"""
        if not self.target_tank or not self.target_tank.alive:
            self.current_action = 'wander'
            return
        
        # Rotate towards target
        self._rotate_towards(self.target_tank)
        
        # Fire with difficulty-dependent accuracy
        if random.random() < self.fire_frequency:
            if random.random() < self.accuracy:
                return 'fire'
        
        # Move towards target with some randomness
        if random.random() > 0.3:
            return 'forward'

    def _approach(self):
        """Approach the target tank"""
        if not self.target_tank or not self.target_tank.alive:
            self.current_action = 'wander'
            return
        
        self._rotate_towards(self.target_tank)
        return 'forward'

    def _wander(self):
        """Wander around randomly"""
        if self.action_timer % 30 == 0:
            self.tank.rotate_clockwise(random.randint(-90, 90))
        
        if random.random() > 0.5:
            return 'forward'
        else:
            return 'stop'

    def _rotate_towards(self, target: Tank):
        """Rotate tank towards target with some inaccuracy"""
        dx = target.position.x - self.tank.position.x
        dy = target.position.y - self.tank.position.y
        target_angle = math.degrees(math.atan2(dy, dx))
        
        # Add some inaccuracy based on difficulty
        if self.difficulty == DIFFICULTY_EASY:
            target_angle += random.randint(-30, 30)
        elif self.difficulty == DIFFICULTY_MEDIUM:
            target_angle += random.randint(-15, 15)
        
        # Rotate towards target
        angle_diff = (target_angle - self.tank.angle) % 360
        if angle_diff > 180:
            angle_diff -= 360
        
        if angle_diff > 5:
            self.tank.rotate_clockwise(min(5, angle_diff))
        elif angle_diff < -5:
            self.tank.rotate_counterclockwise(min(5, -angle_diff))

    def get_action(self):
        """Get the current action to perform"""
        return self.current_action
