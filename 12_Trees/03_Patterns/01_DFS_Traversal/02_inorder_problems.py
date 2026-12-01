"""
DFS Pattern — Inorder Problems
Kth Smallest in BST (LC 230) + Validate BST using inorder

Inorder on BST = sorted order → BST ke liye POWERFUL technique!

Time: O(n) — inorder traversal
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
# PROBLEM 1 — Kth Smallest in BST (LC 230)
# ============================================

"""
BST mein kth smallest element dhundo.

Input: BST = [3,1,4,None,2], k=1
Output: 1

        [3]
       /   \
     [1]   [4]
       \
       [2]

Inorder of BST = [1, 2, 3, 4] (sorted!)
k=1 → return 1 (smallest)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
APPROACH 1 — Collect inorder, then index

  inorder = [1, 2, 3, 4]
  return inorder[k-1] = inorder[0] = 1 ✅

  Time: O(n), Space: O(n) — poori list collect karo

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
APPROACH 2 — Count karo, kth pe stop karo (early exit)

  count=0, result=None

  dfs(1, k=1):
    dfs(None) → return
    count = 0+1 = 1, count==k → result=1, return!
    (left subtree me hi mila, right skip!)

  More efficient — k small ho toh O(k + h) instead of O(n).

TRACE for k=2 on [3,1,4,None,2]:
  dfs(1): go left to None, count=1 (node 1), count≠2, go right
  dfs(2): go left to None, count=2 (node 2), count==2 → result=2 ✅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def kth_smallest_v1(root, k):
    """Approach 1: Full inorder collect, then index."""
    inorder = []
    def _inorder(node):
        if not node: return
        _inorder(node.left)
        inorder.append(node.val)
        _inorder(node.right)
    _inorder(root)
    return inorder[k - 1]


def kth_smallest_v2(root, k):
    """Approach 2: Count karo, kth pe early exit."""
    count  = [0]    # List so we can modify in nested function
    result = [None]

    def _inorder(node):
        if not node or result[0] is not None:
            return  # Already found, skip rest
        _inorder(node.left)
        count[0] += 1
        if count[0] == k:
            result[0] = node.val
            return
        _inorder(node.right)

    _inorder(root)
    return result[0]


# ============================================
# PROBLEM 2 — Validate BST using Inorder
# ============================================

"""
LC 98 — Validate BST

BST property: inorder traversal sorted hona chahiye (strictly increasing).
Agar koi element pehle element se chota ya equal ho → NOT BST.

Input: [5,1,4,None,None,3,6]
        [5]
       /   \
     [1]   [4]
           / \
         [3] [6]

Inorder = [1, 5, 3, 6]  ← 5 ke baad 3 hai → NOT sorted → NOT BST ❌

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TRACE on [2,1,3]:
        [2]
       /   \
     [1]   [3]

Inorder: [1, 2, 3]
prev = -inf
  Visit 1: 1 > -inf ✅, prev=1
  Visit 2: 2 > 1    ✅, prev=2
  Visit 3: 3 > 2    ✅, prev=3
All increasing → BST ✅

TRACE on [5,1,4,None,None,3,6]:
Inorder: [1, 5, 3, 6]
prev = -inf
  Visit 1: 1 > -inf ✅, prev=1
  Visit 5: 5 > 1    ✅, prev=5
  Visit 3: 3 > 5?   ❌ → NOT BST!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def is_valid_bst_inorder(root):
    """
    Inorder traversal + previous value track karo.
    Har node previous node se strictly greater hona chahiye.
    """
    prev   = [float('-inf')]  # List to allow modification in nested function
    valid  = [True]

    def _inorder(node):
        if not node or not valid[0]:
            return
        _inorder(node.left)
        if node.val <= prev[0]:
            valid[0] = False  # NOT strictly increasing → invalid BST
            return
        prev[0] = node.val
        _inorder(node.right)

    _inorder(root)
    return valid[0]


# ============================================
# TEST CASES
# ============================================

print("--- Inorder BST Problems ---")

# Test 1: Kth smallest
bst1 = list_to_tree([3, 1, 4, None, 2])
print("Test 1 BST [3,1,4,None,2]:")
print("  1st smallest (v1):", kth_smallest_v1(bst1, 1))  # 1
print("  1st smallest (v2):", kth_smallest_v2(bst1, 1))  # 1

bst1 = list_to_tree([3, 1, 4, None, 2])
print("  2nd smallest (v1):", kth_smallest_v1(bst1, 2))  # 2
bst1 = list_to_tree([3, 1, 4, None, 2])
print("  2nd smallest (v2):", kth_smallest_v2(bst1, 2))  # 2

# Test 2: Valid BST check
t_valid = list_to_tree([2, 1, 3])
print("\nTest 2 BST Validation:")
print("  [2,1,3] is BST:", is_valid_bst_inorder(t_valid))  # True

t_invalid = list_to_tree([5, 1, 4, None, None, 3, 6])
print("  [5,1,4,None,None,3,6] is BST:", is_valid_bst_inorder(t_invalid))  # False

# Test 3: Kth smallest on larger BST
bst3 = list_to_tree([5, 3, 6, 2, 4, None, None, 1])
print("\nTest 3 Kth smallest [5,3,6,2,4,None,None,1]:")
print("  Inorder sorted?", kth_smallest_v1(list_to_tree([5,3,6,2,4,None,None,1]), 1))  # 1
print("  3rd smallest:  ", kth_smallest_v1(bst3, 3))  # 3

# Test 4: Edge cases
print("\nTest 4 Edge cases:")
print("  Single node [1], k=1:", kth_smallest_v1(TreeNode(1), 1))  # 1
print("  [1] is BST:", is_valid_bst_inorder(TreeNode(1)))           # True


# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Inorder BST patterns:

1. Kth Smallest:
   - Simple: collect inorder → return [k-1]
   - Optimal: count karo, kth pe stop karo (early exit)

2. Validate BST:
   - Inorder mein prev track karo
   - Har node strictly greater than prev hona chahiye
   - Note: Correct approach — min/max bounds bhi kaam karta hai
           (dekho 03_Patterns/06_BST/03_bst_validation.py)

BST inorder key:
  BST ka inorder = strictly sorted ascending order
  Is property se BST ke kaafi problems solve ho jaate hain!
"""
