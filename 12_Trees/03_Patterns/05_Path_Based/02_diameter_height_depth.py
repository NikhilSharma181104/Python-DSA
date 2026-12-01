"""
Diameter, Height, and Depth of a Binary Tree
LeetCode 543 — https://leetcode.com/problems/diameter-of-binary-tree/

Three related concepts:
  Height: edges from a node to the deepest leaf below it
  Depth:  edges from root to a given node
  Diameter: longest path between any two nodes (may not pass through root)

Input:  [1, 2, 3, 4, 5]
Diameter Output: 3  (path: 4→2→1→3 or 5→2→1→3)

Time: O(n), Space: O(h)
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

def list_to_tree(vals):
    if not vals or vals[0] is None: return None
    root = TreeNode(vals[0]); q = deque([root]); i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i]); q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i]); q.append(node.right)
        i += 1
    return root


# ============================================
# HEIGHT
# ============================================

def height(root):
    """
    Root se deepest leaf tak edges.
    Empty = -1, leaf = 0.

    Bottom-up: 1 + max(left_height, right_height)
    Time: O(n), Space: O(h)
    """
    if not root:
        return -1
    return 1 + max(height(root.left), height(root.right))


# ============================================
# DEPTH
# ============================================

def depth(root, target, d=0):
    """
    Root se target node tak edges.
    Root ka depth = 0.

    Time: O(n), Space: O(h)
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
# DIAMETER (LC 543)
# ============================================

def diameter_of_binary_tree(root):
    """
    Diameter = left_height + right_height (at each node).
    Path doesn't need to pass through root.

    Bottom-up approach:
      har node pe: left_h + right_h = path length through this node
      global max track karo.

    Key insight:
      height return karo parent ke liye,
      lekin global max update karo through current node.

    Time: O(n), Space: O(h)
    """
    max_diameter = [0]

    def height_and_update(node):
        if not node:
            return -1
        left_h = height_and_update(node.left)
        right_h = height_and_update(node.right)

        # Is node se guzarne wala path = left_h + right_h + 2
        # (edges: left_h+1 from node to deepest left + right_h+1 to deepest right)
        diameter_through_node = left_h + right_h + 2
        max_diameter[0] = max(max_diameter[0], diameter_through_node)

        return 1 + max(left_h, right_h)   # height

    if not root:
        return 0
    height_and_update(root)
    return max_diameter[0]


# ============================================
# TRACE
# ============================================

print("--- Diameter Trace: [1,2,3,4,5] ---")
print("""
         1
        / \\
       2   3
      / \\
     4   5

  height(4) = 0, height(5) = 0
  At node 2: left_h=0, right_h=0 → diameter_through_2 = 0+0+2 = 2
  height(3) = 0
  At node 1: left_h=1, right_h=0 → diameter_through_1 = 1+0+2 = 3
  Max diameter = 3  (path: 4→2→1→3 or 5→2→1→3)
""")

root = list_to_tree([1, 2, 3, 4, 5])
print(f"Diameter: {diameter_of_binary_tree(root)}")   # 3
print(f"Height:   {height(root)}")                    # 2
print(f"Depth(4): {depth(root, 4)}")                 # 2
print(f"Depth(1): {depth(root, 1)}")                 # 0


# ============================================
# TESTS
# ============================================

print("\n--- Diameter of Binary Tree ---")
print(diameter_of_binary_tree(list_to_tree([1, 2, 3, 4, 5])))  # 3
print(diameter_of_binary_tree(list_to_tree([1, 2])))            # 1
print(diameter_of_binary_tree(list_to_tree([1])))               # 0

# Skewed tree
skewed = list_to_tree([1, 2, None, 3, None])
print(diameter_of_binary_tree(skewed))   # 2 (1→2→3)
