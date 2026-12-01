"""
Types of Binary Trees
Full, Complete, Perfect, Balanced, BST, Skewed — with ASCII diagrams

Time: O(n) to check properties
Space: O(h) recursion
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
# 1. FULL BINARY TREE
# ============================================

"""
Full Binary Tree = Har node ke paas ya to 0 ya 2 children hain.
(No node with exactly 1 child)

Valid Full BT:          NOT Full (node 3 has 1 child):
       1                        1
      / \                      / \
     2   3                    2   3
    / \                          /
   4   5                        6
"""

def is_full_binary_tree(root):
    """Every node has 0 or 2 children."""
    if not root: 
        return True
    if not root.left and not root.right: 
        return True   # leaf
    if root.left and root.right:
        return is_full_binary_tree(root.left) and is_full_binary_tree(root.right)
    return False   # exactly 1 child → not full

print("--- Full Binary Tree ---")
full = list_to_tree([1, 2, 3, 4, 5])
not_full = list_to_tree([1, 2, 3, None, None, 4])
print("Full tree:", is_full_binary_tree(full))       # True
print("Not full:", is_full_binary_tree(not_full))    # False


# ============================================
# 2. COMPLETE BINARY TREE
# ============================================

"""
Complete Binary Tree:
  - Saare levels fill hain except possibly last
  - Last level mein nodes left se right fill hote hain

Complete:              NOT Complete (gap in last level):
       1                      1
      / \                    / \
     2   3                  2   3
    / \ /                  /     \
   4  5 6                 4       6
"""

def is_complete_binary_tree(root):
    """BFS — koi bhi gap aane ke baad koi node nahi hona chahiye."""
    if not root: 
        return True

    q = deque([root])
    found_none = False
    while q:
        node = q.popleft()
        if node is None:
            found_none = True
        else:
            if found_none:
                return False   # node after a None gap
            q.append(node.left)
            q.append(node.right)
    return True

print("\n--- Complete Binary Tree ---")
complete = list_to_tree([1, 2, 3, 4, 5, 6])
not_complete = list_to_tree([1, 2, 3, None, 4])
print("Complete:", is_complete_binary_tree(complete))       # True
print("Not complete:", is_complete_binary_tree(not_complete)) # False


# ============================================
# 3. PERFECT BINARY TREE
# ============================================

"""
Perfect Binary Tree:
  - All internal nodes have exactly 2 children
  - All leaves are at the same level

Perfect:
       1
      / \
     2   3
    / \ / \
   4  5 6  7
"""

def is_perfect_binary_tree(root):
    """Height sabke barabar hona chahiye aur full hona chahiye."""
    def get_height(node):
        h = 0
        while node:
            h += 1; 
            node = node.left
        return h

    def check(node, level, h):
        if not node: 
            return True
        if not node.left and not node.right:
            return level + 1 == h
        if not node.left or not node.right:
            return False
        return check(node.left, level+1, h) and check(node.right, level+1, h)

    return check(root, 0, get_height(root))

print("\n--- Perfect Binary Tree ---")
perfect = list_to_tree([1, 2, 3, 4, 5, 6, 7])
print("Perfect:", is_perfect_binary_tree(perfect))     # True
print("Not perfect:", is_perfect_binary_tree(list_to_tree([1, 2, 3, 4])))  # False


# ============================================
# 4. BALANCED BINARY TREE
# ============================================

"""
Balanced Binary Tree:
  Har node ke liye: |height(left) - height(right)| <= 1

Balanced:              NOT Balanced:
       1                    1
      / \                  /
     2   3                2
    /                    /
   4                    3
"""

def is_balanced(root):
    """
    Bottom-up: agar imbalanced mile → -1 return karo (sentinel).
    Time: O(n)
    """
    def check(node):
        if not node: 
            return 0

        left = check(node.left)
        if left == -1: 
            return -1

        right = check(node.right)
        if right == -1: 
            return -1

        if abs(left - right) > 1: 
            return -1

        return 1 + max(left, right)
    return check(root) != -1

print("\n--- Balanced Binary Tree ---")
balanced = list_to_tree([1, 2, 3, 4])
skewed = list_to_tree([1, 2, None, 3, None, None, None, 4])
print("Balanced:", is_balanced(balanced))   # True
print("Skewed (unbalanced):", is_balanced(list_to_tree([1, 2, None])))  # depends


# ============================================
# 5. BINARY SEARCH TREE (BST)
# ============================================

"""
BST Property: left.val < node.val < right.val (at EVERY subtree)

Valid BST:           NOT BST (3 should be > 4):
       4                    4
      / \                  / \
     2   6                2   6
    / \ / \              / \ / \
   1  3 5  7            1  3 3  7
                              ↑ violation
"""

def is_bst(root, min_val=float('-inf'), max_val=float('inf')):
    """
    Top-down: har node ke liye valid range pass karo.
    Time: O(n), Space: O(h)
    """
    if not root: 
        return True
    if not (min_val < root.val < max_val): 
        return False
    return (is_bst(root.left, min_val, root.val) and is_bst(root.right, root.val, max_val))

print("\n--- BST Validation ---")
bst = list_to_tree([4, 2, 6, 1, 3, 5, 7])
not_bst = list_to_tree([4, 2, 6, 1, 3, 3, 7])
print("Valid BST:", is_bst(bst))       # True
print("Invalid BST:", is_bst(not_bst)) # False

print("\n--- Summary ---")
print("""
Type             | Property
-----------------|-----------------------------------------
Full             | Every node: 0 or 2 children
Complete         | All levels full except last (left-filled)
Perfect          | All internal nodes: 2 children, leaves same level
Balanced         | |height(L) - height(R)| <= 1 at every node
BST              | left < root < right at every subtree
Skewed/Degenerate| Every node has only 1 child (like linked list)
""")
