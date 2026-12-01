"""
Binary Tree — Full Class Implementation
Insert (BFS level-order), Search, Height, Count, Display

Time: O(n) most operations
Space: O(n)
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BinaryTree:
    """
    Binary Tree class — BFS level-order insert.
    Har nayi value ko pehli available position pe daalo
    (left to right, level by level).

    Visual insert order:
      insert(1) →      1
      insert(2) →    1
                    /
                   2
      insert(3) →    1
                    / \
                   2   3
      insert(4) →    1
                    / \
                   2   3
                  /
                 4
    """

    def __init__(self):
        self.root = None

    # ----------------------------------------
    # INSERT (BFS level-order)
    # ----------------------------------------

    def insert(self, val):
        """
        Pehli available (None) position pe insert karo.
        Level-order traversal se dhundhte hain.
        Time: O(n)
        """
        new_node = TreeNode(val)
        if not self.root:
            self.root = new_node
            return

        q = deque([self.root])
        while q:
            node = q.popleft()
            if not node.left:
                node.left = new_node
                return
            else:
                q.append(node.left)
            if not node.right:
                node.right = new_node
                return
            else:
                q.append(node.right)

    # ----------------------------------------
    # SEARCH (BFS)
    # ----------------------------------------

    def search(self, val):
        """
        Level-order se value dhundo.
        Return True/False.
        Time: O(n)
        """
        if not self.root:
            return False
        q = deque([self.root])
        while q:
            node = q.popleft()
            if node.val == val:
                return True
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        return False

    # ----------------------------------------
    # HEIGHT
    # ----------------------------------------

    def height(self):
        """Max depth (edges). Empty = -1, single = 0. Time: O(n)"""
        def _height(node):
            if not node:
                return -1
            return 1 + max(_height(node.left), _height(node.right))
        return _height(self.root)

    # ----------------------------------------
    # COUNT NODES
    # ----------------------------------------

    def count_nodes(self):
        def _count(node):
            if not node: return 0
            return 1 + _count(node.left) + _count(node.right)
        return _count(self.root)

    # ----------------------------------------
    # COUNT LEAVES
    # ----------------------------------------

    def count_leaves(self):
        def _leaves(node):
            if not node: return 0
            if not node.left and not node.right: return 1
            return _leaves(node.left) + _leaves(node.right)
        return _leaves(self.root)

    # ----------------------------------------
    # IS EMPTY
    # ----------------------------------------

    def is_empty(self):
        return self.root is None

    # ----------------------------------------
    # DISPLAY (level-order)
    # ----------------------------------------

    def display(self):
        """Level-by-level print karo."""
        if not self.root:
            print("Tree: [empty]")
            return
        q = deque([self.root])
        level = 0
        while q:
            size = len(q)
            level_vals = []
            for _ in range(size):
                node = q.popleft()
                level_vals.append(node.val)
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            print(f"  Level {level}: {level_vals}")
            level += 1

    # ----------------------------------------
    # INORDER (L → Root → R)
    # ----------------------------------------

    def inorder(self):
        result = []
        def _in(node):
            if not node: return
            _in(node.left)
            result.append(node.val)
            _in(node.right)
        _in(self.root)
        return result


# ============================================
# TESTS
# ============================================

print("--- BinaryTree Class ---")
bt = BinaryTree()
print("Empty?", bt.is_empty())   # True

for v in [1, 2, 3, 4, 5, 6, 7]:
    bt.insert(v)

print("\nLevel-order display:")
bt.display()
#   Level 0: [1]
#   Level 1: [2, 3]
#   Level 2: [4, 5, 6, 7]

print("\nHeight:", bt.height())          # 2
print("Count nodes:", bt.count_nodes()) # 7
print("Count leaves:", bt.count_leaves())# 4 (4,5,6,7)

print("\nSearch 5:", bt.search(5))   # True
print("Search 9:", bt.search(9))   # False

print("\nInorder:", bt.inorder())   # [4,2,5,1,6,3,7]
