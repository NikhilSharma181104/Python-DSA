"""
LC 102 — Binary Tree Level Order Traversal
Level by level list of lists return karo

Brute: DFS with level parameter
Optimal: BFS with deque — natural level-by-level

Time: O(n) both approaches
Space: O(n) DFS (call stack + result), O(w) BFS queue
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
# APPROACH 1 — BRUTE (DFS with level param)
# ============================================

"""
DFS karo, level parameter pass karo.
result[level] list mein current node ka val append karo.

TRACE on [3,9,20,None,None,15,7]:
        [3]
       /   \
     [9]  [20]
          /   \
        [15]  [7]

  dfs(3, level=0)   → result = [[3]]
    dfs(9, level=1) → result = [[3],[9]]
      dfs(None) → return
      dfs(None) → return
    dfs(20, level=1) → result = [[3],[9,20]]
      dfs(15, level=2) → result = [[3],[9,20],[15]]
        dfs(None) → return
        dfs(None) → return
      dfs(7, level=2) → result = [[3],[9,20],[15,7]]

Final: [[3],[9,20],[15,7]] ✅
"""

def level_order_dfs(root):
    """Brute: DFS with level parameter."""
    result = []

    def dfs(node, level):
        if not node:
            return
        # Is level ki list exist nahi hai toh create karo
        if level == len(result):
            result.append([])
        result[level].append(node.val)
        dfs(node.left,  level + 1)
        dfs(node.right, level + 1)

    dfs(root, 0)
    return result


# ============================================
# APPROACH 2 — OPTIMAL (BFS with deque)
# ============================================

"""
BFS = natural level-by-level. Queue mein ek level ke nodes hote hain.
len(q) se pata chalta hai is level mein kitne nodes hain.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TRACE on [3,9,20,None,None,15,7]:
        [3]
       /   \
     [9]  [20]
          /   \
        [15]  [7]

Initial: q=[3], result=[]

ROUND 1: level_size=1
  Pop 3: level=[3], enqueue 9, 20
  result=[[3]], q=[9,20]

ROUND 2: level_size=2
  Pop 9:  level=[9],    no children to enqueue
  Pop 20: level=[9,20], enqueue 15, 7
  result=[[3],[9,20]], q=[15,7]

ROUND 3: level_size=2
  Pop 15: level=[15],   no children
  Pop 7:  level=[15,7], no children
  result=[[3],[9,20],[15,7]], q=[]

Queue empty → done!
Final: [[3],[9,20],[15,7]] ✅

Queue state visualization:
  Start:  [3]
  After round 1: [9, 20]
  After round 2: [15, 7]
  After round 3: []
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

def level_order_bfs(root):
    """Optimal BFS — level by level using deque."""
    if not root:
        return []
    result = []
    q = deque([root])

    while q:
        level_size = len(q)  # Is level ke exactly kitne nodes hain
        level = []
        for _ in range(level_size):
            node = q.popleft()
            level.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        result.append(level)

    return result


# ============================================
# TEST CASES
# ============================================

print("--- Level Order Traversal (LC 102) ---")

# Test 1: Normal tree
t1 = list_to_tree([3, 9, 20, None, None, 15, 7])
print("Test 1 [3,9,20,None,None,15,7]:")
print("  DFS:", level_order_dfs(t1))  # [[3],[9,20],[15,7]]
t1 = list_to_tree([3, 9, 20, None, None, 15, 7])
print("  BFS:", level_order_bfs(t1))  # [[3],[9,20],[15,7]]

# Test 2: Single node
t2 = TreeNode(1)
print("\nTest 2 Single node [1]:")
print("  BFS:", level_order_bfs(t2))  # [[1]]

# Test 3: Empty tree
print("\nTest 3 Empty:")
print("  BFS:", level_order_bfs(None))  # []

# Test 4: Perfect tree
t4 = list_to_tree([1, 2, 3, 4, 5, 6, 7])
print("\nTest 4 Perfect [1..7]:")
print("  BFS:", level_order_bfs(t4))  # [[1],[2,3],[4,5,6,7]]

# Test 5: Right-skewed
t5 = TreeNode(1)
t5.right = TreeNode(2)
t5.right.right = TreeNode(3)
print("\nTest 5 Right-skewed [1→2→3]:")
print("  BFS:", level_order_bfs(t5))  # [[1],[2],[3]]


# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Level Order (LC 102):
  Brute (DFS): level param pass karo, result[level].append()
  Optimal (BFS): deque use karo, len(q) se level size pata karo

BFS template (yaad karo):
  q = deque([root])
  while q:
      for _ in range(len(q)):  ← is level ke nodes
          node = q.popleft()
          enqueue children

len(q) CAPTURE karo loop se pehle — warna enqueue hone ke baad size change ho jaata hai!
"""
