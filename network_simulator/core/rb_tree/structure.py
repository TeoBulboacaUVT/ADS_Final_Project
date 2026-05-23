"""
Sentinel Network - Red-Black Tree Structure
Defines the Node class and the base Tree structure for managing the IP Registry.
"""

from enum import Enum
from typing import Any, Optional

class Color(Enum):
    RED = 0
    BLACK = 1

class RBNode:
    """
    Red-Black Tree Node.
    Fields: key, left, right, parent, color.
    """
    def __init__(self, key: Any = None, color: Color = Color.RED):
        self.key = key
        self.color = color #default is red because we always insert red nodes
        self.left: Optional['RBNode'] = None
        self.right: Optional['RBNode'] = None
        self.parent: Optional['RBNode'] = None

class RBTree:
    """
    Red-Black Tree container.
    Maintains the root and the NIL sentinel.
    """
    def __init__(self):
        # NIL sentinel node (Property 3: Every leaf NIL is black)
        self.NIL = RBNode(key=None, color=Color.BLACK)
        self.NIL.left = self.NIL
        self.NIL.right = self.NIL
        self.NIL.parent = self.NIL
        self.root = self.NIL
