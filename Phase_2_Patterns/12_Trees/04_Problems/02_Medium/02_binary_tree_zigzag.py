"""
Binary Tree Zigzag Level Order Traversal
LeetCode 103 — https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/

Even levels: left → right. Odd levels: right → left.

Input:  [3,9,20,None,None,15,7]
Output: [[3],[20,9],[15,7]]

Time: O(n), Space: O(n)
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

def zigzag_level_order(root):
    """
    BFS same, lekin alternate levels mein level list reverse karo.
    Time: O(n), Space: O(n)
    """
    if not root: return []
    result, q = [], deque([root])
    left_to_right = True
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        result.append(level if left_to_right else level[::-1])
        left_to_right = not left_to_right
    return result

print("--- Zigzag Level Order ---")
print(zigzag_level_order(list_to_tree([3,9,20,None,None,15,7]))) # [[3],[20,9],[15,7]]
print(zigzag_level_order(list_to_tree([1])))                      # [[1]]
