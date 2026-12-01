"""
BST — Insert, Search, Min, Max
Classic BST operations using the left < root < right property.

Time: O(log n) balanced, O(n) skewed
Space: O(h)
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

def inorder(root):
    if not root: return []
    return inorder(root.left) + [root.val] + inorder(root.right)


# ============================================
# SEARCH
# ============================================

def search_bst(root, val):
    """val < root → left, val > root → right, == → found. O(log n)"""
    if not root or root.val == val:
        return root
    if val < root.val:
        return search_bst(root.left, val)
    return search_bst(root.right, val)

def search_bst_iterative(root, val):
    """Same logic, no recursion. O(log n), O(1) space."""
    while root:
        if root.val == val: return root
        root = root.left if val < root.val else root.right
    return None


# ============================================
# INSERT
# ============================================

def insert_bst(root, val):
    """
    Correct position dhundo (same logic as search).
    None mil jaye wahan new node create karo.
    Time: O(log n)
    """
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_bst(root.left, val)
    elif val > root.val:
        root.right = insert_bst(root.right, val)
    # equal → ignore (BST: no duplicates by convention)
    return root


# ============================================
# MIN & MAX
# ============================================

def find_min(root):
    """Leftmost node = minimum. O(log n)"""
    if not root: return None
    while root.left:
        root = root.left
    return root.val

def find_max(root):
    """Rightmost node = maximum. O(log n)"""
    if not root: return None
    while root.right:
        root = root.right
    return root.val


# ============================================
# TRACE
# ============================================

print("--- BST Insert Trace ---")
root = None
for v in [5, 3, 7, 1, 4, 6, 8]:
    root = insert_bst(root, v)
    print(f"  insert({v}) → inorder={inorder(root)}")

print(f"\nFinal BST inorder (should be sorted): {inorder(root)}")


# ============================================
# TESTS
# ============================================

print("\n--- BST Search ---")
bst = list_to_tree([4, 2, 6, 1, 3, 5, 7])
print("Search 3:", search_bst(bst, 3).val)        # 3
print("Search 9:", search_bst(bst, 9))             # None
print("Search 4 (root):", search_bst(bst, 4).val) # 4

print("\n--- BST Min/Max ---")
print("Min:", find_min(bst))   # 1
print("Max:", find_max(bst))   # 7
