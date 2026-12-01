"""
Binary Tree Maximum Path Sum
LeetCode 124 — https://leetcode.com/problems/binary-tree-maximum-path-sum/

Input:  [1,2,3]                              → 6
Input:  [-10,9,20,None,None,15,7]            → 42

Key: path doesn't need root; max_gain returns one-side contribution.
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

def max_path_sum(root):
    max_sum = [float('-inf')]
    def gain(node):
        if not node: return 0
        l = max(gain(node.left), 0)
        r = max(gain(node.right), 0)
        max_sum[0] = max(max_sum[0], node.val + l + r)
        return node.val + max(l, r)
    gain(root)
    return max_sum[0]

print("--- Max Path Sum ---")
print(max_path_sum(list_to_tree([1,2,3])))                              # 6
print(max_path_sum(list_to_tree([-10,9,20,None,None,15,7])))           # 42
print(max_path_sum(list_to_tree([-3])))                                 # -3
print(max_path_sum(list_to_tree([2,-1,-2])))                            # 2
