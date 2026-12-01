"""
Serialize and Deserialize Binary Tree
LeetCode 297 — https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

Serialize: tree → string
Deserialize: string → tree

Approach: BFS level-order with 'N' for null nodes.

Input:  [1,2,3,None,None,4,5]
String: "1,2,3,N,N,4,5"

Time: O(n), Space: O(n)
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

def tree_to_list(root):
    if not root: return []
    result, q = [], deque([root])
    while q:
        node = q.popleft()
        if node: result.append(node.val); q.append(node.left); q.append(node.right)
        else: result.append(None)
    while result and result[-1] is None: result.pop()
    return result


class Codec:
    def serialize(self, root):
        """BFS → comma-separated string, 'N' for None."""
        if not root: return ""
        q = deque([root])
        parts = []
        while q:
            node = q.popleft()
            if node:
                parts.append(str(node.val))
                q.append(node.left)
                q.append(node.right)
            else:
                parts.append("N")
        return ",".join(parts)

    def deserialize(self, data):
        """Comma-separated string → tree."""
        if not data: return None
        vals = data.split(",")
        root = TreeNode(int(vals[0]))
        q = deque([root])
        i = 1
        while q and i < len(vals):
            node = q.popleft()
            if i < len(vals) and vals[i] != "N":
                node.left = TreeNode(int(vals[i]))
                q.append(node.left)
            i += 1
            if i < len(vals) and vals[i] != "N":
                node.right = TreeNode(int(vals[i]))
                q.append(node.right)
            i += 1
        return root


print("--- Serialize / Deserialize ---")
codec = Codec()
root = list_to_tree([1,2,3,None,None,4,5])
serialized = codec.serialize(root)
print("Serialized:", serialized)

deserialized = codec.deserialize(serialized)
print("Deserialized:", tree_to_list(deserialized))  # [1,2,3,4,5] or similar

# Empty tree
print("Empty:", codec.serialize(None))
print("Empty deserialize:", codec.deserialize(""))
