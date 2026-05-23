"""
Sentinel Network - RB Tree View
Visualizes the IP Registry (Red-Black Tree) on the screen.
"""
import pygame
from .theme import *

def draw_rb_tree(surface, tree, x_offset=0, y_offset=0, width=WINDOW_WIDTH):
    """
    Renders the Red-Black Tree hierarchical structure.
    tree: RBTree instance.
    """
    if not tree or not tree.root or tree.root == tree.NIL:
        return

    # Start recursion from the root
    _draw_rb_node(surface, tree.root, tree.NIL, width // 2 + x_offset, 60 + y_offset, width // 4)

def _draw_rb_node(surface, node, nil, x, y, spacing):
    """Recursive helper to draw nodes and connections."""
    level_height = 70
    node_radius = 18

    # Draw connections to children first (so they are behind nodes)
    for child, direction in [(node.left, -1), (node.right, 1)]:
        child_x = x + (direction * spacing)
        child_y = y + level_height
        
        # Draw line to child
        pygame.draw.line(surface, WHITE, (x, y), (child_x, child_y), 2)
        
        if child != nil:
            _draw_rb_node(surface, child, nil, child_x, child_y, spacing // 2)
        else:
            # Draw NIL sentinel
            pygame.draw.circle(surface, BLACK, (child_x, child_y), node_radius // 2)
            pygame.draw.circle(surface, WHITE, (child_x, child_y), node_radius // 2, 1)
            # Add 'NIL' text if possible, but keeping it minimalist for now

    # Draw current node
    color = RED if node.color == 'RED' else BLACK
    pygame.draw.circle(surface, color, (x, y), node_radius)
    pygame.draw.circle(surface, WHITE, (x, y), node_radius, 2)
    
    # Draw IP ID (last octet)
    text = FONT_SMALL.render(str(node.ip_id), True, WHITE)
    text_rect = text.get_rect(center=(x, y))
    surface.blit(text, text_rect)
