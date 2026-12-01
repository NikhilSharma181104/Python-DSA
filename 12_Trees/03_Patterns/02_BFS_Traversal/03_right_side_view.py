"""
LC 199 — Binary Tree Right Side View
Har level ka rightmost node return karo

BFS approach: har level ka last element
DFS approach: right side pehle visit karo, first time pe level visit karo

Time: O(n)
Space: O(w) BFS, O(h) DFS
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
# APPROACH 1 — BFS (last element of each level)
# ============================================

"""
Right side view = tree ke right se dekho — jo nodes visible hain.

Tree:
        [1]          ← visible: 1
       /   \
     [2]   [3]       ← visible: 3 (rightmost)
       \     \
       [5]   [4]     ← visible: 4 (rightmost)

Output: [1, 3, 4]

BFS mein: har level ke last element ko result mein add karo!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TRACE on [1,2,3,None,5,None,4]:

Level 0: [1]      → last=1  → result=[1]
Level 1: [2,3]    → last=3  → result=[1,3]
Level 2: [5,4]    → last=4  → result=[1,3,4]

(Even though 5 exists in level 2, 4 is last = rightmost visible)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def right_side_view_bfs(root):
    """BFS — har level ka last element."""
    if not root:
        return []
    result = []
    q      = deque([root])

    while q:
        level_size = len(q)
        for i in range(level_size):
            node = q.popleft()
            if i == level_size - 1:
                result.append(node.val)  # Last node of this level
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)

    return result


# ============================================
# APPROACH 2 — DFS (right first, track depth)
# ============================================

"""
DFS — right subtree pehle visit karo.
Pehli baar ek depth pe aao → woh rightmost node hai (right first DFS mein).

TRACE on [1,2,3,None,5,None,4]:

        [1]
       /   \
     [2]   [3]
       \     \
       [5]   [4]

  dfs(1, depth=0): depth==len(result), result=[1]
    dfs(3, depth=1): depth==len(result), result=[1,3]  ← right first!
      dfs(4, depth=2): depth==len(result), result=[1,3,4]
        dfs(None) → return
      dfs(None) → return
    dfs(2, depth=1): depth==1 < len(result)=3, skip  ← already have depth 1
      dfs(5, depth=2): depth==2 < len(result)=3, skip ← already have depth 2
        dfs(None) → return
      dfs(None) → return

Final: [1, 3, 4] ✅

Insight: Right first DFS mein har depth pe pehli baar jo node milti hai
         woh rightmost visible node hai!
"""

def right_side_view_dfs(root):
    """DFS — right side pehle visit karo."""
    result = []

    def dfs(node, depth):
        if not node:
            return
        # Is depth pe pehli baar aa rahe hain → rightmost node!
        if depth == len(result):
            result.append(node.val)
        dfs(node.right, depth + 1)  # RIGHT PEHLE
        dfs(node.left,  depth + 1)  # left baad mein

    dfs(root, 0)
    return result


# ============================================
# TEST CASES
# ============================================

print("--- Right Side View (LC 199) ---")

# Test 1: Standard case
t1 = list_to_tree([1, 2, 3, None, 5, None, 4])
print("Test 1 [1,2,3,None,5,None,4]:")
print("  BFS:", right_side_view_bfs(t1))  # [1,3,4]
t1 = list_to_tree([1, 2, 3, None, 5, None, 4])
print("  DFS:", right_side_view_dfs(t1))  # [1,3,4]

# Test 2: Only left subtree exists deeper
t2 = list_to_tree([1, 2, 3, 4])
print("\nTest 2 [1,2,3,4]:")
print("  BFS:", right_side_view_bfs(t2))  # [1,3,4]
# node 4 is at level 2 on left, but it's visible from right side too (no right at level 2)
t2 = list_to_tree([1, 2, 3, 4])
print("  DFS:", right_side_view_dfs(t2))  # [1,3,4]

# Test 3: Left-only tree
t3 = TreeNode(1)
t3.left = TreeNode(2)
t3.left.left = TreeNode(3)
print("\nTest 3 Left-only [1-2-3]:")
print("  BFS:", right_side_view_bfs(t3))  # [1,2,3]
print("  DFS:", right_side_view_dfs(t3))  # [1,2,3]

# Test 4: Single node
print("\nTest 4 Single node [1]:")
print("  BFS:", right_side_view_bfs(TreeNode(1)))  # [1]

# Test 5: Empty
print("\nTest 5 Empty:")
print("  BFS:", right_side_view_bfs(None))  # []


# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Right Side View (LC 199):
  BFS: har level ka last element → result mein add karo
  DFS: right pehle visit karo, depth==len(result) pe add karo

Same problem, do approaches:
  BFS → more intuitive (visual level-based thinking)
  DFS → O(h) space (height, not width)

Left side view bhi similar:
  BFS: har level ka FIRST element
  DFS: left pehle visit karo, depth==len(result) pe add karo
"""
