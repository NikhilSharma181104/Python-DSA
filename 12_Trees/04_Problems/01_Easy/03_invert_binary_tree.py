"""
Invert Binary Tree
LeetCode 226 — https://leetcode.com/problems/invert-binary-tree/

Input:  [4,2,7,1,3,6,9]
Output: [4,7,2,9,6,3,1]

Swap left and right children at every node.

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

def tree_to_list(root):
    if not root: return []
    result, q = [], deque([root])
    while q:
        node = q.popleft()
        if node: result.append(node.val); q.append(node.left); q.append(node.right)
        else: result.append(None)
    while result and result[-1] is None: result.pop()
    return result

def invert_tree(root):
    """Swap left and right recursively. Time: O(n), Space: O(h)"""
    if not root: return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root

print("--- Invert Binary Tree ---")
root = list_to_tree([4,2,7,1,3,6,9])
print("Before:", tree_to_list(root))           # [4,2,7,1,3,6,9]
print("After: ", tree_to_list(invert_tree(root))) # [4,7,2,9,6,3,1]
print(tree_to_list(invert_tree(list_to_tree([2,1,3])))) # [2,3,1]
