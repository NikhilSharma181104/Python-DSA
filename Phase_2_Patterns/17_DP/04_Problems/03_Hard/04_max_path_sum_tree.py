# ============================================================
# Binary Tree Maximum Path Sum  (LeetCode 124 - Hard)
# ============================================================
# See 03_Patterns/05_Tree_Bitmask_DP/01_tree_dp.py
# At each node: candidate = left_gain + node.val + right_gain
# Pass up best single-arm to parent.
# Time: O(n)  Space: O(h)
# ============================================================

from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

def max_path_sum(root: Optional[TreeNode]) -> int:
    best = [float("-inf")]
    def dfs(node):
        if not node: return 0
        l = max(dfs(node.left),  0)
        r = max(dfs(node.right), 0)
        best[0] = max(best[0], node.val + l + r)
        return node.val + max(l, r)
    dfs(root)
    return best[0]

def build(vals):
    if not vals or vals[0] is None: return None
    from collections import deque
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

if __name__ == "__main__":
    for vals, exp in [([1,2,3],6),([-10,9,20,None,None,15,7],42)]:
        r = max_path_sum(build(vals))
        print(f"  {vals}: {r}  {'✓' if r==exp else '✗'}")
