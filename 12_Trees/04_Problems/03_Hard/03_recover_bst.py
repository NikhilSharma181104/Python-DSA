"""
Recover Binary Search Tree
LeetCode 99 — https://leetcode.com/problems/recover-binary-search-tree/

Exactly two nodes are swapped. Recover BST without changing structure.

Input:  [1,3,None,None,2]  →  [3,1,None,None,2]
(3 and 1 are swapped — inorder was [3,2,1] should be [1,2,3])

Approach: Inorder traversal — find two "violations" (where prev > curr).
  - First violation: first = prev, second = curr
  - Second violation: second = curr (update only second)
  Swap first.val and second.val.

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

def inorder_vals(root):
    if not root: return []
    return inorder_vals(root.left) + [root.val] + inorder_vals(root.right)

def recover_tree(root):
    """
    Inorder mein do violations dhundo:
      first violation: prev > curr → first=prev, second=curr
      second violation: prev > curr → second=curr (only second updated)
    Phir swap karo.

    Time: O(n), Space: O(h)
    """
    first = second = prev = None

    def inorder(node):
        nonlocal first, second, prev
        if not node: return
        inorder(node.left)
        if prev and prev.val > node.val:
            if not first:
                first = prev    # first violation
            second = node       # always update second
        prev = node
        inorder(node.right)

    inorder(root)
    first.val, second.val = second.val, first.val

print("--- Recover BST ---")
root = list_to_tree([1, 3, None, None, 2])
print("Before:", inorder_vals(root))   # [3, 2, 1] — wrong
recover_tree(root)
print("After: ", inorder_vals(root))   # [1, 2, 3] — correct

root2 = list_to_tree([3, 1, 4, None, None, 2])
print("\nBefore:", inorder_vals(root2))  # [1, 3, 2, 4] — wrong
recover_tree(root2)
print("After: ", inorder_vals(root2))   # [1, 2, 3, 4] — correct
