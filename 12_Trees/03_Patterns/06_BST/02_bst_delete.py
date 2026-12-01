"""
Delete Node in BST
LeetCode 450 — https://leetcode.com/problems/delete-node-in-a-bst/

3 cases:
  1. Leaf node → simply remove (return None)
  2. One child → replace with child
  3. Two children → replace val with inorder successor (min of right subtree),
                    then delete that successor

Input:  root=[5,3,6,2,4,None,7], key=3
Output: [5,4,6,2,None,None,7] or [5,2,6,None,4,None,7]

Time: O(log n) balanced, Space: O(h)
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


def delete_node(root, key):
    """
    Step 1: Find node (BST search).
    Step 2: Delete based on case.

    Case 3 trick: inorder successor = min of right subtree
      → Copy successor val to current node
      → Delete successor from right subtree (it has ≤1 child)

    Time: O(log n), Space: O(h)
    """
    if not root:
        return None

    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        # Found the node to delete
        if not root.left:
            return root.right   # Case 1 (leaf) & Case 2 (only right child)
        if not root.right:
            return root.left    # Case 2 (only left child)

        # Case 3: two children
        # Find inorder successor (min of right subtree)
        successor = root.right
        while successor.left:
            successor = successor.left

        root.val = successor.val              # replace val
        root.right = delete_node(root.right, successor.val)   # delete successor

    return root


# ============================================
# TRACE
# ============================================

print("--- Delete Node Trace ---")
print("Delete 3 from [5,3,6,2,4,None,7]:")
print("""
       5
      / \\
     3   6
    / \\   \\
   2   4   7

  Find 3, case 3 (two children):
    Inorder successor of 3 = min of right subtree = 4
    Replace 3 with 4, delete 4 from right subtree of 3

       5
      / \\
     4   6
    /     \\
   2       7
""")

root = list_to_tree([5, 3, 6, 2, 4, None, 7])
root = delete_node(root, 3)
print(f"After delete(3): inorder={inorder(root)}")   # [2,4,5,6,7]


# ============================================
# TESTS
# ============================================

print("\n--- BST Delete ---")
root = list_to_tree([5, 3, 6, 2, 4, None, 7])
print("Before:", inorder(root))   # [2,3,4,5,6,7]

root = delete_node(root, 3)
print("Delete 3:", inorder(root)) # [2,4,5,6,7]

root = delete_node(root, 5)
print("Delete 5:", inorder(root)) # [2,4,6,7]

root = delete_node(root, 2)
print("Delete 2 (leaf):", inorder(root)) # [4,6,7]
