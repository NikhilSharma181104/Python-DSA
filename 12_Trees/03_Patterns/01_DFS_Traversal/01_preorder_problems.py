"""
DFS Pattern — Preorder Problems
Root-to-leaf path finder + Path sum check (top-down)

Preorder = Root pehle → left → right
Path problems ke liye: root pe state rakho, children ko pass karo

Time: O(n) — har node ek baar
Space: O(h) recursive stack + O(n) path list worst case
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
# PROBLEM 1 — Root to Leaf Path Finder
# ============================================

"""
Find all root-to-leaf paths in a binary tree.

Input:
        [1]
       /   \
     [2]   [3]
    /   \
  [4]   [5]

Output: [[1,2,4], [1,2,5], [1,3]]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Approach: Preorder DFS + backtracking
  - path list maintain karo root se current node tak
  - Leaf pe paha → path save karo
  - Return ke waqt last element remove karo (backtrack!)

TRACE:
  dfs(1, path=[])
    Add 1: path=[1]
    dfs(2, path=[1])
      Add 2: path=[1,2]
      dfs(4, path=[1,2])
        Add 4: path=[1,2,4]
        4 is leaf! → save [1,2,4]
        Remove 4: path=[1,2]     ← BACKTRACK
      dfs(5, path=[1,2])
        Add 5: path=[1,2,5]
        5 is leaf! → save [1,2,5]
        Remove 5: path=[1,2]     ← BACKTRACK
      Remove 2: path=[1]         ← BACKTRACK
    dfs(3, path=[1])
      Add 3: path=[1,3]
      3 is leaf! → save [1,3]
      Remove 3: path=[1]         ← BACKTRACK
    Remove 1: path=[]

All paths: [[1,2,4], [1,2,5], [1,3]] ✅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def find_all_paths(root):
    """All root-to-leaf paths find karo."""
    all_paths = []

    def dfs(node, path):
        if not node:
            return
        path.append(node.val)  # Current node add karo

        if not node.left and not node.right:
            # Leaf mila! Path save karo (copy karke)
            all_paths.append(list(path))
        else:
            dfs(node.left,  path)
            dfs(node.right, path)

        path.pop()  # BACKTRACK — current node remove karo

    dfs(root, [])
    return all_paths


# ============================================
# PROBLEM 2 — Path Sum Check (Top-Down)
# ============================================

"""
LC 112 — Path Sum
Koi root-to-leaf path hai jiska sum = target?

Input: root=[5,4,8,11,None,13,4,7,2,None,None,None,1], target=22
Output: True (5→4→11→2 = 22)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Approach: Preorder top-down — target se subtract karte jao

TRACE on [5,4,8,11,None,13,4,7,2,None,None,None,1], target=22:

        [5]
       /    \
     [4]    [8]
    /       /  \
  [11]    [13]  [4]
  /   \           \
[7]   [2]         [1]

dfs(5, remaining=22)
  remaining = 22 - 5 = 17
  dfs(4, remaining=17)
    remaining = 17 - 4 = 13
    dfs(11, remaining=13)
      remaining = 13 - 11 = 2
      dfs(7, remaining=2)
        remaining = 2-7 = -5, leaf, -5 ≠ 0 → False
      dfs(2, remaining=2)
        remaining = 2-2 = 0, leaf, 0==0 → True ✅
    Return True up the chain!

Answer: True ✅
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def has_path_sum(root, target):
    """
    Koi root-to-leaf path hai jiska sum == target?
    Top-down: target se subtract karte jao.
    """
    if not root:
        return False
    remaining = target - root.val
    # Leaf node check
    if not root.left and not root.right:
        return remaining == 0  # Remaining zero hai toh path found!
    # Left ya right mein se koi bhi True de deta hai → answer True
    return (has_path_sum(root.left,  remaining) or
            has_path_sum(root.right, remaining))


# ============================================
# TEST CASES
# ============================================

print("--- Preorder DFS Problems ---")

# Test 1: All paths
t1 = list_to_tree([1, 2, 3, 4, 5])
print("Test 1 Find all paths [1,2,3,4,5]:")
print(" ", find_all_paths(t1))  # [[1,2,4], [1,2,5], [1,3]]

# Test 2: Path sum
t2 = list_to_tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
print("\nTest 2 Path Sum target=22:")
print("  Has path sum 22:", has_path_sum(t2, 22))   # True (5+4+11+2=22)
print("  Has path sum 26:", has_path_sum(t2, 26))   # True (5+8+13=26)
print("  Has path sum 99:", has_path_sum(t2, 99))   # False

# Test 3: Single node
t3 = TreeNode(5)
print("\nTest 3 Single node 5:")
print("  Paths:", find_all_paths(t3))               # [[5]]
print("  Sum 5:", has_path_sum(t3, 5))              # True
print("  Sum 3:", has_path_sum(t3, 3))              # False

# Test 4: Empty tree
print("\nTest 4 Empty tree:")
print("  Paths:", find_all_paths(None))             # []
print("  Sum 0:", has_path_sum(None, 0))            # False

# Test 5: Right-skewed
t5 = TreeNode(1)
t5.right = TreeNode(2)
t5.right.right = TreeNode(3)
print("\nTest 5 Right-skewed [1→2→3]:")
print("  Paths:", find_all_paths(t5))               # [[1,2,3]]
print("  Sum 6:", has_path_sum(t5, 6))              # True (1+2+3=6)


# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Preorder DFS patterns:
  - Root-to-leaf paths: path list maintain karo, backtrack on return
  - Path sum: target subtract karte jao (top-down)

Backtracking pattern:
  path.append(node.val)   # Add
  dfs(left, path)
  dfs(right, path)
  path.pop()              # BACKTRACK ← zaroori hai!

Top-down (subtract) pattern:
  remaining = target - root.val
  leaf pe: remaining == 0 check karo
"""
