"""
Sentinel Network - Grid View
"""
import pygame
import math
from .theme import *
from config import WINDOW_WIDTH, WINDOW_HEIGHT, GRID_SIZE

def draw_grid(surface):
    surface.fill(BG_DEEP)

    # Grid lines
    for x in range(0, WINDOW_WIDTH, GRID_SIZE):
        pygame.draw.line(surface, (30, 32, 40), (x, 0), (x, WINDOW_HEIGHT), 1)
    for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
        pygame.draw.line(surface, (30, 32, 40), (0, y), (WINDOW_WIDTH, y), 1)
        
    # Subtle Scanlines
    for y in range(0, WINDOW_HEIGHT, 4):
        s = pygame.Surface((WINDOW_WIDTH, 1))
        s.set_alpha(SCANLINE_ALPHA)
        s.fill((0, 0, 0))
        surface.blit(s, (0, y))

def draw_nodes(surface, nodes):
    """
    Renders computer nodes with neon effects and IP labels.
    """
    for node in nodes:
        center_x = node.x * GRID_SIZE + GRID_SIZE // 2
        center_y = node.y * GRID_SIZE + GRID_SIZE // 2
        
        # Determine base color
        if node.status == 'INFECTED':
            base_color = COLOR_NODE_INFECTED
        elif node.status == 'QUARANTINED':
            base_color = COLOR_NODE_QUARANTINED
        else:
            base_color = COLOR_NODE_CLEAN
            
        # Draw Glow
        glow_surf = pygame.Surface((GRID_SIZE * 2, GRID_SIZE * 2), pygame.SRCALPHA)
        for r in range(GLOW_RADIUS, 0, -2):
            alpha = int(100 * (1 - r / GLOW_RADIUS))
            pygame.draw.circle(glow_surf, (*base_color, alpha), (GRID_SIZE, GRID_SIZE), (GRID_SIZE // 3) + r)
        surface.blit(glow_surf, (center_x - GRID_SIZE, center_y - GRID_SIZE))
        
        # Core Node
        pygame.draw.circle(surface, BG_SURFACE, (center_x, center_y), GRID_SIZE // 3)
        pygame.draw.circle(surface, base_color, (center_x, center_y), GRID_SIZE // 3, 2)
        
        # Inner detail
        pygame.draw.circle(surface, base_color, (center_x, center_y), 4)
        
        # IP Label (192.1.1.ID)
        ip_text = f"192.1.1.{node.id}"
        label = FONT_SMALL.render(ip_text, True, TEXT_SECONDARY)
        surface.blit(label, (center_x - label.get_width() // 2, center_y + GRID_SIZE // 2 + 5))

def draw_connections(surface, links, nodes_dict, events=None, current_time=0.0):
    """
    Renders physical cables and animated infection spreads.
    """
    # 1. Draw Physical Topology
    for id1, id2 in links:
        n1, n2 = nodes_dict[id1], nodes_dict[id2]
        start = (n1.x * GRID_SIZE + GRID_SIZE // 2, n1.y * GRID_SIZE + GRID_SIZE // 2)
        end = (n2.x * GRID_SIZE + GRID_SIZE // 2, n2.y * GRID_SIZE + GRID_SIZE // 2)
        
        # Base cable
        pygame.draw.aaline(surface, COLOR_CONNECTION, start, end, 1)
        pygame.draw.line(surface, (35, 40, 50), start, end, 1)

    # 2. Draw Traveling Infections (Dynamic Animation)
    if events:
        for event in events.A:
            # We only animate SPREAD events
            # Calculate progress: (current_time - start_time) / latency
            latency = event.time - event.start_time
            if latency <= 0: continue
            
            progress = (current_time - event.start_time) / latency
            progress = max(0.0, min(1.0, progress))
            
            s_node = nodes_dict[event.source_id]
            t_node = nodes_dict[event.target_id]
            
            p1 = (s_node.x * GRID_SIZE + GRID_SIZE // 2, s_node.y * GRID_SIZE + GRID_SIZE // 2)
            p2 = (t_node.x * GRID_SIZE + GRID_SIZE // 2, t_node.y * GRID_SIZE + GRID_SIZE // 2)
            
            # Target point based on progress
            p_target = (
                p1[0] + (p2[0] - p1[0]) * progress,
                p1[1] + (p2[1] - p1[1]) * progress
            )
            
            # NEON GLOW EFFECT (Multiple translucent lines)
            for width, alpha in [(6, 30), (4, 60), (2, 100)]:
                glow_color = (*COLOR_NODE_INFECTED, alpha)
                s = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
                pygame.draw.line(s, glow_color, p1, p_target, width)
                surface.blit(s, (0, 0))
            
            # Core line
            pygame.draw.aaline(surface, WHITE, p1, p_target)

def draw_timer(surface, current_time):
    """Draws a 'T 00:00' counter in the top-left corner."""
    minutes = int(current_time // 60)
    seconds = int(current_time % 60)
    time_str = f"T {minutes:02d}:{seconds:02d}"
    
    # Background for contrast
    bg_rect = pygame.Rect(20, 20, 120, 40)
    pygame.draw.rect(surface, BG_SURFACE, bg_rect, border_radius=5)
    pygame.draw.rect(surface, ACCENT_CYAN, bg_rect, 1, border_radius=5)
    
    txt = FONT_HEADING.render(time_str, True, ACCENT_CYAN)
    surface.blit(txt, (bg_rect.centerx - txt.get_width()//2, bg_rect.centery - txt.get_height()//2))

def draw_scanner(surface, scan_x):
    """Draws a vertical neon-cyan sweeping line with a trailing glow."""
    scan_color = ACCENT_CYAN
    height = surface.get_height()
    
    # Draw trailing glow (gradient)
    glow_width = 100
    for i in range(glow_width):
        alpha = int(80 * (1 - i / glow_width))
        s = pygame.Surface((1, height), pygame.SRCALPHA)
        s.fill((*scan_color, alpha))
        surface.blit(s, (scan_x - i, 0))
        
    # Main scanner line
    pygame.draw.line(surface, WHITE, (scan_x, 0), (scan_x, height), 1)
    pygame.draw.line(surface, scan_color, (scan_x - 1, 0), (scan_x - 1, height), 2)
    
    # Top/Bottom indicators
    pygame.draw.circle(surface, scan_color, (int(scan_x), 0), 4)
    pygame.draw.circle(surface, scan_color, (int(scan_x), height), 4)
