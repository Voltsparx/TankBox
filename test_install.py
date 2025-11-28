"""
Test script to verify TankBox installation and basic functionality
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing module imports...")
    
    try:
        import config
        print("  ✓ config.py")
    except ImportError as e:
        print(f"  ✗ config.py: {e}")
        return False
    
    try:
        import game_objects
        print("  ✓ game_objects.py")
    except ImportError as e:
        print(f"  ✗ game_objects.py: {e}")
        return False
    
    try:
        import game_state
        print("  ✓ game_state.py")
    except ImportError as e:
        print(f"  ✗ game_state.py: {e}")
        return False
    
    try:
        import ai_controller
        print("  ✓ ai_controller.py")
    except ImportError as e:
        print(f"  ✗ ai_controller.py: {e}")
        return False
    
    print("\nAll modules imported successfully!")
    return True


def test_game_objects():
    """Test game objects creation"""
    print("\nTesting game objects...")
    
    try:
        from game_objects import Vector2, Bullet, Tank, GameMap
        
        # Test Vector2
        v1 = Vector2(10, 20)
        v2 = Vector2(5, 10)
        v3 = v1 + v2
        assert v3.x == 15 and v3.y == 30
        print("  ✓ Vector2 operations")
        
        # Test Tank
        tank = Tank(1, 100, 100)
        assert tank.id == 1
        assert tank.health == 5
        tank.take_damage(1)
        assert tank.health == 4
        print("  ✓ Tank creation and damage")
        
        # Test Bullet
        bullet = Bullet(100, 100, 0, 1)
        assert bullet.owner_id == 1
        bullet.update()
        assert bullet.active
        print("  ✓ Bullet creation and update")
        
        # Test GameMap
        game_map = GameMap()
        assert len(game_map.obstacles) > 0
        assert len(game_map.spawn_points) == 6
        print("  ✓ GameMap creation")
        
        print("\nAll game objects working correctly!")
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_game_state():
    """Test game state management"""
    print("\nTesting game state...")
    
    try:
        from game_state import GameState
        from config import GAME_MODE_SINGLE_PLAYER, DIFFICULTY_MEDIUM
        
        # Create game state
        state = GameState(2, GAME_MODE_SINGLE_PLAYER, DIFFICULTY_MEDIUM)
        assert state.num_players == 2
        assert len(state.tanks) == 2
        assert len(state.scores) == 2
        print("  ✓ GameState creation")
        
        # Test tank operations
        state.move_tank_forward(0)
        state.rotate_tank_clockwise(0)
        state.update()
        assert state.frame_count == 1
        print("  ✓ GameState updates")
        
        # Test firing
        state.add_bullet(0)
        assert len(state.bullets) == 1
        print("  ✓ Bullet creation in GameState")
        
        print("\nGameState working correctly!")
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_ai_controller():
    """Test AI controller"""
    print("\nTesting AI controller...")
    
    try:
        from ai_controller import AIController
        from game_objects import Tank, GameMap
        from config import DIFFICULTY_EASY, DIFFICULTY_MEDIUM, DIFFICULTY_HARD
        
        # Test AI creation with different difficulties
        for difficulty in [DIFFICULTY_EASY, DIFFICULTY_MEDIUM, DIFFICULTY_HARD]:
            tank = Tank(1, 100, 100)
            ai = AIController(tank, difficulty)
            assert ai.tank == tank
            assert ai.difficulty == difficulty
            print(f"  ✓ AIController with {difficulty} difficulty")
        
        print("\nAI controller working correctly!")
        return True
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_dependencies():
    """Test external dependencies"""
    print("\nTesting external dependencies...")
    
    try:
        import pygame
        print(f"  ✓ pygame {pygame.__version__}")
    except ImportError:
        print("  ✗ pygame not installed - run: pip install pygame")
        return False
    
    try:
        import numpy
        print(f"  ✓ numpy {numpy.__version__}")
    except ImportError:
        print("  ✗ numpy not installed - run: pip install numpy")
        return False
    
    print("\nAll dependencies installed!")
    return True


def main():
    """Run all tests"""
    print("=" * 50)
    print("TankBox Installation Test")
    print("=" * 50)
    print()
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Dependencies", test_dependencies()))
    results.append(("Game Objects", test_game_objects()))
    results.append(("Game State", test_game_state()))
    results.append(("AI Controller", test_ai_controller()))
    
    # Summary
    print()
    print("=" * 50)
    print("Test Summary")
    print("=" * 50)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    print()
    if all_passed:
        print("✓ All tests passed! TankBox is ready to play.")
        print()
        print("Run: python client/tankbox_client.py")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        print("Install dependencies: pip install -r requirements.txt")
    
    print()
    print("=" * 50)
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
