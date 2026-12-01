"""
LC 110 — Balanced Binary Tree
Har node pe |left_height - right_height| ≤ 1

Brute: O(n²) — height at each node separately
Optimal: O(n) — return -1 if unbalanced, single DFS pass

Time: O(n) optimal, O(n²) brute
Space: O(h) recursive stack
"""

from collections import deque

# ============================================
# HELPERS (copy — no import)
# ============================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val   = val
        self.left  = left
        self.right = right

def list_to_tree(vals):
    if not vals or vals[0] is None: return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1
    return root


# ============================================
# APPROACH 1 — BRUTE O(n²)
# ============================================

"""
Har node pe height(left) aur height(right) compute karo.
Height function O(n) hai aur N nodes → O(n²) total.
"""

def is_balanced_brute(root):
    def height(node):
        if not node: return 0
        return 1 + max(height(node.left), height(node.right))

    if not root: return True
    lh = height(root.left)
    rh = height(root.right)
    if abs(lh - rh) > 1: return False
    return is_balanced_brute(root.left) and is_balanced_brute(root.right)


# ============================================
# APPROACH 2 — OPTIMAL O(n)
# ============================================

"""
-1 return karo agar unbalanced, warna actual height return karo.

TRACE on [1,2,3,4]:
        [1]
       /   \
     [2]   [3]
    /
  [4]

  check(4): leaf → return 1
  check(3): leaf → return 1
  check(2): left=1, right=0, diff=1 ≤ 1 → return 2
  check(1): left=2, right=1, diff=1 ≤ 1 → return 3
  result=3 ≠ -1 → True ✅

TRACE on [1,2,None,3,None,4]:
  (skewed left)

  check(4): → 1
  check(3): left=1, right=0, diff=1 ≤ 1 → return 2
  check(2): left=2, right=0, diff=2 > 1 → return -1
  check(1): left=-1 → return -1 immediately!
  result=-1 → False ✅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def is_balanced_optimal(root):
    """Single DFS — height return karo, -1 if unbalanced."""
    def check(node):
        if not node: return 0
        lh = check(node.left)
        if lh == -1: return -1
        rh = check(node.right)
        if rh == -1: return -1
        if abs(lh - rh) > 1: return -1
        return 1 + max(lh, rh)
    return check(root) != -1


# ============================================
# TEST CASES
# ============================================

print("--- Balanced Binary Tree (LC 110) ---")

t1 = list_to_tree([3, 9, 20, None, None, 15, 7])
print("Test 1 [3,9,20,None,None,15,7]:", is_balanced_optimal(t1))  # True

t2 = list_to_tree([1, 2, 2, 3, 3, None, None, 4, 4])
print("Test 2 [1,2,2,3,3,None,None,4,4]:", is_balanced_optimal(t2))  # False

print("Test 3 empty:", is_balanced_optimal(None))      # True
print("Test 4 single:", is_balanced_optimal(TreeNode(1)))  # True
print("Test 5 perfect [1..7]:", is_balanced_optimal(list_to_tree([1,2,3,4,5,6,7])))  # True

# Both approaches should agree
t3 = list_to_tree([1, 2, 2, 3, 3, None, None, 4, 4])
t4 = list_to_tree([1, 2, 2, 3, 3, None, None, 4, 4])
print("\nBrute vs Optimal on unbalanced tree:")
print("  Brute:", is_balanced_brute(t3))     # False
print("  Optimal:", is_balanced_optimal(t4)) # False
