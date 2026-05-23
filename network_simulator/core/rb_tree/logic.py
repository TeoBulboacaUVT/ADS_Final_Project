"""
Sentinel Network - Red-Black Tree Logic
Implements the core algorithms for the IP Registry.
"""

from .structure import RBTree, RBNode, Color

class RBTreeLogic(RBTree):
    def left_rotate(self, x: RBNode):
        """
        LeftRotate(T, x)
        Complexity: O(1)
        """
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def right_rotate(self, y: RBNode):
        """
        RightRotate(T, y)
        Complexity: O(1)
        """
        x = y.left
        y.left = x.right
        if x.right != self.NIL:
            x.right.parent = y
        x.parent = y.parent
        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        x.right = y
        y.parent = x

    def insert(self, key: Any):
        """
        RB-Insert(T, z)
        Complexity: O(log n)
        """
        z = RBNode(key=key, color=Color.RED)
        y = self.NIL
        x = self.root
        while x != self.NIL:
            y = x
            if z.key < x.key:
                x = x.left
            else:
                x = x.right
        z.parent = y
        if y == self.NIL:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z
        z.left = self.NIL
        z.right = self.NIL
        z.color = Color.RED
        self._insert_fixup(z)

    def _insert_fixup(self, z: RBNode):
        """
        RB-Insert-Fixup(T, z)
        Complexity: O(log n)
        """
        while z.parent.color == Color.RED:
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right  # uncle
                if y.color == Color.RED:
                    # Case 1: uncle is RED
                    z.parent.color = Color.BLACK # parent becomes black
                    y.color = Color.BLACK # uncle becomes black
                    z.parent.parent.color = Color.RED # grandparent becomes red
                    z = z.parent.parent # move up the tree
                else:
                    if z == z.parent.right:
                        # Case 2: Uncle is BLACK, z is right child
                        z = z.parent # move up the tree
                        self.left_rotate(z)
                    # Case 3: Uncle is BLACK, z is left child
                    z.parent.color = Color.BLACK # parent becomes black
                    z.parent.parent.color = Color.RED # grandparent becomes red
                    self.right_rotate(z.parent.parent) # rotate
            else:
                # Symmetrical case
                y = z.parent.parent.left  # uncle
                if y.color == Color.RED:
                    # Case 1
                    z.parent.color = Color.BLACK
                    y.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        # Case 2
                        z = z.parent
                        self.right_rotate(z)
                    # Case 3
                    z.parent.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    self.left_rotate(z.parent.parent)
        self.root.color = Color.BLACK

    def delete(self, z: RBNode):
        """
        RB-Delete(T, z)
        Complexity: O(log n)
        """
        if z.left == self.NIL or z.right == self.NIL:
            y = z
        else:
            y = self.successor(z)
        
        if y.left != self.NIL:
            x = y.left
        else:
            x = y.right
        
        x.parent = y.parent
        
        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x
        
        if y != z:
            z.key = y.key
            # In a real app, copy satellite data here
        
        if y.color == Color.BLACK:
            self._delete_fixup(x)
        
        return y

    def _delete_fixup(self, x: RBNode):
        """
        RB-Delete-Fixup(T, x)
        Complexity: O(log n)
        """
        while x != self.root and x.color == Color.BLACK:
            if x == x.parent.left:
                w = x.parent.right  # sibling
                if w.color == Color.RED:
                    # Case 1: Sibling is RED
                    w.color = Color.BLACK
                    x.parent.color = Color.RED
                    self.left_rotate(x.parent)
                    w = x.parent.right
                if w.left.color == Color.BLACK and w.right.color == Color.BLACK:
                    # Case 2: Sibling and both children are BLACK
                    w.color = Color.RED
                    x = x.parent
                else:
                    if w.right.color == Color.BLACK:
                        # Case 3: Sibling is BLACK, left child RED, right child BLACK
                        w.left.color = Color.BLACK
                        w.color = Color.RED
                        self.right_rotate(w)
                        w = x.parent.right
                    # Case 4: Sibling is BLACK, right child RED
                    w.color = x.parent.color
                    x.parent.color = Color.BLACK
                    w.right.color = Color.BLACK
                    self.left_rotate(x.parent)
                    x = self.root
            else:
                # Symmetrical case
                w = x.parent.left
                if w.color == Color.RED:
                    w.color = Color.BLACK
                    x.parent.color = Color.RED
                    self.right_rotate(x.parent)
                    w = x.parent.left
                if w.right.color == Color.BLACK and w.left.color == Color.BLACK:
                    w.color = Color.RED
                    x = x.parent
                else:
                    if w.left.color == Color.BLACK:
                        w.right.color = Color.BLACK
                        w.color = Color.RED
                        self.left_rotate(w)
                        w = x.parent.left
                    w.color = x.parent.color
                    x.parent.color = Color.BLACK
                    w.left.color = Color.BLACK
                    self.right_rotate(x.parent)
                    x = self.root
        x.color = Color.BLACK

    def successor(self, x: RBNode) -> RBNode:
        """
        Tree-Successor(x)
        Complexity: O(log n)
        """
        if x.right != self.NIL:
            return self.minimum(x.right)
        y = x.parent
        while y != self.NIL and x == y.right:
            x = y
            y = y.parent
        return y

    def minimum(self, x: RBNode) -> RBNode:
        """
        Tree-Minimum(x)
        Complexity: O(log n)
        """
        while x.left != self.NIL:
            x = x.left
        return x

    def search(self, key: Any) -> RBNode:
        """
        Tree-Search(x, k)
        Complexity: O(log n)
        """
        x = self.root
        while x != self.NIL and key != x.key:
            if key < x.key:
                x = x.left
            else:
                x = x.right
        return x

    def range_search(self, min_key: Any, max_key: Any) -> list[RBNode]:
        """
        Returns all nodes with keys in range [min_key, max_key].
        Complexity: O(log n + k) where k is the number of nodes in range.
        Prunes branches that cannot contain keys in the range.
        """
        results = []
        self._range_search_helper(self.root, min_key, max_key, results)
        return results

    def _range_search_helper(self, node: RBNode, min_key: Any, max_key: Any, results: list):
        if node == self.NIL:
            return
        
        # If node.key is greater than min, left subtree might have keys in range
        if node.key > min_key:
            self._range_search_helper(node.left, min_key, max_key, results)
            
        # If node.key is in range, add it
        if min_key <= node.key <= max_key:
            results.append(node)
            
        # If node.key is less than max, right subtree might have keys in range
        if node.key < max_key:
            self._range_search_helper(node.right, min_key, max_key, results)
