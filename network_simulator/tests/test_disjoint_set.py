"""
Unit tests for the Disjoint Set physical connectivity tracker.
"""
import unittest
from core.disjoint_set.logic import DisjointSetLogic

class TestDisjointSet(unittest.TestCase):
    def setUp(self):
        self.ds = DisjointSetLogic()
        
    def test_union_find(self):
        nodes = ['A', 'B', 'C', 'D', 'E']
        for n in nodes:
            self.ds.make_set(n)
            
        self.ds.union('A', 'B')
        self.ds.union('C', 'D')
        self.ds.union('B', 'D')
        
        # A, B, C, D should be in the same set
        self.assertEqual(self.ds.find_set('A'), self.ds.find_set('D'))
        self.assertEqual(self.ds.find_set('B'), self.ds.find_set('C'))
        
        # E should be in its own set
        self.assertNotEqual(self.ds.find_set('A'), self.ds.find_set('E'))

if __name__ == '__main__':
    unittest.main()
