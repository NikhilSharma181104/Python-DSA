"""
Morris Traversal — O(1) Space Tree Traversal
Named after J.H. Morris, 1979.

Normal traversal: O(h) space (stack/recursion).
Morris: O(1) space — tree ke NULL pointers temporarily "thread" karo.

Key idea:
  Inorder mein, node ke left subtree ka rightmost node
  ka right pointer NULL hota hai (woh next node hota hai inorder mein).
  → Temporarily us pointer ko current node ki taraf point karo.
  → Is "thread" se wapas aa sakte hain bina stack ke.

Time: O(n) — har node max 2 baar visit hota hai
Space: O(1) — no stack/recursion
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
# MORRIS INORDER
# ============================================

def morris_inorder(root):
    """
    Algorithm:
    1. curr = root
    2. Jab tak curr != None:
       a. Agar no left child → visit curr, go right
       b. Agar left child hai:
          - Left subtree ka rightmost node dhundo (inorder predecessor)
          - Agar predecessor.right == None (not threaded yet):
              → Thread karo: predecessor.right = curr
              → Go left
          - Agar predecessor.right == curr (already threaded):
              → Unthread: predecessor.right = None
              → Visit curr
              → Go right

    Time: O(n), Space: O(1)
    """
    result = []
    curr = root

    while curr:
        if not curr.left:
            result.append(curr.val)   # visit
            curr = curr.right
        else:
            # Left subtree ka rightmost dhundo
            predecessor = curr.left
            while predecessor.right and predecessor.right != curr:
                predecessor = predecessor.right

            if not predecessor.right:
                predecessor.right = curr   # thread
                curr = curr.left
            else:
                predecessor.right = None   # unthread
                result.append(curr.val)    # visit
                curr = curr.right

    return result


# ============================================
# MORRIS PREORDER
# ============================================

def morris_preorder(root):
    """
    Same as Morris Inorder but visit BEFORE going left.

    Time: O(n), Space: O(1)
    """
    result = []
    curr = root

    while curr:
        if not curr.left:
            result.append(curr.val)   # visit
            curr = curr.right
        else:
            predecessor = curr.left
            while predecessor.right and predecessor.right != curr:
                predecessor = predecessor.right

            if not predecessor.right:
                result.append(curr.val)    # visit BEFORE going left
                predecessor.right = curr   # thread
                curr = curr.left
            else:
                predecessor.right = None   # unthread
                curr = curr.right          # no visit here (already visited)

    return result


# ============================================
# TESTS
# ============================================

print("--- Morris Inorder ---")
root = list_to_tree([1, 2, 3, 4, 5])
print("Morris Inorder:", morris_inorder(root))   # [4,2,5,1,3]

bst = list_to_tree([4, 2, 6, 1, 3, 5, 7])
print("BST Morris Inorder (should be sorted):", morris_inorder(bst))   # [1,2,3,4,5,6,7]

print("\n--- Morris Preorder ---")
root2 = list_to_tree([1, 2, 3, 4, 5])
print("Morris Preorder:", morris_preorder(root2))  # [1,2,4,5,3]

print("\n--- Space Comparison ---")
print("Regular traversal: O(h) space — recursion call stack")
print("Morris traversal:  O(1) space — uses tree's own NULL pointers")
