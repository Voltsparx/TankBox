"""
Pygame renderer for TankBox game
"""
import pygame
import math
import sys
import os
from typing import Optional, Dict, List, Tuple

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import *


class GameRenderer:
    """Handles rendering of the game"""
    def __init__(self, width: int = SCREEN_WIDTH, height: int = SCREEN_HEIGHT):
        self.width = width
        self.height = height
        self.screen = None
        self.clock = None
        self.font_large = None
        self.font_medium = None
        self.font_small = None
        self.initialized = False

    def initialize(self):
        """Initialize Pygame and create display"""
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption(f"{GAME_NAME} - Author: {AUTHOR}")
        self.clock = pygame.time.Clock()
        
        # Create fonts
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 24)
        
        self.initialized = True

    def render_game(self, game_state: dict, map_obstacles: List[Tuple], camera_x: float = 0, camera_y: float = 0):
        """Render the complete game scene"""
        self.screen.fill(COLOR_DARK_GRAY)
        
        # Render map
        self._render_map(map_obstacles, camera_x, camera_y)
        
        # Render tanks
        if 'tanks' in game_state:
            for tank_data in game_state['tanks']:
                self._render_tank(tank_data, camera_x, camera_y)
        
        # Render bullets
        if 'bullets' in game_state:
            for bullet_data in game_state['bullets']:
                self._render_bullet(bullet_data, camera_x, camera_y)
        
        # Render HUD
        self._render_hud(game_state)
        
        pygame.display.flip()
        self.clock.tick(FPS)

    def render_menu(self):
        """Render main menu"""
        self.screen.fill(COLOR_BLACK)
        
        title = self.font_large.render(GAME_NAME, True, COLOR_CYAN)
        author = self.font_small.render(f"Author: {AUTHOR}", True, COLOR_WHITE)
        contact = self.font_small.render(f"Contact: {CONTACT}", True, COLOR_WHITE)
        
        title_rect = title.get_rect(center=(self.width // 2, 100))
        author_rect = author.get_rect(center=(self.width // 2, 200))
        contact_rect = contact.get_rect(center=(self.width // 2, 240))
        
        self.screen.blit(title, title_rect)
        self.screen.blit(author, author_rect)
        self.screen.blit(contact, contact_rect)
        
        # Render menu options
        options = [
            "1. Multiplayer - WiFi LAN",
            "2. Multiplayer - Bluetooth",
            "3. Single Player",
            "Q. Quit"
        ]
        
        y_offset = 350
        for option in options:
            text = self.font_medium.render(option, True, COLOR_GREEN)
            rect = text.get_rect(center=(self.width // 2, y_offset))
            self.screen.blit(text, rect)
            y_offset += 60
        
        pygame.display.flip()
        self.clock.tick(30)

    def render_mode_selection(self):
        """Render game mode selection screen"""
        self.screen.fill(COLOR_BLACK)
        
        title = self.font_large.render("Select Game Mode", True, COLOR_CYAN)
        title_rect = title.get_rect(center=(self.width // 2, 100))
        self.screen.blit(title, title_rect)
        
        options = [
            "1. Multiplayer - WiFi LAN",
            "2. Single Player",
            "B. Back"
        ]
        
        y_offset = 300
        for option in options:
            text = self.font_medium.render(option, True, COLOR_GREEN)
            rect = text.get_rect(center=(self.width // 2, y_offset))
            self.screen.blit(text, rect)
            y_offset += 80
        
        pygame.display.flip()
        self.clock.tick(30)

    def render_difficulty_selection(self):
        """Render difficulty selection screen"""
        self.screen.fill(COLOR_BLACK)
        
        title = self.font_large.render("Select Difficulty", True, COLOR_CYAN)
        title_rect = title.get_rect(center=(self.width // 2, 100))
        self.screen.blit(title, title_rect)
        
        options = [
            "1. Easy",
            "2. Medium",
            "3. Hard",
            "B. Back"
        ]
        
        y_offset = 300
        for option in options:
            text = self.font_medium.render(option, True, COLOR_GREEN)
            rect = text.get_rect(center=(self.width // 2, y_offset))
            self.screen.blit(text, rect)
            y_offset += 80
        
        pygame.display.flip()
        self.clock.tick(30)

    def render_player_count_selection(self):
        """Render player count selection screen"""
        self.screen.fill(COLOR_BLACK)
        
        title = self.font_large.render("Select Number of Players", True, COLOR_CYAN)
        title_rect = title.get_rect(center=(self.width // 2, 100))
        self.screen.blit(title, title_rect)
        
        options = [
            "1. 2 Players",
            "2. 3 Players",
            "3. 4 Players",
            "4. 5 Players",
            "5. 6 Players",
            "B. Back"
        ]
        
        y_offset = 300
        for option in options:
            text = self.font_medium.render(option, True, COLOR_GREEN)
            rect = text.get_rect(center=(self.width // 2, y_offset))
            self.screen.blit(text, rect)
            y_offset += 60
        
        pygame.display.flip()
        self.clock.tick(30)

    def render_connecting(self, message: str = "Connecting..."):
        """Render connecting screen"""
        self.screen.fill(COLOR_BLACK)
        
        text = self.font_large.render(message, True, COLOR_YELLOW)
        rect = text.get_rect(center=(self.width // 2, self.height // 2))
        self.screen.blit(text, rect)
        
        pygame.display.flip()
        self.clock.tick(30)

    def render_game_over(self, winner_id: int, scores: Dict[int, int]):
        """Render game over screen"""
        self.screen.fill(COLOR_BLACK)
        
        title = self.font_large.render("GAME OVER", True, COLOR_RED)
        title_rect = title.get_rect(center=(self.width // 2, 100))
        self.screen.blit(title, title_rect)
        
        winner_text = self.font_medium.render(f"Player {winner_id} Won!", True, COLOR_GREEN)
        winner_rect = winner_text.get_rect(center=(self.width // 2, 250))
        self.screen.blit(winner_text, winner_rect)
        
        # Render scores
        y_offset = 350
        scores_text = self.font_small.render("Final Scores:", True, COLOR_CYAN)
        self.screen.blit(scores_text, (self.width // 2 - 100, y_offset))
        y_offset += 40
        
        for player_id, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
            score_text = self.font_small.render(f"Player {player_id}: {score}", True, COLOR_WHITE)
            self.screen.blit(score_text, (self.width // 2 - 100, y_offset))
            y_offset += 30
        
        pygame.display.flip()
        self.clock.tick(30)

    def _render_map(self, obstacles: List[Tuple], camera_x: float, camera_y: float):
        """Render map obstacles"""
        for obs_x, obs_y, obs_w, obs_h in obstacles:
            screen_x = int(obs_x - camera_x)
            screen_y = int(obs_y - camera_y)
            if 0 <= screen_x < self.width and 0 <= screen_y < self.height:
                pygame.draw.rect(self.screen, COLOR_GRAY, (screen_x, screen_y, obs_w, obs_h))

    def _render_tank(self, tank_data: dict, camera_x: float, camera_y: float):
        """Render a tank"""
        if not tank_data['alive']:
            return
        
        x = int(tank_data['x'] - camera_x)
        y = int(tank_data['y'] - camera_y)
        
        if not (0 <= x < self.width and 0 <= y < self.height):
            return
        
        color = PLAYER_COLORS[tank_data['color_index'] % len(PLAYER_COLORS)]
        
        # Draw tank body
        pygame.draw.circle(self.screen, color, (x, y), TANK_SIZE // 2)
        
        # Draw tank turret
        angle_rad = math.radians(tank_data['angle'])
        turret_end_x = x + math.cos(angle_rad) * (TANK_SIZE // 2 + 5)
        turret_end_y = y + math.sin(angle_rad) * (TANK_SIZE // 2 + 5)
        pygame.draw.line(self.screen, color, (x, y), (turret_end_x, turret_end_y), 3)
        
        # Draw health bar
        health = tank_data['health']
        max_health = TANK_HEALTH
        health_width = int((health / max_health) * TANK_SIZE)
        pygame.draw.rect(self.screen, COLOR_RED, (x - TANK_SIZE // 2, y - TANK_SIZE // 2 - 10, TANK_SIZE, 5))
        pygame.draw.rect(self.screen, COLOR_GREEN, (x - TANK_SIZE // 2, y - TANK_SIZE // 2 - 10, health_width, 5))

    def _render_bullet(self, bullet_data: dict, camera_x: float, camera_y: float):
        """Render a bullet"""
        x = int(bullet_data['x'] - camera_x)
        y = int(bullet_data['y'] - camera_y)
        
        if not (0 <= x < self.width and 0 <= y < self.height):
            return
        
        pygame.draw.circle(self.screen, COLOR_YELLOW, (x, y), BULLET_SIZE // 2)

    def _render_hud(self, game_state: dict):
        """Render heads-up display"""
        y_offset = 10
        
        # Render scores
        if 'scores' in game_state:
            scores_text = self.font_small.render("Scores:", True, COLOR_CYAN)
            self.screen.blit(scores_text, (10, y_offset))
            y_offset += 25
            
            for player_id, score in sorted(game_state['scores'].items()):
                color = PLAYER_COLORS[player_id % len(PLAYER_COLORS)]
                score_text = self.font_small.render(f"P{player_id}: {score}", True, color)
                self.screen.blit(score_text, (10, y_offset))
                y_offset += 20
        
        # Render alive players count
        if 'alive_players' in game_state:
            alive_text = self.font_small.render(f"Alive: {game_state['alive_players']}", True, COLOR_GREEN)
            self.screen.blit(alive_text, (self.width - 250, 10))

    def shutdown(self):
        """Shutdown Pygame"""
        pygame.quit()
