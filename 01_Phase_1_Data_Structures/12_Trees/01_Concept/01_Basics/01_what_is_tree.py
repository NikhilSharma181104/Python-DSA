"""
Tree — What is it?
Hierarchical data structure, TreeNode class, helpers, basic properties

Time: O(n) general operations, O(log n) BST
Space: O(n)
"""

from collections import deque

# ============================================
# TREENODE CLASS
# ============================================

"""
Tree ka building block = TreeNode

Node mein hota hai:
  - val  : actual data
  - left : left child (None if no left child)
  - right: right child (None if no right child)

Visual:

       val
      /   \
   left  right

Example tree:
         1
        / \
       2   3
      / \
     4   5

  root = TreeNode(1)
  root.left = TreeNode(2)
  root.right = TreeNode(3)
  root.left.left = TreeNode(4)
  root.left.right = TreeNode(5)
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


# ============================================
# HELPER: list → tree (BFS-based)
# ============================================

def list_to_tree(vals):
    """
    Level-order list se tree banao.
    None = missing node.

    [1, 2, 3, None, None, 4, 5]  →

           1
          / \
         2   3
            / \
           4   5

    Time: O(n), Space: O(n)
    """
    if not vals or vals[0] is None:
        return None

    root = TreeNode(vals[0])
    q = deque([root])
    i = 1

    while q and i < len(vals):
        node = q.popleft() # Remove element from queue

        # Left child
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1

        # Right child
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1

    return root

print("--- Build Tree from List ---")
root = list_to_tree([1, 2, 3, None, None, 4, 5])


# ============================================
# HELPER: tree → list (level-order)
# ============================================

def tree_to_list(root):
    """
    Tree ko level-order list mein convert karo.
    None = missing node (trailing Nones strip hote hain).

    Time: O(n), Space: O(n)
    """
    if not root:
        return []

    result = []
    q = deque([root])

    while q:
        node = q.popleft()
        if node:
            result.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            result.append(None)

    # Trailing Nones remove karo
    while result and result[-1] is None:
        result.pop()

    return result

print("Tree as list:", tree_to_list(root))   # [1, 2, 3, None, None, 4, 5]


# ============================================
# HELPER: print tree visually
# ============================================

def print_tree(root, level=0, prefix="Root: "):
    """
    Tree ko sideways print karo.
    (Right subtree upar, Left subtree neeche)
    """
    if not root:
        print(" " * (level * 6) + prefix + "None")
        return

    print(" " * (level * 6) + prefix + str(root.val))
    if root.left or root.right:
        if root.left:
            print_tree(root.left, level + 1, "L--- ")
        else:
            print(" " * ((level + 1) * 6) + "L--- None")
        if root.right:
            print_tree(root.right, level + 1, "R--- ")
        else:
            print(" " * ((level + 1) * 6) + "R--- None")

print("\n--- Print Tree ---")
print_tree(root)
root2 = TreeNode(None)
print_tree(root2)  # Only root = None
#    1
#   / \
#  2   3
#     / \
#    4   5


# ============================================
# BASIC PROPERTIES
# ============================================

def height(root):
    """
    Longest path from root to any leaf (in edges).
    Bottom-up: 1 + max(left_height, right_height)
    Empty tree: -1 (ya 0 depending on convention)
    Single node: 0

    Time: O(n), Space: O(h) — h = height
    """
    if not root:
        return -1
    return 1 + max(height(root.left), height(root.right))


def count_nodes(root):
    """Total nodes count. Time: O(n)"""
    if not root:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


def count_leaves(root):
    """Leaf nodes count (no children). Time: O(n)"""
    if not root:
        return 0
    if not root.left and not root.right:
        return 1
    return count_leaves(root.left) + count_leaves(root.right)


def depth(root, target, d=0):
    """
    Depth of a node = edges from root to that node.
    Root ka depth = 0.
    Time: O(n)
    """
    if not root:
        return -1
    if root.val == target:
        return d
    left = depth(root.left, target, d + 1)
    if left != -1:
        return left
    return depth(root.right, target, d + 1)


# ============================================
# TESTS
# ============================================

print("\n--- Basic Properties ---")
print("Height:       ", height(root))          # 2
print("Count nodes:  ", count_nodes(root))     # 5
print("Count leaves: ", count_leaves(root))    # 3  (2,4,5)
print("Depth of 4:   ", depth(root, 4))        # 2
print("Depth of 1:   ", depth(root, 1))        # 0 (root)
print("Depth of 99:  ", depth(root, 99))       # -1 (not found)

print("\n--- Edge Cases ---")
empty = list_to_tree([])
print("Empty tree height:", height(empty))         # -1
print("Single node height:", height(TreeNode(5)))  # 0
