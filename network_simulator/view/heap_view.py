"""
Sentinel Network - Heap View
Visualizes the Event Priority Queue (Min Heap).
"""
import pygame
from .theme import *

def draw_min_heap(surface, heap_obj, x_offset=0, y_offset=400, width=WINDOW_WIDTH):
    """
    Visualizes the Min-Heap as a complete binary tree.
    heap_obj: MinHeap instance with a .heap list.
    """
    heap = heap_obj.heap
    if not heap:
        return

    node_radius = 15
    level_height = 60
    
    def get_pos(idx):
        if idx == 0:
            return width // 2 + x_offset, 50 + y_offset
        
        parent_idx = (idx - 1) // 2
        px, py = get_pos(parent_idx)
        
        level = (idx + 1).bit_length() - 1
        depth_in_level = idx - (2**level - 1)
        nodes_in_level = 2**level
        
        # Calculate x based on level and position in level
        level_width = width // (2**level)
        x = (depth_in_level * level_width) + (level_width // 2) + x_offset
        y = (level * level_height) + 50 + y_offset
        return x, y

    for i in range(len(heap)):
        x, y = get_pos(i)
        
        # Draw connection to parent
        if i > 0:
            px, py = get_pos((i - 1) // 2)
            pygame.draw.line(surface, WHITE, (x, y), (px, py), 1)

        # Draw node
        pygame.draw.circle(surface, NODE_COLOR, (x, y), node_radius)
        pygame.draw.circle(surface, WHITE, (x, y), node_radius, 1)
        
        # Draw value (event priority/time)
        # Assuming heap elements are Event objects or comparable with a .priority
        val = getattr(heap[i], 'priority', str(heap[i]))
        text = FONT_SMALL.render(str(val), True, BLACK)
        text_rect = text.get_rect(center=(x, y))
        surface.blit(text, text_rect)
