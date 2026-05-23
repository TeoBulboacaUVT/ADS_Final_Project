"""
Sentinel Network - Internals View
Visualizes the Red-Black Tree and Min-Heap structures in a side panel.
"""
import pygame
from .theme import *
from .ui_components import draw_panel
from core.rb_tree.structure import Color as RBColor

class InternalsView:
    def __init__(self, rect):
        self.rect = rect
        self.panel_title = "SYSTEM INTERNALS"

    def draw(self, surface, registry, events):
        """Main draw call for the internals panel."""
        draw_panel(surface, self.rect, self.panel_title)
        
        # Sub-panels for RB-Tree and Min-Heap
        # Split the remaining space after title
        content_y = self.rect.y + 80
        content_h = (self.rect.height - 120) // 2
        
        rb_rect = pygame.Rect(self.rect.x + 20, content_y, self.rect.width - 40, content_h)
        heap_rect = pygame.Rect(self.rect.x + 20, rb_rect.bottom + 40, self.rect.width - 40, content_h)
        
        self._draw_rb_tree(surface, rb_rect, registry)
        self._draw_min_heap(surface, heap_rect, events)

    def _draw_rb_tree(self, surface, rect, tree):
        # Header
        label = FONT_HEADING.render("IP REGISTRY (RB-TREE)", True, TEXT_SECONDARY)
        surface.blit(label, (rect.x, rect.y - 25))
        
        if tree.root == tree.NIL:
            empty_msg = FONT_MAIN.render("DATABASE EMPTY", True, TEXT_MUTED)
            surface.blit(empty_msg, (rect.centerx - empty_msg.get_width()//2, rect.centery - 10))
            return

        # Render tree hierarchy
        # Starting with a generous x_offset
        self._draw_rb_node(surface, tree.root, rect.centerx, rect.y + 30, rect.width // 4, 50, tree.NIL)

    def _draw_rb_node(self, surface, node, x, y, x_offset, y_offset, nil):
        if node == nil:
            return

        # Child connections
        if node.left != nil:
            pygame.draw.line(surface, BUTTON_BORDER, (x, y), (x - x_offset, y + y_offset), 1)
            self._draw_rb_node(surface, node.left, x - x_offset, y + y_offset, x_offset // 2, y_offset, nil)
        
        if node.right != nil:
            pygame.draw.line(surface, BUTTON_BORDER, (x, y), (x + x_offset, y + y_offset), 1)
            self._draw_rb_node(surface, node.right, x + x_offset, y + y_offset, x_offset // 2, y_offset, nil)

        # Node Styling
        # True CLRS colors: Red or Black
        fill_color = (180, 20, 40) if node.color == RBColor.RED else (15, 15, 20)
        border_color = (255, 50, 80) if node.color == RBColor.RED else (100, 110, 130)
        
        # Glow for red nodes
        if node.color == RBColor.RED:
            s = pygame.Surface((40, 40), pygame.SRCALPHA)
            pygame.draw.circle(s, (255, 50, 80, 60), (20, 20), 18)
            surface.blit(s, (x - 20, y - 20))

        pygame.draw.circle(surface, fill_color, (x, y), 14)
        pygame.draw.circle(surface, border_color, (x, y), 14, 2)
        
        # Key Label
        key_txt = FONT_SMALL.render(str(node.key), True, TEXT_PRIMARY)
        surface.blit(key_txt, key_txt.get_rect(center=(x, y)))

    def _draw_min_heap(self, surface, rect, heap):
        # Header
        label = FONT_HEADING.render("EVENT QUEUE (MIN-HEAP)", True, TEXT_SECONDARY)
        surface.blit(label, (rect.x, rect.y - 25))
        
        if not heap.A:
            empty_msg = FONT_MAIN.render("NO PENDING EVENTS", True, TEXT_MUTED)
            surface.blit(empty_msg, (rect.centerx - empty_msg.get_width()//2, rect.centery - 10))
            return

        # Render heap as a tree structure
        self._draw_heap_node(surface, heap.A, 0, rect.centerx, rect.y + 30, rect.width // 4, 50)

    def _draw_heap_node(self, surface, array, i, x, y, x_offset, y_offset):
        if i >= len(array) or y > self.rect.bottom - 20:
            return

        l = 2 * i + 1
        r = 2 * i + 2
        
        if l < len(array):
            pygame.draw.line(surface, BUTTON_BORDER, (x, y), (x - x_offset, y + y_offset), 1)
            self._draw_heap_node(surface, array, l, x - x_offset, y + y_offset, x_offset // 2, y_offset)
        
        if r < len(array):
            pygame.draw.line(surface, BUTTON_BORDER, (x, y), (x + x_offset, y + y_offset), 1)
            self._draw_heap_node(surface, array, r, x + x_offset, y + y_offset, x_offset // 2, y_offset)

        # Node Styling
        pygame.draw.circle(surface, BG_SURFACE_ALT, (x, y), 13)
        pygame.draw.circle(surface, ACCENT_AMBER, (x, y), 13, 1)
        
        # Display value (Uses __str__ which returns target_id for InfectionEvents)
        val = array[i]
        display_str = str(val)
            
        txt = FONT_SMALL.render(display_str, True, ACCENT_AMBER)
        surface.blit(txt, txt.get_rect(center=(x, y)))
