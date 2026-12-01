"""
Validate Binary Search Tree
LeetCode 98 — https://leetcode.com/problems/validate-binary-search-tree/

Input:  [2,1,3]                     → True
Input:  [5,1,4,None,None,3,6]       → False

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

def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    if not root: return True
    if not (min_val < root.val < max_val): return False
    return (is_valid_bst(root.left, min_val, root.val) and
            is_valid_bst(root.right, root.val, max_val))

print("--- Validate BST ---")
print(is_valid_bst(list_to_tree([2,1,3])))                        # True
print(is_valid_bst(list_to_tree([5,1,4,None,None,3,6])))         # False
print(is_valid_bst(list_to_tree([5,4,6,None,None,3,7])))         # False (tricky!)
