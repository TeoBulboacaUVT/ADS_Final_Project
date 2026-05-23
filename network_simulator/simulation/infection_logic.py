"""
Sentinel Network - Infection Logic
Calculates how a virus spreads between nodes based on algorithmic priorities.
Uses Euclidean distance for scheduling via the Min Heap.
"""

import math
from config import SPEED_MULTIPLIER

def calculate_latency(node_a, node_b):
    """
    Calculates the time delay for a virus to spread between two nodes.
    Complexity: O(1)
    Formula: Euclidean Distance / Speed Multiplier
    """
    dx = node_a.x - node_b.x
    dy = node_a.y - node_b.y
    distance = math.sqrt(dx**2 + dy**2)
    
    # Ensure at least a small delay even for adjacent nodes
    base_delay = max(distance, 0.5)
    
    return base_delay / SPEED_MULTIPLIER
