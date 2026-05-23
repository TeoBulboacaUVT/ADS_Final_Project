"""
Sentinel Network - Configuration Constants
Defines global constants for colors, grid sizing, and simulation speeds.
"""
# Colors
RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRID_COLOR = (50, 50, 50)
BG_COLOR = (20, 20, 20)
NODE_COLOR = (0, 255, 0)
INFECTED_COLOR = (255, 50, 50)

# Window & Grid (Optimized for 1080p)
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080
GRID_SIZE = 48 # Scaled for 1080p
FPS = 60

# Simulation Speeds
SPEED_MULTIPLIER = 1.0
GLOBAL_SPEED_SYSTEM = {
    '1': 0.1,
    '2': 0.5,
    '3': 1.0,
    '4': 5.0,
    '5': 10.0
}
