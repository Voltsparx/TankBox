"""
Utility functions for TankBox
"""
import sys
import os


def add_parent_to_path():
    """Add parent directory to Python path for imports"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)


def get_project_root():
    """Get the root directory of the project"""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ensure_pygame_display():
    """Ensure Pygame display is initialized"""
    try:
        import pygame
        if pygame.display.get_surface() is None:
            return False
    except:
        return False
    return True
