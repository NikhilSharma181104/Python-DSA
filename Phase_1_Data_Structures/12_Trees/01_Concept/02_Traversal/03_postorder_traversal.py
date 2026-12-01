"""
Postorder Traversal — Left → Right → Root
LeetCode 145 — https://leetcode.com/problems/binary-tree-postorder-traversal/

Input:  [1, 2, 3, 4, 5]
Output: [4, 5, 2, 3, 1]

Use case: Delete tree (children pehle), evaluate expression tree,
          bottom-up computations (height, diameter)

Time: O(n), Space: O(h)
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

def postorder_recursive(root):
    """Left → Right → Root. Time: O(n), Space: O(h)"""
    if not root:
        return []
    return (postorder_recursive(root.left) +
            postorder_recursive(root.right) +
            [root.val])


# ============================================
# APPROACH 2: ITERATIVE (Two Stack Trick)
# ============================================

def postorder_iterative(root):
    """
    Trick: Preorder (Root→Right→Left) ka result reverse karo
           → Left→Right→Root = Postorder!

    Preorder ka modification: push left THEN right (instead of right then left)
    → Result = Root, Right, Left
    → Reverse → Left, Right, Root = Postorder ✅

    Time: O(n), Space: O(n)
    """
    if not root:
        return []

    stack = [root]
    result = []

    while stack:
        node = stack.pop()
        result.append(node.val)
        # Left pehle push (right baad mein pop hoga → Root,R,L order)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)

    return result[::-1]   # reverse → L, R, Root


# ============================================
# TESTS
# ============================================

print("--- Postorder Traversal ---")
print(postorder_recursive(list_to_tree([1, 2, 3, 4, 5])))   # [4,5,2,3,1]
print(postorder_iterative(list_to_tree([1, 2, 3, 4, 5])))   # [4,5,2,3,1]
print(postorder_recursive(list_to_tree([1])))                # [1]
print(postorder_recursive(list_to_tree([])))                 # []
