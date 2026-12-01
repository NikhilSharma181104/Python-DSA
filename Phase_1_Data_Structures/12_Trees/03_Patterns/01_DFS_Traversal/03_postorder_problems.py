"""
DFS Pattern — Postorder Problems
Tree Height + Check Balanced (LC 110)

Postorder = children pehle → root baad mein
Bottom-up: children ka result lao, phir parent pe compute karo

Time: O(n) — har node ek baar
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
# PROBLEM 1 — Tree Height (Max Depth)
# ============================================

"""
LC 104 — Maximum Depth of Binary Tree

Input: [3,9,20,None,None,15,7]
Output: 3

        [3]
       /   \
     [9]  [20]
          /   \
        [15]  [7]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Approach: Postorder — children ki heights pehle lo, phir parent

TRACE:
  height(None) = 0
  height(9)    = 1 + max(0, 0) = 1    ← leaf
  height(15)   = 1 + max(0, 0) = 1    ← leaf
  height(7)    = 1 + max(0, 0) = 1    ← leaf
  height(20)   = 1 + max(1, 1) = 2    ← children heights: 1, 1
  height(3)    = 1 + max(1, 2) = 3    ← children heights: 1, 2

Result: 3 ✅

Pattern: POSTORDER — children se value lao, parent pe combine karo
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def max_depth(root):
    """Tree ka maximum depth (height) — postorder bottom-up."""
    if not root:
        return 0
    left_h  = max_depth(root.left)   # Left child ki height
    right_h = max_depth(root.right)  # Right child ki height
    return 1 + max(left_h, right_h)  # Current node + max of children


# ============================================
# PROBLEM 2 — Check Balanced Tree (LC 110)
# ============================================

"""
LC 110 — Balanced Binary Tree

Har node pe: |left_height - right_height| ≤ 1

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
APPROACH 1 — BRUTE O(n²):
  Har node pe height(left) aur height(right) compute karo.
  Height function O(n) hai + n nodes → O(n²)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
APPROACH 2 — OPTIMAL O(n):
  Height function se -1 return karo agar unbalanced.
  Single DFS pass — height calculate karo + balance check karo saath mein.

TRACE on balanced tree [1,2,3,4]:
        [1]
       /   \
     [2]   [3]
    /
  [4]

  check(4): leaf → return 1
  check(3): leaf → return 1
  check(2): left_h=1, right_h=0, diff=1 ≤ 1 ✅ → return 2
  check(1): left_h=2, right_h=1, diff=1 ≤ 1 ✅ → return 3
  result != -1 → True (balanced!) ✅

TRACE on unbalanced [1,2,None,3]:
        [1]
       /
     [2]
    /
  [3]

  check(3): leaf → return 1
  check(2): left_h=1, right_h=0, diff=1 ≤ 1 ✅ → return 2
  check(1): left_h=2, right_h=0, diff=2 > 1 ❌ → return -1
  result == -1 → False (unbalanced!) ✅

-1 propagate hota rehta hai upar tak — ek baar unbalanced mila → done!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def is_balanced_brute(root):
    """
    Brute O(n²): Har node pe height compute karo.
    Simple but inefficient.
    """
    def height(node):
        if not node: return 0
        return 1 + max(height(node.left), height(node.right))

    if not root:
        return True
    left_h  = height(root.left)
    right_h = height(root.right)
    if abs(left_h - right_h) > 1:
        return False
    return is_balanced_brute(root.left) and is_balanced_brute(root.right)


def is_balanced_optimal(root):
    """
    Optimal O(n): Single DFS — height aur balance ek saath check.
    Return: height if balanced, -1 if unbalanced.
    """
    def check(node):
        if not node:
            return 0
        left_h  = check(node.left)
        if left_h == -1: return -1   # Left unbalanced → propagate

        right_h = check(node.right)
        if right_h == -1: return -1  # Right unbalanced → propagate

        if abs(left_h - right_h) > 1:
            return -1                # Current node unbalanced
        return 1 + max(left_h, right_h)  # Balanced → height return karo

    return check(root) != -1


# ============================================
# TEST CASES
# ============================================

print("--- Postorder DFS Problems ---")

# Test 1: Max depth
t1 = list_to_tree([3, 9, 20, None, None, 15, 7])
print("Test 1 Max Depth [3,9,20,None,None,15,7]:")
print("  Depth:", max_depth(t1))  # 3

# Test 2: Balanced check
t2 = list_to_tree([3, 9, 20, None, None, 15, 7])
print("\nTest 2 Balanced [3,9,20,None,None,15,7]:")
print("  Brute  :", is_balanced_brute(t2))    # True
print("  Optimal:", is_balanced_optimal(t2))  # True

# Test 3: Unbalanced
t3 = list_to_tree([1, 2, 2, 3, 3, None, None, 4, 4])
print("\nTest 3 Unbalanced [1,2,2,3,3,None,None,4,4]:")
print("  Brute  :", is_balanced_brute(t3))    # False
print("  Optimal:", is_balanced_optimal(t3))  # False

# Test 4: Single node
t4 = TreeNode(1)
print("\nTest 4 Single node:")
print("  Depth:", max_depth(t4))              # 1
print("  Balanced:", is_balanced_optimal(t4)) # True

# Test 5: Empty tree
print("\nTest 5 Empty tree:")
print("  Depth:", max_depth(None))            # 0
print("  Balanced:", is_balanced_optimal(None))  # True


# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Postorder bottom-up pattern:
  left_val  = compute(root.left)
  right_val = compute(root.right)
  result    = combine(left_val, right_val, root)
  return result

Height: return 1 + max(left_h, right_h)

Balanced (optimal):
  - Return -1 if unbalanced at any point
  - -1 propagate hota rehta hai upar tak
  - Final result == -1 means unbalanced

Brute vs Optimal:
  Brute:   O(n²) — height redundantly compute hoti hai
  Optimal: O(n)  — ek hi DFS mein height + balance check
"""
