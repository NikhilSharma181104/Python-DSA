"""
LC 113 — Path Sum II
Saare root-to-leaf paths dhundo jinka sum == target

Approach: Top-down + backtracking — path list pass karo
Time: O(n²) worst case (each path copy), Space: O(n)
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
# SOLUTION — Top-Down + Backtracking
# ============================================

"""
Path list maintain karo, leaf pe target match check karo.
Return ke waqt last element pop karo (BACKTRACK).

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

dfs(5, remaining=22, path=[]):
  path=[5]
  dfs(4, remaining=17, path=[5]):
    path=[5,4]
    dfs(11, remaining=13, path=[5,4]):
      path=[5,4,11]
      dfs(7, remaining=2, path=[5,4,11]):
        path=[5,4,11,7]
        7 is leaf, 2-7=-5 ≠ 0 → skip
        path=[5,4,11]   ← BACKTRACK (pop 7)
      dfs(2, remaining=2, path=[5,4,11]):
        path=[5,4,11,2]
        2 is leaf, 2-2=0 == 0 → SAVE [5,4,11,2] ✅
        path=[5,4,11]   ← BACKTRACK (pop 2)
      path=[5,4]        ← BACKTRACK (pop 11)
    path=[5]            ← BACKTRACK (pop 4)
  dfs(8, remaining=17, path=[5]):
    path=[5,8]
    dfs(13, remaining=9, path=[5,8]):
      path=[5,8,13]
      13 is leaf, 9-13=-4 ≠ 0 → skip
      path=[5,8]        ← BACKTRACK (pop 13)
    dfs(4, remaining=9, path=[5,8]):
      path=[5,8,4]
      dfs(None) → return
      dfs(1, remaining=5, path=[5,8,4]):
        path=[5,8,4,1]
        1 is leaf, 5-1=4 ≠ 0 → skip
        path=[5,8,4]    ← BACKTRACK (pop 1)
      path=[5,8]        ← BACKTRACK (pop 4)
    path=[5]            ← BACKTRACK (pop 8)
  path=[]               ← BACKTRACK (pop 5)

All paths: [[5,4,11,2]] ✅ (only one path sums to 22)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def path_sum_ii(root, target):
    """
    Saare root-to-leaf paths dhundo jinka sum == target.
    Backtracking with path list.
    """
    all_paths = []

    def dfs(node, remaining, path):
        if not node:
            return
        path.append(node.val)
        remaining -= node.val

        if not node.left and not node.right and remaining == 0:
            all_paths.append(list(path))  # copy! same list reuse hoti hai
        else:
            dfs(node.left,  remaining, path)
            dfs(node.right, remaining, path)

        path.pop()  # BACKTRACK ← zaroori hai!

    dfs(root, target, [])
    return all_paths


# ============================================
# TEST CASES
# ============================================

print("--- Path Sum II (LC 113) ---")

t1 = list_to_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
print("Test 1 target=22:", path_sum_ii(t1, 22))   # [[5,4,11,2]]

t2 = list_to_tree([1, 2, 3])
print("Test 2 [1,2,3] target=3:", path_sum_ii(t2, 3))  # [[1,2]]
print("Test 3 [1,2,3] target=4:", path_sum_ii(t2, 4))  # [[1,3]]
print("Test 4 empty target=0:", path_sum_ii(None, 0))   # []
print("Test 5 single [5] target=5:", path_sum_ii(TreeNode(5), 5))  # [[5]]
