"""
Sentinel Network - UI Components
"""
import pygame
from .theme import *
from config import WINDOW_WIDTH, WINDOW_HEIGHT

def draw_button(surface, rect, text, is_hovered=False):
    """Renders a button with neon border and hover effect."""
    bg_color = BUTTON_HOVER if is_hovered else BUTTON_BG
    border_color = ACCENT_CYAN if is_hovered else BUTTON_BORDER
    
    # Outer glow if hovered
    if is_hovered:
        glow_rect = rect.inflate(4, 4)
        pygame.draw.rect(surface, (*ACCENT_CYAN, 50), glow_rect, border_radius=10, width=2)
        
    pygame.draw.rect(surface, bg_color, rect, border_radius=8)
    pygame.draw.rect(surface, border_color, rect, width=2, border_radius=8)
    
    text_surf = FONT_HEADING.render(text, True, TEXT_PRIMARY)
    text_rect = text_surf.get_rect(center=rect.center)
    surface.blit(text_surf, text_rect)

def draw_panel(surface, rect, title):
    """Renders a glassmorphic side panel with a title."""
    # Glass effect background
    glass = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    pygame.draw.rect(glass, (20, 25, 40, 200), (0, 0, rect.width, rect.height), border_radius=12)
    surface.blit(glass, rect.topleft)
    
    # Border
    pygame.draw.rect(surface, (60, 70, 100), rect, width=2, border_radius=12)
    
    # Title
    title_surf = FONT_TITLE.render(title, True, ACCENT_CYAN)
    surface.blit(title_surf, (rect.x + 20, rect.y + 20))
    pygame.draw.line(surface, (60, 70, 100), (rect.x + 20, rect.y + 60), (rect.x + rect.width - 20, rect.y + 60), 2)

def draw_status_bar(surface, text, admin_enabled=False):
    """Renders a status bar at the bottom with integrated keybindings and admin status."""
    bar_rect = pygame.Rect(0, WINDOW_HEIGHT - 40, WINDOW_WIDTH, 40)
    pygame.draw.rect(surface, BG_DEEP, bar_rect)
    pygame.draw.line(surface, BUTTON_BORDER, (0, WINDOW_HEIGHT - 40), (WINDOW_WIDTH, WINDOW_HEIGHT - 40), 1)
    
    # Left Side: System Status
    status_text = FONT_MAIN.render(f"SYSTEM STATUS: {text}", True, ACCENT_LIME)
    surface.blit(status_text, (25, WINDOW_HEIGHT - 32))
    
    # Admin Mode Status
    admin_label = "ADMIN MODE: ON" if admin_enabled else "ADMIN MODE: OFF"
    admin_color = ACCENT_CYAN if admin_enabled else TEXT_MUTED
    admin_surf = FONT_MAIN.render(admin_label, True, admin_color)
    surface.blit(admin_surf, (status_text.get_width() + 60, WINDOW_HEIGHT - 32))
    
    # Right Side: Keybindings
    keys_text = "[L-CLICK] Deploy/Connect  [R-CLICK] Infect  [Q] Quarantine  [C] Clean  [A] Admin  [1-5] Speed"
    keys_surf = FONT_SMALL.render(keys_text, True, TEXT_SECONDARY)
    keys_rect = keys_surf.get_rect(midright=(WINDOW_WIDTH - 25, WINDOW_HEIGHT - 20))
    surface.blit(keys_surf, keys_rect)
