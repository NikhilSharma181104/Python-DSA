"""
Binary Tree Maximum Path Sum
LeetCode 124 — https://leetcode.com/problems/binary-tree-maximum-path-sum/

Path = any sequence of nodes connected by edges (no repeat).
Path doesn't need to go through root.

Input:  [1, 2, 3]         → 6  (2+1+3)
Input:  [-10, 9, 20, None, None, 15, 7] → 42 (15+20+7)

Key insight:
  Har node pe do cheezein compute karo:
  1. max_contribution: is node se neeche ek direction mein max sum
     (parent ko diya jaata hai) = node.val + max(left, right, 0)
  2. path_through_node: left + node + right (global max update ke liye)
     lekin ye parent ko return nahi hota (do directions = path)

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


# ============================================
# BRUTE FORCE
# Time: O(n²), Space: O(n)
# ============================================

def max_path_sum_brute(root):
    """Har node ko "turning point" maan ke DFS karo — O(n²)"""
    def max_gain(node):
        if not node: return 0
        left = max(max_gain(node.left), 0)
        right = max(max_gain(node.right), 0)
        return node.val + max(left, right)

    if not root: return 0
    ans = float('-inf')
    q = deque([root])
    while q:
        node = q.popleft()
        left = max(max_gain(node.left), 0)
        right = max(max_gain(node.right), 0)
        ans = max(ans, node.val + left + right)
        if node.left: q.append(node.left)
        if node.right: q.append(node.right)
    return ans


# ============================================
# OPTIMAL: Bottom-Up O(n)
# ============================================

def max_path_sum(root):
    """
    max_gain(node): parent ko dene ki maximum contribution
      = node.val + max(left_gain, right_gain, 0)
      (0 = don't extend this direction if negative)

    Internally update global max with:
      left_gain + node.val + right_gain
      (path through this node)

    Time: O(n), Space: O(h)
    """
    max_sum = [float('-inf')]

    def max_gain(node):
        if not node:
            return 0

        # Negative contribution? Use 0 (don't extend that way)
        left_gain = max(max_gain(node.left), 0)
        right_gain = max(max_gain(node.right), 0)

        # Best path through this node as "turning point"
        path_through = node.val + left_gain + right_gain
        max_sum[0] = max(max_sum[0], path_through)

        # Return max single-side contribution to parent
        return node.val + max(left_gain, right_gain)

    max_gain(root)
    return max_sum[0]


# ============================================
# TRACE
# ============================================

print("--- Max Path Sum Trace: [-10, 9, 20, None, None, 15, 7] ---")
print("""
         -10
         /  \\
        9    20
            /  \\
           15    7

  max_gain(9)  = 9   (leaf)
  max_gain(15) = 15  (leaf)
  max_gain(7)  = 7   (leaf)

  At node 20:
    left_gain  = max(15, 0) = 15
    right_gain = max(7, 0)  = 7
    path_through_20 = 20 + 15 + 7 = 42  ← global max!
    return 20 + max(15, 7) = 35 (to parent -10)

  At node -10:
    left_gain  = max(9, 0)  = 9
    right_gain = max(35, 0) = 35
    path_through_-10 = -10 + 9 + 35 = 34
    global max stays 42

  Answer: 42
""")


# ============================================
# TESTS
# ============================================

print("--- Max Path Sum ---")
print(max_path_sum(list_to_tree([1, 2, 3])))                              # 6
print(max_path_sum(list_to_tree([-10, 9, 20, None, None, 15, 7])))       # 42
print(max_path_sum(list_to_tree([-3])))                                   # -3 (only option)
print(max_path_sum(list_to_tree([2, -1])))                                # 2

print("\n--- Brute Force Verify ---")
print(max_path_sum_brute(list_to_tree([1, 2, 3])))                        # 6
print(max_path_sum_brute(list_to_tree([-10, 9, 20, None, None, 15, 7]))) # 42
