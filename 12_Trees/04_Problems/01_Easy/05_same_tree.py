"""
Same Tree
LeetCode 100 — https://leetcode.com/problems/same-tree/

Are two trees structurally identical with same node values?

Input:  p=[1,2,3], q=[1,2,3] → True
Input:  p=[1,2], q=[1,None,2] → False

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

def is_same_tree(p, q):
    if not p and not q: return True
    if not p or not q: return False
    return (p.val == q.val and
            is_same_tree(p.left, q.left) and
            is_same_tree(p.right, q.right))

print("--- Same Tree ---")
print(is_same_tree(list_to_tree([1,2,3]), list_to_tree([1,2,3])))       # True
print(is_same_tree(list_to_tree([1,2]), list_to_tree([1,None,2])))      # False
print(is_same_tree(list_to_tree([1,2,1]), list_to_tree([1,1,2])))       # False
print(is_same_tree(list_to_tree([]), list_to_tree([])))                  # True
