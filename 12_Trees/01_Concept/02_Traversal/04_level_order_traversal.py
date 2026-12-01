"""
Level Order Traversal — BFS
LeetCode 102 — https://leetcode.com/problems/binary-tree-level-order-traversal/

Input:  [3, 9, 20, None, None, 15, 7]
Output: [[3], [9, 20], [15, 7]]

Use case: Level-based problems, shortest path, right side view

Time: O(n), Space: O(w) — w = max width of tree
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
# SOLUTION: BFS with deque
# ============================================

def level_order(root):
    """
    Har level ke nodes ek saath process karo.
    Queue mein current level ke saare nodes hote hain.
    Unhe pop karke unke children push karo.

    Time: O(n), Space: O(w)
    """
    if not root:
        return []

    result = []
    q = deque([root])

    while q:
        level_size = len(q)   # is level ke kitne nodes hain
        level = []

        for _ in range(level_size):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        result.append(level)

    return result


# ============================================
# TRACE
# ============================================

print("--- Level Order Trace: [3,9,20,None,None,15,7] ---")
root = list_to_tree([3, 9, 20, None, None, 15, 7])
q = deque([root])
level_num = 0
while q:
    size = len(q)
    level = []
    for _ in range(size):
        node = q.popleft()
        level.append(node.val)
        if node.left: q.append(node.left)
        if node.right: q.append(node.right)
    print(f"  Level {level_num}: {level}")
    level_num += 1


# ============================================
# TESTS
# ============================================

print("\n--- Level Order Traversal ---")
print(level_order(list_to_tree([3, 9, 20, None, None, 15, 7])))
# [[3], [9, 20], [15, 7]]

print(level_order(list_to_tree([1])))   # [[1]]
print(level_order(list_to_tree([])))    # []
print(level_order(list_to_tree([1, 2, 3, 4, 5, 6, 7])))
# [[1], [2, 3], [4, 5, 6, 7]]
