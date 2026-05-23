"""
Sentinel Network - Disjoint Set Structure
Defines the structure for physical connectivity management.
"""

from typing import Dict, Any

class DisjointSet:
    """
    Disjoint Set container.
    Maintains parent pointers and ranks for each element.
    """
    def __init__(self):
        self.parent: Dict[Any, Any] = {}
        self.rank: Dict[Any, int] = {}
