"""
Construct Binary Tree from Preorder and Inorder Traversal
LeetCode 105 — https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

Preorder: [3,9,20,15,7]
Inorder:  [9,3,15,20,7]
Output: tree [3,9,20,None,None,15,7]

Key insight:
  Preorder[0] = root
  Inorder mein root ka index dhundo → left/right subtree sizes milte hain

Time: O(n), Space: O(n) hashmap
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

def tree_to_list(root):
    if not root: return []
    result, q = [], deque([root])
    while q:
        node = q.popleft()
        if node: result.append(node.val); q.append(node.left); q.append(node.right)
        else: result.append(None)
    while result and result[-1] is None: result.pop()
    return result

def build_tree(preorder, inorder):
    """
    HashMap: inorder value → index  (O(1) lookup)
    Recursion: preorder_idx pointer use karo

    Time: O(n), Space: O(n)
    """
    inorder_map = {val: i for i, val in enumerate(inorder)}
    pre_idx = [0]

    def build(in_left, in_right):
        if in_left > in_right:
            return None
        root_val = preorder[pre_idx[0]]
        pre_idx[0] += 1
        root = TreeNode(root_val)
        idx = inorder_map[root_val]
        root.left = build(in_left, idx - 1)
        root.right = build(idx + 1, in_right)
        return root

    return build(0, len(inorder) - 1)

print("--- Construct from Preorder + Inorder ---")
pre = [3, 9, 20, 15, 7]
ino = [9, 3, 15, 20, 7]
root = build_tree(pre, ino)
print(tree_to_list(root))   # [3,9,20,None,None,15,7] (or similar valid form)

pre2 = [-1]
ino2 = [-1]
print(tree_to_list(build_tree(pre2, ino2)))  # [-1]
