"""
Preorder Traversal — Root → Left → Right
LeetCode 144 — https://leetcode.com/problems/binary-tree-preorder-traversal/

Input:  [1, 2, 3, 4, 5]
Output: [1, 2, 4, 5, 3]

Use case: copy tree, serialize, path from root to nodes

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

def preorder_recursive(root):
    """Root → Left → Right. Time: O(n), Space: O(h)"""
    if not root:
        return []
    return [root.val] + preorder_recursive(root.left) + preorder_recursive(root.right)


# ============================================
# APPROACH 2: ITERATIVE (Stack)
# ============================================

def preorder_iterative(root):
    """
    Stack use karo.
    Root push → pop → visit → push right THEN left
    (left ko baad mein process karne ke liye, stack LIFO hai)

    Time: O(n), Space: O(h)
    """
    if not root:
        return []

    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        result.append(node.val)
        # Right pehle push karo (LIFO → left process hoga pehle)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return result


# ============================================
# TRACE
# ============================================

print("--- Preorder Trace: [1,2,3,4,5] ---")
root = list_to_tree([1, 2, 3, 4, 5])
print("""
       1
      / \\
     2   3
    / \\
   4   5

Expected: [1, 2, 4, 5, 3]
""")
print()

stack = [root]
step = 0
result = []
while stack:
    node = stack.pop()
    result.append(node.val)
    print(f"  step {step}: visit {node.val}, stack={[n.val for n in stack]}", end="")
    if node.right:
        stack.append(node.right)
    if node.left:
        stack.append(node.left)
    print(f" → push children → stack={[n.val for n in stack]}")
    step += 1
print(f"  Preorder: {result}")


# ============================================
# TESTS
# ============================================

print("\n--- Preorder Traversal ---")
print(preorder_recursive(list_to_tree([1, 2, 3, 4, 5])))   # [1,2,4,5,3]
print(preorder_iterative(list_to_tree([1, 2, 3, 4, 5])))   # [1,2,4,5,3]

print(preorder_recursive(list_to_tree([1])))                # [1]
print(preorder_recursive(list_to_tree([])))                 # []
print(preorder_recursive(list_to_tree([1, 2, None, 3])))   # [1,2,3]
