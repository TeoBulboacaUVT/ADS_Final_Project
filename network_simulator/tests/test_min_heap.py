"""
Unit tests for the Min Heap Event Priority Queue.
"""
import unittest
from core.min_heap.logic import MinHeapLogic

class TestMinHeap(unittest.TestCase):
    def setUp(self):
        self.heap = MinHeapLogic()
        
    def test_push_pop(self):
        values = [50, 10, 30, 20, 40]
        for v in values:
            self.heap.insert(v)
        
        sorted_vals = []
        while len(self.heap.A) > 0:
            sorted_vals.append(self.heap.extract_min())
            
        self.assertEqual(sorted_vals, sorted(values))

    def test_build_heap(self):
        values = [50, 10, 30, 20, 40]
        self.heap.build_min_heap(values[:])
        
        sorted_vals = []
        while len(self.heap.A) > 0:
            sorted_vals.append(self.heap.extract_min())
            
        self.assertEqual(sorted_vals, sorted(values))
