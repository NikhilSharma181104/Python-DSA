"""
Lowest Common Ancestor of a Binary Tree
LeetCode 236 — https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

Input:  root=[3,5,1,6,2,0,8,None,None,7,4], p=5, q=1
Output: 3

Input:  p=5, q=4  → Output: 5 (node itself is ancestor)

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

def lca(root, p, q):
    if not root or root == p or root == q: return root
    left = lca(root.left, p, q)
    right = lca(root.right, p, q)
    if left and right: return root
    return left or right

root = list_to_tree([3,5,1,6,2,0,8])
nodes = {}
def col(node):
    if not node: return
    nodes[node.val] = node; col(node.left); col(node.right)
col(root)

print("--- LCA ---")
print("LCA(5,1):", lca(root, nodes[5], nodes[1]).val)   # 3
print("LCA(5,6):", lca(root, nodes[5], nodes[6]).val)   # 5
print("LCA(1,6):", lca(root, nodes[1], nodes[6]).val)   # 3
