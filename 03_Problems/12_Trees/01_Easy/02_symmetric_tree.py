"""
Symmetric Tree
LeetCode 101 — https://leetcode.com/problems/symmetric-tree/

Input:  [1,2,2,3,4,4,3] → True
Input:  [1,2,2,None,3,None,3] → False

Tree mirror check karo — left subtree = mirror of right subtree.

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

def is_symmetric(root):
    def is_mirror(left, right):
        if not left and not right: return True
        if not left or not right: return False
        return (left.val == right.val and
                is_mirror(left.left, right.right) and
                is_mirror(left.right, right.left))
    return is_mirror(root.left, root.right) if root else True

print("--- Symmetric Tree ---")
print(is_symmetric(list_to_tree([1,2,2,3,4,4,3])))       # True
print(is_symmetric(list_to_tree([1,2,2,None,3,None,3]))) # False
print(is_symmetric(list_to_tree([1])))                   # True
