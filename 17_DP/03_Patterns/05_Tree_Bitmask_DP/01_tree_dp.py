# ============================================================
# Tree DP Problems
# ============================================================
# Post-order DFS: compute dp at children before parent.
# Each node returns enough information for its parent to decide.
# ============================================================

from typing import Optional, Tuple


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val   = val
        self.left  = left
        self.right = right


# ----------------------------------------------------------
# 1. House Robber III  (LeetCode 337 - Medium)
# ----------------------------------------------------------
# Rob nodes in a binary tree — can't rob directly connected nodes.
# Each node returns (rob_this, skip_this).
# rob_this  = node.val + skip_left + skip_right
# skip_this = max(rob_left, skip_left) + max(rob_right, skip_right)
# ----------------------------------------------------------
def rob_tree(root: Optional[TreeNode]) -> int:
    def dfs(node: Optional[TreeNode]) -> Tuple[int, int]:
        if not node:
            return (0, 0)   # (rob, skip)
        l_rob, l_skip = dfs(node.left)
        r_rob, r_skip = dfs(node.right)
        rob  = node.val + l_skip + r_skip
        skip = max(l_rob, l_skip) + max(r_rob, r_skip)
        return (rob, skip)

    return max(dfs(root))


# ----------------------------------------------------------
# 2. Binary Tree Maximum Path Sum  (LeetCode 124 - Hard)
# ----------------------------------------------------------
# A path can start and end at any node.
# At each node: max path THROUGH this node = left_gain + node.val + right_gain
# We pass up only the best single-arm (left OR right, not both)
# so the parent can extend the path.
# ----------------------------------------------------------
def max_path_sum(root: Optional[TreeNode]) -> int:
    best = [float("-inf")]

    def dfs(node: Optional[TreeNode]) -> int:
        if not node:
            return 0
        left_gain  = max(dfs(node.left),  0)   # ignore negative gains
        right_gain = max(dfs(node.right), 0)
        # Path through this node
        best[0] = max(best[0], node.val + left_gain + right_gain)
        # Return best single-arm to parent
        return node.val + max(left_gain, right_gain)

    dfs(root)
    return best[0]


# ----------------------------------------------------------
# 3. Binary Tree Cameras  (LeetCode 968 - Hard)
# ----------------------------------------------------------
# Place cameras on nodes to monitor all nodes.
# Minimum cameras needed.
# Each node has 3 states:
#   0 = not covered (needs a camera from parent)
#   1 = covered but no camera here
#   2 = has a camera
# ----------------------------------------------------------
def min_camera_cover(root: Optional[TreeNode]) -> int:
    cameras = [0]

    def dfs(node: Optional[TreeNode]) -> int:
        if not node:
            return 1   # null node = "covered" (don't force parent to place camera)

        left  = dfs(node.left)
        right = dfs(node.right)

        if left == 0 or right == 0:
            # A child is uncovered → must place camera here
            cameras[0] += 1
            return 2

        if left == 2 or right == 2:
            # A child has a camera → this node is covered
            return 1

        # Both children are covered without cameras
        return 0   # signal parent to cover us

    if dfs(root) == 0:
        cameras[0] += 1   # root itself uncovered

    return cameras[0]


# ----------------------------------------------------------
# 4. Diameter of Binary Tree  (LeetCode 543 - Easy)
# ----------------------------------------------------------
# Diameter = longest path between any two nodes (in edges).
# At each node: candidate diameter = left_depth + right_depth
# ----------------------------------------------------------
def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    best = [0]

    def dfs(node: Optional[TreeNode]) -> int:
        if not node:
            return 0
        left  = dfs(node.left)
        right = dfs(node.right)
        best[0] = max(best[0], left + right)
        return 1 + max(left, right)

    dfs(root)
    return best[0]


# ----------------------------------------------------------
# Helper: build tree from level-order list
# ----------------------------------------------------------
def build(vals):
    if not vals or vals[0] is None: return None
    from collections import deque
    root = TreeNode(vals[0])
    q    = deque([root])
    i    = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i]); q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i]); q.append(node.right)
        i += 1
    return root


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=== House Robber III ===")
    for vals, exp in [([3,2,3,None,3,None,1],7), ([3,4,5,1,3,None,1],9)]:
        r = rob_tree(build(vals))
        print(f"  {vals}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Max Path Sum ===")
    for vals, exp in [([1,2,3],6),([-10,9,20,None,None,15,7],42)]:
        r = max_path_sum(build(vals))
        print(f"  {vals}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Min Camera Cover ===")
    for vals, exp in [([0,0,None,0,0],1),([0,0,None,0,None,0,None,None,0],2)]:
        r = min_camera_cover(build(vals))
        print(f"  {vals}: {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Diameter ===")
    for vals, exp in [([1,2,3,4,5],3),([1,2],1)]:
        r = diameter_of_binary_tree(build(vals))
        print(f"  {vals}: {r}  {'✓' if r==exp else '✗'}")
