"""
LC 103 — Binary Tree Zigzag Level Order Traversal
Even levels: left→right, Odd levels: right→left

Time: O(n)
Space: O(w) — max width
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
# APPROACH — BFS + direction flag
# ============================================

"""
Zigzag = level order but alternate direction:
  Level 0 (even): left → right   → append normally
  Level 1 (odd):  right → left   → appendleft (deque!) OR reverse

Tree:
        [3]
       /   \
     [9]  [20]
          /   \
        [15]  [7]

Expected output: [[3], [20,9], [15,7]]
  Level 0: [3]       → L→R
  Level 1: [20,9]    → R→L (reverse of normal [9,20])
  Level 2: [15,7]    → L→R

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TRACE:

Initial: q=[3], left_to_right=True

LEVEL 0 (left→right):
  Pop 3: level=[3], enqueue 9, 20
  left_to_right=True → result=[[3]] as is
  Flip: left_to_right = False

  q=[9,20]

LEVEL 1 (right→left):
  Pop 9:  level=[9],    enqueue nothing (9 has no children)
  Pop 20: level=[9,20], enqueue 15, 7
  left_to_right=False → REVERSE → [20, 9]
  result=[[3],[20,9]]
  Flip: left_to_right = True

  q=[15,7]

LEVEL 2 (left→right):
  Pop 15: level=[15]
  Pop 7:  level=[15,7]
  left_to_right=True → result=[[3],[20,9],[15,7]]

Final: [[3],[20,9],[15,7]] ✅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def zigzag_level_order(root):
    """BFS + direction flag. Odd levels: reverse karo."""
    if not root:
        return []
    result       = []
    q            = deque([root])
    left_to_right = True  # Level 0 se start karo (left→right)

    while q:
        level_size = len(q)
        level      = []
        for _ in range(level_size):
            node = q.popleft()
            level.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)

        # Direction ke hisaab se add karo
        if left_to_right:
            result.append(level)
        else:
            result.append(level[::-1])  # Reverse karo

        left_to_right = not left_to_right  # Direction flip

    return result


# ============================================
# APPROACH 2 — Using deque level (appendleft trick)
# ============================================

"""
Alternative: Level list ko deque ki tarah use karo.
  Left→Right: append(val)
  Right→Left: appendleft(val)  ← har node front pe insert hota hai

Same BFS order mein nodes process hote hain,
lekin placement reverse hoti hai appendleft ki wajah se.
"""

def zigzag_level_order_v2(root):
    """BFS + deque level with appendleft for reverse levels."""
    if not root:
        return []
    result        = []
    q             = deque([root])
    left_to_right = True

    while q:
        level_size = len(q)
        level      = deque()  # Level bhi deque — appendleft use karenge
        for _ in range(level_size):
            node = q.popleft()
            if left_to_right:
                level.append(node.val)       # End pe add
            else:
                level.appendleft(node.val)   # Front pe add (reverse effect)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        result.append(list(level))
        left_to_right = not left_to_right

    return result


# ============================================
# TEST CASES
# ============================================

print("--- Zigzag Level Order (LC 103) ---")

# Test 1: Standard case
t1 = list_to_tree([3, 9, 20, None, None, 15, 7])
print("Test 1 [3,9,20,None,None,15,7]:")
print("  V1:", zigzag_level_order(t1))    # [[3],[20,9],[15,7]]
t1 = list_to_tree([3, 9, 20, None, None, 15, 7])
print("  V2:", zigzag_level_order_v2(t1)) # [[3],[20,9],[15,7]]

# Test 2: LeetCode example
t2 = list_to_tree([1, 2, 3, 4, None, None, 5])
print("\nTest 2 [1,2,3,4,None,None,5]:")
print("  V1:", zigzag_level_order(t2))    # [[1],[3,2],[4,5]]

# Test 3: Single node
t3 = TreeNode(1)
print("\nTest 3 Single node:")
print("  V1:", zigzag_level_order(t3))    # [[1]]

# Test 4: Empty
print("\nTest 4 Empty:")
print("  V1:", zigzag_level_order(None))  # []

# Test 5: 4 levels
t5 = list_to_tree([1, 2, 3, 4, 5, 6, 7, 8, 9])
print("\nTest 5 [1..9] - 4 levels zigzag:")
print("  V1:", zigzag_level_order(t5))
# [[1], [3,2], [4,5,6,7], [9,8]] approx


# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Zigzag Level Order (LC 103):
  - BFS level order jaisa hi hai
  - Sirf odd levels pe reverse karo

Two approaches:
  1. level[::-1] — even/odd check ke baad reverse karo
  2. appendleft  — real-time reverse (deque level use karo)

Direction flip:
  left_to_right = not left_to_right  ← har level ke baad

Note: Level 0 = left→right (root level)
      Level 1 = right→left
      Level 2 = left→right  ...
"""
