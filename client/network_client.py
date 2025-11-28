"""
Networking Client for TankBox
"""
import socket
import threading
import json
import time
import sys
import os
from typing import Optional, Callable, Dict

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import *


class NetworkClient:
    """Client for connecting to TankBox server"""
    def __init__(self, host: str = "localhost", port: int = SERVER_PORT):
        self.host = host
        self.port = port
        self.socket = None
        self.connected = False
        self.running = False
        self.player_id = None
        self.game_state = None
        self.on_message_callback: Optional[Callable] = None
        self.lock = threading.Lock()

    def connect(self) -> bool:
        """Connect to server"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((self.host, self.port))
            self.connected = True
            self.running = True
            
            print(f"Connected to server at {self.host}:{self.port}")
            
            # Start receiving messages
            threading.Thread(target=self._receive_loop, daemon=True).start()
            
            return True
        except Exception as e:
            print(f"Failed to connect: {e}")
            return False

    def _receive_loop(self):
        """Receive messages from server"""
        while self.running:
            try:
                message = self._receive_message()
                if message:
                    self._handle_message(message)
                else:
                    self.running = False
                    self.connected = False
                    break
            except Exception as e:
                print(f"Error in receive loop: {e}")
                self.running = False
                self.connected = False
                break

    def _handle_message(self, message: dict):
        """Handle message from server"""
        msg_type = message.get('type')
        
        if msg_type == 'welcome':
            self.player_id = message.get('player_id')
            print(f"Welcome! You are player {self.player_id}")
        
        elif msg_type == 'game_state':
            with self.lock:
                self.game_state = message.get('state')
        
        elif msg_type == 'game_over':
            print(f"Game Over! Winner: Player {message.get('winner_id')}")
            print(f"Final Scores: {message.get('scores')}")
        
        # Call callback
        if self.on_message_callback:
            self.on_message_callback(message)

    def send_message(self, message: dict):
        """Send message to server"""
        if self.connected:
            try:
                self._send_message(message)
            except Exception as e:
                print(f"Error sending message: {e}")

    def send_move_forward(self):
        """Send move forward command"""
        self.send_message({'type': 'move_forward'})

    def send_move_backward(self):
        """Send move backward command"""
        self.send_message({'type': 'move_backward'})

    def send_stop(self):
        """Send stop command"""
        self.send_message({'type': 'stop'})

    def send_rotate_clockwise(self):
        """Send rotate clockwise command"""
        self.send_message({'type': 'rotate_cw'})

    def send_rotate_counterclockwise(self):
        """Send rotate counterclockwise command"""
        self.send_message({'type': 'rotate_ccw'})

    def send_fire(self):
        """Send fire command"""
        self.send_message({'type': 'fire'})

    def get_game_state(self) -> Optional[dict]:
        """Get current game state"""
        with self.lock:
            return self.game_state

    def _send_message(self, message: dict):
        """Send JSON message to server"""
        data = json.dumps(message).encode('utf-8')
        self.socket.sendall(len(data).to_bytes(4, 'big') + data)

    def _receive_message(self) -> Optional[dict]:
        """Receive JSON message from server"""
        # Receive message length
        length_data = self.socket.recv(4)
        if not length_data:
            return None
        
        length = int.from_bytes(length_data, 'big')
        
        # Receive message
        data = b''
        while len(data) < length:
            chunk = self.socket.recv(min(4096, length - len(data)))
            if not chunk:
                return None
            data += chunk
        
        return json.loads(data.decode('utf-8'))

    def disconnect(self):
        """Disconnect from server"""
        self.running = False
        self.connected = False
        
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
