"""
Sentinel Network - Min-Heap Logic
"""

from .structure import MinHeap
from typing import Any

class MinHeapLogic(MinHeap):
    def parent(self, i: int) -> int:
        """Complexity: O(1)"""
        return (i - 1) // 2

    def left(self, i: int) -> int:
        """Complexity: O(1)"""
        return 2 * i + 1

    def right(self, i: int) -> int:
        """Complexity: O(1)"""
        return 2 * i + 2

    def min_heapify(self, i: int):
        """
        MIN-HEAPIFY(A, i)
        Complexity: O(log n)
        """
        l = self.left(i)
        r = self.right(i)
        if l < len(self.A) and self.A[l] < self.A[i]:
            smallest = l
        else:
            smallest = i
        
        if r < len(self.A) and self.A[r] < self.A[smallest]:
            smallest = r
            
        if smallest != i:
            self.A[i], self.A[smallest] = self.A[smallest], self.A[i]
            self.min_heapify(smallest)

    def extract_min(self) -> Any:
        """
        HEAP-EXTRACT-MIN(A)
        Complexity: O(log n)
        """
        if len(self.A) < 1:
            raise IndexError("Heap underflow")
        min_val = self.A[0]
        self.A[0] = self.A[len(self.A) - 1]
        self.A.pop()
        self.min_heapify(0)
        return min_val

    def decrease_key(self, i: int, key: Any):
        """
        HEAP-DECREASE-KEY(A, i, key)
        Complexity: O(log n)
        """
        if key > self.A[i]:
            raise ValueError("New key is greater than current key")
        self.A[i] = key
        while i > 0 and self.A[self.parent(i)] > self.A[i]:
            p = self.parent(i)
            self.A[i], self.A[p] = self.A[p], self.A[i]
            i = p

    def insert(self, key: Any):
        """
        MIN-HEAP-INSERT(A, key)
        Complexity: O(log n)
        """
        # Using a very large value for initial placeholder to allow decrease_key
        self.A.append(float('inf'))
        self.decrease_key(len(self.A) - 1, key)

    def build_min_heap(self, array: list):
        """
        BUILD-MIN-HEAP(A)
        Complexity: O(n)
        """
        self.A = array
        for i in range(len(self.A) // 2 - 1, -1, -1):
            self.min_heapify(i)

    def peek(self) -> Any:
        """
        Returns the minimum element (the root of the heap).
        Complexity: O(1)
        """
        if len(self.A) < 1:
            return None
        return self.A[0]
