"""
Sentinel Network - Theme System
"""

import pygame
from config import *

# Initialize pygame if not already done
if not pygame.get_init():
    pygame.init()

# --- Color Palette (Cyberpunk / Sentinel Theme) ---
BG_DEEP = (10, 11, 15)
BG_SURFACE = (20, 22, 28)
BG_SURFACE_ALT = (30, 33, 42)

# Neon Accents
ACCENT_CYAN = (0, 240, 255)
ACCENT_MAGENTA = (255, 0, 180)
ACCENT_LIME = (150, 255, 0)
ACCENT_AMBER = (255, 170, 0)

# Semantic Colors
COLOR_NODE_CLEAN = (0, 180, 255)       # Cyber Blue
COLOR_NODE_INFECTED = (255, 40, 80)     # Neon Red
COLOR_NODE_QUARANTINED = (180, 0, 255) # Electric Purple
COLOR_CONNECTION = (40, 45, 60)        # Dim slate

# UI Text
TEXT_PRIMARY = (230, 235, 255)
TEXT_SECONDARY = (140, 150, 170)
TEXT_MUTED = (80, 90, 110)

# --- Typography (Scaled down by 20% for 1080p density) ---
def get_font(size, bold=False):
    # Apply 20% reduction to size
    scaled_size = int(size * 0.8)
    try:
        return pygame.font.SysFont('Segoe UI', scaled_size, bold=bold)
    except:
        return pygame.font.SysFont('Arial', scaled_size, bold=bold)

FONT_TITLE = get_font(28, True)
FONT_HEADING = get_font(20, True)
FONT_MAIN = get_font(16)
FONT_SMALL = get_font(12)
FONT_MONO = pygame.font.SysFont('Consolas', int(14 * 0.8))

# --- UI Components ---
BUTTON_BG = BG_SURFACE_ALT
BUTTON_HOVER = (45, 50, 65)
BUTTON_BORDER = (60, 70, 90)

# --- Effects ---
GLOW_RADIUS = 15
SCANLINE_ALPHA = 15
