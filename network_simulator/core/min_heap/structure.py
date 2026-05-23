"""
Sentinel Network - Min-Heap Structure
Defines the base structure for the Event Priority Queue.
"""

from typing import List, Any

class InfectionEvent:
    """
    InfectionEvent object for the timeline Minheap.
    Sorted by time, but displays target_id in UI.
    Elements are stored as (time, node_id).
    """
    def __init__(self, time: float, target_id: int, source_id: int, start_time: float = 0.0):
        self.time = time
        self.target_id = target_id
        self.source_id = source_id
        self.start_time = start_time

    def __lt__(self, other):
        if isinstance(other, (int, float)):
            return self.time < other
        return self.time < other.time

    def __gt__(self, other):
        if isinstance(other, (int, float)):
            return self.time > other
        return self.time > other.time

    def __le__(self, other):
        if isinstance(other, (int, float)):
            return self.time <= other
        return self.time <= other.time

    def __ge__(self, other):
        if isinstance(other, (int, float)):
            return self.time >= other
        return self.time >= other.time

    def __str__(self):
        return str(self.target_id)

class MinHeap:
    """
    Min-Heap container.
    Maintains elements in a list A.
    """
    def __init__(self):
        self.A: List[Any] = []
