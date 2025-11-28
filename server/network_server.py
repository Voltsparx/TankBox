"""
Networking Server for TankBox - handles WiFi LAN and Bluetooth connections
"""
import socket
import threading
import json
import time
import sys
import os
from typing import Dict, List, Optional, Tuple

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game_state import GameState
from game_objects import Tank
from config import *


class NetworkServer:
    """Server for handling multiplayer games"""
    def __init__(self, mode: str = GAME_MODE_WIFI_LAN, port: int = SERVER_PORT):
        self.mode = mode
        self.port = port
        self.running = False
        self.clients: Dict[int, socket.socket] = {}
        self.server_socket = None
        self.game_state: Optional[GameState] = None
        self.player_ids: Dict[socket.socket, int] = {}
        self.lock = threading.Lock()
        self.num_players = 0
        self.accepting_players = True

    def start(self, num_players: int, difficulty: str = DIFFICULTY_MEDIUM):
        """Start the server"""
        self.num_players = num_players
        self.running = True
        
        # Create game state
        self.game_state = GameState(num_players, self.mode, difficulty)
        
        # Create socket
        if self.mode == GAME_MODE_WIFI_LAN:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((SERVER_HOST, self.port))
            self.server_socket.listen(num_players)
            print(f"Server started on {SERVER_HOST}:{self.port}")
        
        # Start accepting connections
        threading.Thread(target=self._accept_connections, daemon=True).start()
        
        # Start game update loop
        threading.Thread(target=self._game_loop, daemon=True).start()

    def _accept_connections(self):
        """Accept incoming client connections"""
        player_count = 0
        while self.running and self.accepting_players and player_count < self.num_players:
            try:
                client_socket, address = self.server_socket.accept()
                player_id = player_count
                
                with self.lock:
                    self.clients[player_id] = client_socket
                    self.player_ids[client_socket] = player_id
                
                print(f"Player {player_id} connected from {address}")
                
                # Send welcome message
                self._send_message(client_socket, {
                    'type': 'welcome',
                    'player_id': player_id,
                    'num_players': self.num_players,
                    'game_mode': self.mode
                })
                
                # Start receiving messages from this client
                threading.Thread(target=self._handle_client, args=(player_id, client_socket), daemon=True).start()
                
                player_count += 1
                
                if player_count >= self.num_players:
                    self.accepting_players = False
                    # Notify all clients that game is starting
                    self._broadcast_message({'type': 'game_start'})
            
            except Exception as e:
                print(f"Error accepting connection: {e}")
                if not self.running:
                    break

    def _handle_client(self, player_id: int, client_socket: socket.socket):
        """Handle messages from a client"""
        while self.running:
            try:
                message = self._receive_message(client_socket)
                if message:
                    self._process_message(player_id, message)
                else:
                    break
            except Exception as e:
                print(f"Error handling client {player_id}: {e}")
                break
        
        # Remove client
        with self.lock:
            if player_id in self.clients:
                del self.clients[player_id]
            if client_socket in self.player_ids:
                del self.player_ids[client_socket]

    def _process_message(self, player_id: int, message: dict):
        """Process a message from a client"""
        msg_type = message.get('type')
        
        if msg_type == 'move_forward':
            self.game_state.move_tank_forward(player_id)
        elif msg_type == 'move_backward':
            self.game_state.move_tank_backward(player_id)
        elif msg_type == 'stop':
            self.game_state.stop_tank(player_id)
        elif msg_type == 'rotate_cw':
            self.game_state.rotate_tank_clockwise(player_id)
        elif msg_type == 'rotate_ccw':
            self.game_state.rotate_tank_counterclockwise(player_id)
        elif msg_type == 'fire':
            self.game_state.add_bullet(player_id)

    def _game_loop(self):
        """Main game update loop"""
        clock_tick = 1.0 / FPS
        last_update = time.time()
        
        while self.running:
            current_time = time.time()
            
            # Update game state
            self.game_state.update()
            
            # Broadcast game state to all clients
            self._broadcast_message({
                'type': 'game_state',
                'state': self.game_state.get_game_state()
            })
            
            # Check if game is over
            if self.game_state.game_over:
                self._broadcast_message({
                    'type': 'game_over',
                    'winner_id': self.game_state.winner_id,
                    'scores': self.game_state.scores
                })
                self.running = False
            
            # Frame rate control
            elapsed = time.time() - current_time
            sleep_time = max(0, clock_tick - elapsed)
            time.sleep(sleep_time)

    def _broadcast_message(self, message: dict):
        """Send message to all connected clients"""
        with self.lock:
            for player_id, client_socket in self.clients.items():
                try:
                    self._send_message(client_socket, message)
                except Exception as e:
                    print(f"Error sending to player {player_id}: {e}")

    def _send_message(self, sock: socket.socket, message: dict):
        """Send JSON message to socket"""
        try:
            data = json.dumps(message).encode('utf-8')
            sock.sendall(len(data).to_bytes(4, 'big') + data)
        except Exception as e:
            print(f"Error sending message: {e}")

    def _receive_message(self, sock: socket.socket) -> Optional[dict]:
        """Receive JSON message from socket"""
        try:
            # Receive message length
            length_data = sock.recv(4)
            if not length_data:
                return None
            
            length = int.from_bytes(length_data, 'big')
            
            # Receive message
            data = b''
            while len(data) < length:
                chunk = sock.recv(min(4096, length - len(data)))
                if not chunk:
                    return None
                data += chunk
            
            return json.loads(data.decode('utf-8'))
        except Exception as e:
            print(f"Error receiving message: {e}")
            return None

    def stop(self):
        """Stop the server"""
        self.running = False
        
        if self.server_socket:
            self.server_socket.close()
        
        with self.lock:
            for client_socket in self.clients.values():
                try:
                    client_socket.close()
                except:
                    pass
