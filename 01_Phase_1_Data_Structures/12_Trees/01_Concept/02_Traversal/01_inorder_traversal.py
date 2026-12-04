"""
Inorder Traversal — Left → Root → Right
LeetCode 94 — https://leetcode.com/problems/binary-tree-inorder-traversal/

Input:  [1, 2, 3, 4, 5]
Output: [4, 2, 5, 1, 3]

Key property: BST ka inorder traversal = sorted order!
Use case: BST sorted output, kth smallest, BST validation

Time: O(n), Space: O(h) — h = height
"""

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

def list_to_tree(vals):
    if not vals or vals[0] is None: 
        return None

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
# APPROACH 1: RECURSIVE
# ============================================

def inorder_recursive(root):
    """
    Left → Root → Right.
    Time: O(n), Space: O(h) call stack
    """
    if not root:
        return []
    return inorder_recursive(root.left) + [root.val] + inorder_recursive(root.right)


# ============================================
# APPROACH 2: ITERATIVE (Explicit Stack)
# ============================================

def inorder_iterative(root):
    """
    curr pointer se sabse left tak jao (push karte jao).
    Pop karo, visit karo, phir right pe jao.

    Time: O(n), Space: O(h)
    """
    result = []
    stack = []
    curr = root

    while curr or stack:
        # Sabse left tak jao
        while curr:
            stack.append(curr)
            curr = curr.left

        # Visit
        curr = stack.pop()
        result.append(curr.val)

        # Right subtree process karo
        curr = curr.right

    return result


# ============================================
# TRACE
# ============================================

print("--- Inorder Trace: [1,2,3,4,5] ---")
print("""
       1
      / \\
     2   3
    / \\
   4   5

Expected: [4, 2, 5, 1, 3]
""")

root = list_to_tree([1, 2, 3, 4, 5])
stack = []
curr = root
result = []
step = 0

while curr or stack:
    while curr:
        stack.append(curr)
        print(f"  step {step}: go left, push {curr.val}, stack={[n.val for n in stack]}")
        curr = curr.left
        step += 1
    curr = stack.pop()
    result.append(curr.val)
    print(f"  step {step}: pop {curr.val}, visit → result={result}")
    step += 1
    curr = curr.right

print(f"\n  Inorder: {result}")


# ============================================
# BST PROPERTY DEMO
# ============================================

print("\n--- BST Inorder = Sorted ---")
bst = list_to_tree([4, 2, 6, 1, 3, 5, 7])
print("BST inorder:", inorder_recursive(bst))   # [1,2,3,4,5,6,7] — sorted!


# ============================================
# TESTS
# ============================================

print("\n--- Inorder Traversal ---")
print(inorder_recursive(list_to_tree([1, 2, 3, 4, 5])))   # [4,2,5,1,3]
print(inorder_iterative(list_to_tree([1, 2, 3, 4, 5])))   # [4,2,5,1,3]
print(inorder_recursive(list_to_tree([1])))                # [1]
print(inorder_recursive(list_to_tree([])))                 # []
