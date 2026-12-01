"""
LC 112 — Path Sum
Root-to-leaf path ka sum == target hai?

Approach: Top-down — target subtract karte jao neeche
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
# SOLUTION — Top-Down Subtract
# ============================================

"""
Idea: Root pe target start karo. Har node pe val subtract karo.
Leaf pe remaining == 0 ho toh path found!

Tree: [5,4,8,11,None,13,4,7,2,None,None,None,1], target=22

          [5]
         /    \
       [4]    [8]
      /       /  \
    [11]    [13]  [4]
    /   \           \
  [7]   [2]         [1]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TRACE target=22:

has_path_sum(5, 22): remaining = 22-5 = 17
  has_path_sum(4, 17): remaining = 17-4 = 13
    has_path_sum(11, 13): remaining = 13-11 = 2
      has_path_sum(7, 2): remaining = 2-7 = -5, leaf, -5≠0 → False
      has_path_sum(2, 2): remaining = 2-2 = 0, leaf, 0==0 → TRUE ✅
    Return True (left returned True)
  Return True
Return True

Answer: True ✅ (Path: 5→4→11→2 = 22)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def has_path_sum(root, target):
    """
    Top-down: target subtract karte jao.
    Leaf pe remaining == 0 → found!
    """
    if not root:
        return False
    remaining = target - root.val
    # Leaf node check
    if not root.left and not root.right:
        return remaining == 0
    return (has_path_sum(root.left,  remaining) or
            has_path_sum(root.right, remaining))


# ============================================
# TEST CASES
# ============================================

print("--- Path Sum (LC 112) ---")

t1 = list_to_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
print("Test 1 target=22:", has_path_sum(t1, 22))   # True
print("Test 2 target=26:", has_path_sum(t1, 26))   # True (5+8+13=26)
print("Test 3 target=5: ", has_path_sum(TreeNode(5), 5))   # True
print("Test 4 empty:    ", has_path_sum(None, 0))          # False
print("Test 5 target=0: ", has_path_sum(list_to_tree([1,2]), 1))   # False (not leaf)
