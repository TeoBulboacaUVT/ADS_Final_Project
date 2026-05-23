"""
Unit tests for the Red-Black Tree IP Registry.
"""
import unittest
from core.rb_tree.logic import RBTreeLogic

class TestRBTree(unittest.TestCase):
    def setUp(self):
        self.tree = RBTreeLogic()
        
    def test_insertion(self):
        keys = [10, 20, 30, 15, 25]
        for k in keys:
            self.tree.insert(k)
        
        # Verify root is black
        self.assertEqual(self.tree.root.color.name, 'BLACK')
        
        # Verify search
        for k in keys:
            node = self.tree.search(k)
            self.assertIsNot(node, self.tree.NIL)
            self.assertEqual(node.key, k)

    def test_deletion(self):
        keys = [10, 20, 30, 15, 25]
        for k in keys:
            self.tree.insert(k)
        
        node = self.tree.search(20)
        self.tree.delete(node)
        
        self.assertIs(self.tree.search(20), self.tree.NIL)
        self.assertIsNot(self.tree.search(10), self.tree.NIL)
