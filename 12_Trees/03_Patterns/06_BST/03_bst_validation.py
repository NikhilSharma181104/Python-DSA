"""
Validate Binary Search Tree
LeetCode 98 — https://leetcode.com/problems/validate-binary-search-tree/

Input:  [2, 1, 3]      → True
Input:  [5, 1, 4, None, None, 3, 6] → False (4 is right of 5 but 3 < 5)

Wrong approach: sirf check karo left.val < root.val
  Fails for:       5
                  / \
                 1   6
                    / \
                   3   7   ← 3 < 5 (violation!) but 3 > parent 6 looks OK

Right approach: pass min/max bounds down.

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
# APPROACH 1: Min/Max Bounds (Top-Down)
# ============================================

def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    """
    Har node ke liye valid range (min_val, max_val) pass karo.
    Left mein jaate waqt: max_val = current node
    Right mein jaate waqt: min_val = current node

    Time: O(n), Space: O(h)
    """
    if not root:
        return True
    if not (min_val < root.val < max_val):
        return False
    return (is_valid_bst(root.left, min_val, root.val) and
            is_valid_bst(root.right, root.val, max_val))


# ============================================
# APPROACH 2: Inorder (should be strictly increasing)
# ============================================

def is_valid_bst_inorder(root):
    """
    BST ka inorder = sorted ascending.
    Agar inorder mein koi element prev se <= ho → invalid.

    Time: O(n), Space: O(h)
    """
    prev = [float('-inf')]

    def inorder(node):
        if not node:
            return True
        if not inorder(node.left):
            return False
        if node.val <= prev[0]:   # must be strictly greater
            return False
        prev[0] = node.val
        return inorder(node.right)

    return inorder(root)


# ============================================
# TESTS
# ============================================

print("--- Validate BST ---")
print(is_valid_bst(list_to_tree([2, 1, 3])))                           # True
print(is_valid_bst(list_to_tree([5, 1, 4, None, None, 3, 6])))        # False
print(is_valid_bst(list_to_tree([2, 2, 2])))                           # False (equal = invalid)

# Classic trick case
tricky = list_to_tree([5, 4, 6, None, None, 3, 7])
print(is_valid_bst(tricky))   # False (3 < 5, but in right subtree of 5)

print("\n--- Inorder Approach ---")
print(is_valid_bst_inorder(list_to_tree([2, 1, 3])))                   # True
print(is_valid_bst_inorder(list_to_tree([5, 1, 4, None, None, 3, 6])))# False
