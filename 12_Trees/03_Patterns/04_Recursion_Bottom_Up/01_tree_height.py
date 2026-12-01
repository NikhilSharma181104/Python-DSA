"""
Tree Height / Maximum Depth — Bottom-Up
LC 104 — Maximum Depth of Binary Tree

Approach: Postorder — children ki heights lao, 1 + max return karo
Time: O(n), Space: O(h)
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
# SOLUTION — Bottom-Up Height
# ============================================

"""
Bottom-up: pehle children ki heights lo, phir current node ki height compute karo.

        [3]
       /   \
     [9]  [20]
          /   \
        [15]  [7]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TRACE (values bubble UP from leaves):

  max_depth(None) = 0   ← base case

  max_depth(9):
    left  = max_depth(None) = 0
    right = max_depth(None) = 0
    return 1 + max(0, 0) = 1   ← height = 1

  max_depth(15):
    return 1 + max(0, 0) = 1

  max_depth(7):
    return 1 + max(0, 0) = 1

  max_depth(20):
    left  = max_depth(15) = 1
    right = max_depth(7)  = 1
    return 1 + max(1, 1) = 2   ← height = 2

  max_depth(3):
    left  = max_depth(9)  = 1
    right = max_depth(20) = 2
    return 1 + max(1, 2) = 3   ← height = 3

  Height values: 9→1, 15→1, 7→1, 20→2, 3→3
  These values BUBBLE UP from leaves to root ✅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def max_depth(root):
    """Bottom-up: children ki heights lao, 1 + max return karo."""
    if not root:
        return 0
    left_h  = max_depth(root.left)
    right_h = max_depth(root.right)
    return 1 + max(left_h, right_h)


# ============================================
# TEST CASES
# ============================================

print("--- Tree Height / Max Depth (LC 104) ---")

t1 = list_to_tree([3, 9, 20, None, None, 15, 7])
print("Test 1 [3,9,20,None,None,15,7]:", max_depth(t1))  # 3

print("Test 2 [1,None,2]:", max_depth(list_to_tree([1, None, 2])))  # 2
print("Test 3 empty:", max_depth(None))    # 0
print("Test 4 single:", max_depth(TreeNode(1)))  # 1
print("Test 5 perfect [1..7]:", max_depth(list_to_tree([1,2,3,4,5,6,7])))  # 3
