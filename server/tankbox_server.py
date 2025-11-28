"""
Main TankBox Server Application
"""
import sys
import os
import time

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from server.network_server import NetworkServer
from config import *


def main():
    """Main server entry point"""
    print(f"TankBox Server - {GAME_NAME}")
    print(f"Author: {AUTHOR}")
    print(f"Contact: {CONTACT}")
    print()
    
    # Get game parameters
    print("Select game mode:")
    print("1. WiFi LAN")
    print("2. Bluetooth (placeholder)")
    mode_choice = input("Enter mode (1-2): ").strip()
    
    if mode_choice == "1":
        game_mode = GAME_MODE_WIFI_LAN
    elif mode_choice == "2":
        game_mode = GAME_MODE_BLUETOOTH
    else:
        print("Invalid choice!")
        return
    
    print("\nEnter number of players (2-6):")
    try:
        num_players = int(input("Players: ").strip())
        if not (MIN_PLAYERS <= num_players <= MAX_PLAYERS):
            print(f"Players must be between {MIN_PLAYERS} and {MAX_PLAYERS}")
            return
    except ValueError:
        print("Invalid number!")
        return
    
    print("\nSelect difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    difficulty_choice = input("Enter difficulty (1-3): ").strip()
    
    if difficulty_choice == "1":
        difficulty = DIFFICULTY_EASY
    elif difficulty_choice == "2":
        difficulty = DIFFICULTY_MEDIUM
    elif difficulty_choice == "3":
        difficulty = DIFFICULTY_HARD
    else:
        print("Invalid choice!")
        return
    
    # Start server
    server = NetworkServer(game_mode, SERVER_PORT)
    server.start(num_players, difficulty)
    
    print(f"\nServer started!")
    print(f"Mode: {game_mode}")
    print(f"Players: {num_players}")
    print(f"Difficulty: {difficulty}")
    print(f"Waiting for connections...")
    
    try:
        # Keep server running
        while server.running:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.stop()


if __name__ == "__main__":
    main()
