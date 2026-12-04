"""
Maximum Depth of Binary Tree
LeetCode 104 — https://leetcode.com/problems/maximum-depth-of-binary-tree/

Input:  [3, 9, 20, None, None, 15, 7]
Output: 3

Two approaches: DFS recursive + BFS (count levels)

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

def max_depth_dfs(root):
    """Bottom-up: 1 + max(left, right). Time: O(n), Space: O(h)"""
    if not root: return 0
    return 1 + max(max_depth_dfs(root.left), max_depth_dfs(root.right))

def max_depth_bfs(root):
    """Count levels using BFS. Time: O(n), Space: O(w)"""
    if not root: return 0
    q = deque([root])
    depth = 0
    while q:
        depth += 1
        for _ in range(len(q)):
            node = q.popleft()
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
    return depth

print("--- Maximum Depth ---")
root = list_to_tree([3, 9, 20, None, None, 15, 7])
print("DFS:", max_depth_dfs(root))   # 3
print("BFS:", max_depth_bfs(root))   # 3
print(max_depth_dfs(list_to_tree([1, None, 2])))  # 2
print(max_depth_dfs(list_to_tree([])))             # 0
