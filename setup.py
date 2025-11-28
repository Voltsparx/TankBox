"""
TankBox Setup and Installation Script
Run this before playing for the first time
"""
import subprocess
import sys
import platform
import os


def install_requirements():
    """Install Python dependencies"""
    print("Installing TankBox dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install dependencies: {e}")
        return False


def create_directories():
    """Create necessary directories"""
    dirs = ["assets/sprites", "assets/sounds"]
    for directory in dirs:
        os.makedirs(directory, exist_ok=True)
    print("✓ Directories created successfully!")


def verify_installation():
    """Verify that all dependencies are installed"""
    print("\nVerifying installation...")
    try:
        import pygame
        print(f"  ✓ pygame {pygame.__version__}")
    except ImportError:
        print("  ✗ pygame not installed")
        return False
    
    try:
        import numpy
        print(f"  ✓ numpy {numpy.__version__}")
    except ImportError:
        print("  ✗ numpy not installed")
        return False
    
    print("\nAll dependencies verified!")
    return True


def main():
    """Main setup routine"""
    print("=" * 50)
    print("TankBox - Game Installation")
    print("Author: Voltsparx")
    print("=" * 50)
    print()
    
    # Create directories
    create_directories()
    print()
    
    # Install requirements
    if not install_requirements():
        print("\nSetup failed! Please try again.")
        sys.exit(1)
    print()
    
    # Verify installation
    if not verify_installation():
        print("\nSetup failed! Please try again.")
        sys.exit(1)
    
    print()
    print("=" * 50)
    print("Setup complete! You can now run:")
    print("  - launch_client.bat  (Windows)")
    print("  - launch_server.bat  (Windows)")
    print("  - launch_client.sh   (Linux/Mac)")
    print("  - launch_server.sh   (Linux/Mac)")
    print("=" * 50)


if __name__ == "__main__":
    main()
