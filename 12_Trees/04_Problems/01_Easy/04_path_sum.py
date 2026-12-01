"""
Path Sum
LeetCode 112 — https://leetcode.com/problems/path-sum/

Root se leaf tak koi path hai jiska sum == targetSum?

Input:  root=[5,4,8,11,None,13,4,7,2,None,None,None,1], target=22
Output: True  (5→4→11→2 = 22)

Top-down: target se subtract karte jao.
Leaf pe: remaining == 0?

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

def has_path_sum(root, targetSum):
    if not root: return False
    if not root.left and not root.right:  # leaf
        return root.val == targetSum
    remaining = targetSum - root.val
    return has_path_sum(root.left, remaining) or has_path_sum(root.right, remaining)

print("--- Path Sum ---")
root = list_to_tree([5,4,8,11,None,13,4,7,2,None,None,None,1])
print(has_path_sum(root, 22))   # True
print(has_path_sum(root, 26))   # True (5→8→13)
print(has_path_sum(root, 100))  # False
print(has_path_sum(list_to_tree([]), 0))  # False
