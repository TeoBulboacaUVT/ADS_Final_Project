"""
Sentinel Network - Disjoint Set Logic
Implements Union-Find algorithms with Path Compression and Union by Rank.
"""

from .structure import DisjointSet
from typing import Any

class DisjointSetLogic(DisjointSet):
    def make_set(self, x: Any):
        """
        MAKE-SET(x)
        Complexity: O(1)
        """
        self.parent[x] = x
        self.rank[x] = 0

    def find_set(self, x: Any) -> Any:
        """
        FIND-SET(x)
        Complexity: O(α(n)) amortized due to Path Compression
        Two-pass implementation.
        """
        if x != self.parent[x]:
            self.parent[x] = self.find_set(self.parent[x])
        return self.parent[x]

    def union(self, x: Any, y: Any):
        """
        UNION(x, y)
        Complexity: O(α(n)) amortized
        """
        self.link(self.find_set(x), self.find_set(y))

    def link(self, x: Any, y: Any):
        """
        LINK(x, y)
        Complexity: O(1)
        Implements Union by Rank.
        """
        if x == y:
            return
        if self.rank[x] > self.rank[y]:
            self.parent[y] = x
        else:
            self.parent[x] = y
            if self.rank[x] == self.rank[y]:
                self.rank[y] += 1
