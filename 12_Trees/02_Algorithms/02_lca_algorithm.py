"""
Lowest Common Ancestor (LCA)
LC 236 — https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
LC 235 — https://leetcode.com/problems/lowest-common-ancestor-of-a-bst/

LCA of p and q = deepest node that is ancestor of BOTH p and q.

Input:
       3
      / \
     5   1
    / \ / \
   6  2 0  8
     / \
    7   4
  p=5, q=1 → LCA = 3
  p=5, q=4 → LCA = 5 (node itself can be its own ancestor)

Approach: DFS — agar left aur right dono se answer mile → current node is LCA.

Time: O(n), Space: O(h)
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

def list_to_tree(vals):
    if not vals or vals[0] is None: return None
    root = TreeNode(vals[0]); q = deque([root]); i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i]); q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i]); q.append(node.right)
        i += 1
    return root


# ============================================
# LCA — GENERAL BINARY TREE (LC 236)
# ============================================

def lca(root, p, q):
    """
    Recursive DFS:
      - Base: root None → None; root == p/q → root
      - Recurse left aur right
      - Dono sides se kuch mila → current node = LCA
      - Ek side se mila → woh return karo (p/q ek subtree mein)

    Time: O(n), Space: O(h)
    """
    if not root or root == p or root == q:
        return root

    left = lca(root.left, p, q)
    right = lca(root.right, p, q)

    if left and right:
        return root   # dono alag subtrees mein → current is LCA

    return left or right   # jis side se mila woh return karo


# ============================================
# LCA — BST (LC 235) — O(log n)
# ============================================

def lca_bst(root, p, q):
    """
    BST property use karo:
      - Agar dono p, q < root → left mein jao
      - Agar dono p, q > root → right mein jao
      - Otherwise → current node is LCA (split point)

    Time: O(log n) balanced, O(n) skewed
    """
    if not root:
        return None

    if p.val < root.val and q.val < root.val:
        return lca_bst(root.left, p, q)
    elif p.val > root.val and q.val > root.val:
        return lca_bst(root.right, p, q)
    else:
        return root   # split point = LCA


# ============================================
# TRACE
# ============================================

print("--- LCA Trace: p=5, q=1 ---")
print("""
       3
      / \\
     5   1
    / \\ / \\
   6  2 0  8

  lca(3, 5, 1):
    left  = lca(5, 5, 1) → returns 5 (root == p)
    right = lca(1, 5, 1) → returns 1 (root == q)
    both non-None → return 3  ← LCA!
""")


# ============================================
# TESTS
# ============================================

# Build tree: [3,5,1,6,2,0,8,None,None,7,4]
root = list_to_tree([3, 5, 1, 6, 2, 0, 8])
nodes = {}
def collect(node):
    if not node: return
    nodes[node.val] = node
    collect(node.left); collect(node.right)
collect(root)

print("--- LCA General Tree ---")
result = lca(root, nodes[5], nodes[1])
print("LCA(5, 1):", result.val)   # 3

result2 = lca(root, nodes[5], nodes[6])
print("LCA(5, 6):", result2.val)  # 5 (5 is ancestor of 6)

print("\n--- LCA BST ---")
bst = list_to_tree([6, 2, 8, 0, 4, 7, 9])
bst_nodes = {}
collect_fn = lambda n: (bst_nodes.update({n.val: n}), collect_fn(n.left), collect_fn(n.right)) if n else None
def col(node):
    if not node: return
    bst_nodes[node.val] = node
    col(node.left); col(node.right)
col(bst)

res = lca_bst(bst, bst_nodes[2], bst_nodes[8])
print("BST LCA(2, 8):", res.val)  # 6

res2 = lca_bst(bst, bst_nodes[2], bst_nodes[4])
print("BST LCA(2, 4):", res2.val) # 2
