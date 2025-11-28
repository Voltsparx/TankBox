"""
Main TankBox Client Application
"""
import pygame
import sys
import os
import time
import math

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import Optional
from client.renderer import GameRenderer
from client.network_client import NetworkClient
from game_state import GameState
from ai_controller import AIController
from config import *


class TankBoxClient:
    """Main client application"""
    def __init__(self):
        self.renderer = GameRenderer()
        self.renderer.initialize()
        self.current_screen = "menu"
        self.game_state: Optional[GameState] = None
        self.network_client: Optional[NetworkClient] = None
        self.player_id = None
        self.game_mode = None
        self.difficulty = DIFFICULTY_MEDIUM
        self.num_players = 2
        self.ai_controllers = {}
        self.running = True
        self.game_running = False

    def run(self):
        """Main application loop"""
        while self.running:
            if self.current_screen == "menu":
                self._handle_menu()
            elif self.current_screen == "mode_selection":
                self._handle_mode_selection()
            elif self.current_screen == "player_count":
                self._handle_player_count_selection()
            elif self.current_screen == "difficulty_selection":
                self._handle_difficulty_selection()
            elif self.current_screen == "connecting":
                self._handle_connecting()
            elif self.current_screen == "game":
                self._handle_game()
            elif self.current_screen == "game_over":
                self._handle_game_over()

    def _handle_menu(self):
        """Handle main menu"""
        self.renderer.render_menu()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    self.game_mode = GAME_MODE_WIFI_LAN
                    self.current_screen = "player_count"
                elif event.key == pygame.K_2:
                    self.game_mode = GAME_MODE_BLUETOOTH
                    self.current_screen = "player_count"
                elif event.key == pygame.K_3:
                    self.game_mode = GAME_MODE_SINGLE_PLAYER
                    self.current_screen = "player_count"
                elif event.key == pygame.K_q:
                    self.running = False

    def _handle_mode_selection(self):
        """Handle mode selection"""
        self.renderer.render_mode_selection()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    self.game_mode = GAME_MODE_WIFI_LAN
                    self.current_screen = "player_count"
                elif event.key == pygame.K_2:
                    self.game_mode = GAME_MODE_SINGLE_PLAYER
                    self.current_screen = "player_count"
                elif event.key == pygame.K_b:
                    self.current_screen = "menu"

    def _handle_player_count_selection(self):
        """Handle player count selection"""
        self.renderer.render_player_count_selection()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    self.num_players = 2
                    if self.game_mode == GAME_MODE_SINGLE_PLAYER:
                        self.current_screen = "difficulty_selection"
                    else:
                        self.current_screen = "connecting"
                elif event.key == pygame.K_2:
                    self.num_players = 3
                    if self.game_mode == GAME_MODE_SINGLE_PLAYER:
                        self.current_screen = "difficulty_selection"
                    else:
                        self.current_screen = "connecting"
                elif event.key == pygame.K_3:
                    self.num_players = 4
                    if self.game_mode == GAME_MODE_SINGLE_PLAYER:
                        self.current_screen = "difficulty_selection"
                    else:
                        self.current_screen = "connecting"
                elif event.key == pygame.K_4:
                    self.num_players = 5
                    if self.game_mode == GAME_MODE_SINGLE_PLAYER:
                        self.current_screen = "difficulty_selection"
                    else:
                        self.current_screen = "connecting"
                elif event.key == pygame.K_5:
                    self.num_players = 6
                    if self.game_mode == GAME_MODE_SINGLE_PLAYER:
                        self.current_screen = "difficulty_selection"
                    else:
                        self.current_screen = "connecting"
                elif event.key == pygame.K_b:
                    self.current_screen = "menu"

    def _handle_difficulty_selection(self):
        """Handle difficulty selection"""
        self.renderer.render_difficulty_selection()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    self.difficulty = DIFFICULTY_EASY
                    self._start_single_player()
                elif event.key == pygame.K_2:
                    self.difficulty = DIFFICULTY_MEDIUM
                    self._start_single_player()
                elif event.key == pygame.K_3:
                    self.difficulty = DIFFICULTY_HARD
                    self._start_single_player()
                elif event.key == pygame.K_b:
                    self.current_screen = "player_count"

    def _start_single_player(self):
        """Start single player game"""
        self.game_state = GameState(self.num_players, self.game_mode, self.difficulty)
        self.player_id = 0
        
        # Create AI controllers for other players
        self.ai_controllers = {}
        for tank_id, tank in self.game_state.tanks.items():
            if tank_id != self.player_id:
                self.ai_controllers[tank_id] = AIController(tank, self.difficulty)
        
        self.game_running = True
        self.current_screen = "game"

    def _handle_connecting(self):
        """Handle connecting to server"""
        self.renderer.render_connecting("Starting server...")
        
        if self.game_mode == GAME_MODE_WIFI_LAN:
            # TODO: Implement server hosting and client connection
            self.renderer.render_connecting("LAN Server feature coming soon...")
            time.sleep(2)
        
        self.current_screen = "menu"

    def _handle_game(self):
        """Handle game loop"""
        camera_x = 0
        camera_y = 0
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                self.game_running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.game_running = False
                    self.current_screen = "menu"
        
        # Get keyboard input
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.game_state.move_tank_forward(self.player_id)
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.game_state.move_tank_backward(self.player_id)
        else:
            self.game_state.stop_tank(self.player_id)
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.game_state.rotate_tank_counterclockwise(self.player_id)
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.game_state.rotate_tank_clockwise(self.player_id)
        
        if keys[pygame.K_SPACE]:
            self.game_state.add_bullet(self.player_id)
        
        # Update AI tanks
        for tank_id, ai_controller in self.ai_controllers.items():
            if self.game_state.tanks[tank_id].alive:
                ai_controller.update(self.game_state.tanks, self.game_state.game_map)
                action = ai_controller.get_action()
                
                if action == 'forward':
                    self.game_state.move_tank_forward(tank_id)
                elif action == 'backward':
                    self.game_state.move_tank_backward(tank_id)
                elif action == 'stop':
                    self.game_state.stop_tank(tank_id)
                elif action == 'fire':
                    self.game_state.add_bullet(tank_id)
        
        # Update game state
        self.game_state.update()
        
        # Update camera to follow player tank
        player_tank = self.game_state.tanks[self.player_id]
        camera_x = player_tank.position.x - self.renderer.width // 2
        camera_y = player_tank.position.y - self.renderer.height // 2
        
        # Clamp camera
        camera_x = max(0, min(MAP_WIDTH * TILE_SIZE - self.renderer.width, camera_x))
        camera_y = max(0, min(MAP_HEIGHT * TILE_SIZE - self.renderer.height, camera_y))
        
        # Render game
        game_state_dict = self.game_state.get_game_state()
        self.renderer.render_game(game_state_dict, self.game_state.game_map.get_obstacles(), camera_x, camera_y)
        
        # Check if game is over
        if self.game_state.game_over:
            self.current_screen = "game_over"
            self.game_running = False

    def _handle_game_over(self):
        """Handle game over screen"""
        self.renderer.render_game_over(
            self.game_state.winner_id,
            self.game_state.scores
        )
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    self.current_screen = "menu"

    def cleanup(self):
        """Cleanup resources"""
        if self.network_client and self.network_client.connected:
            self.network_client.disconnect()
        self.renderer.shutdown()


def main():
    """Main entry point"""
    client = TankBoxClient()
    try:
        client.run()
    finally:
        client.cleanup()


if __name__ == "__main__":
    main()
