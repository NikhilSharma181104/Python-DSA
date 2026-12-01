# Pattern 6: BST (Binary Search Tree)

## What is a BST?

BST property: **left < root < right** — har subtree pe apply hota hai.

```
Valid BST:           NOT BST (6 > 5 but is in left subtree of 5's parent):
       5                     5
      / \                   / \
     3   7                 3   7
    / \ / \               / \ /
   2  4 6  8             2  4 6
                               ↑ violation: 6 > 5, should be right of 5
```

---

## Why BST?

| Operation | Unsorted Array | Sorted Array | BST (balanced) |
| --------- | -------------- | ------------ | -------------- |
| Search    | O(n)           | O(log n)     | O(log n)       |
| Insert    | O(1)           | O(n)         | O(log n)       |
| Delete    | O(n)           | O(n)         | O(log n)       |

BST = dynamic sorted data structure.

---

## When to Use?

- "BST mein element dhundo/insert/delete karo"
- "Kth smallest/largest element"
- "BST validate karo"
- "BST ka inorder = sorted array"
- "Two nodes ka LCA in BST"

---

## Templates

```python
# BST Search
def search(root, val):
    if not root or root.val == val: return root
    if val < root.val: return search(root.left, val)
    return search(root.right, val)

# BST Insert
def insert(root, val):
    if not root: return TreeNode(val)
    if val < root.val: root.left = insert(root.left, val)
    else: root.right = insert(root.right, val)
    return root

# BST Delete (3 cases)
def delete(root, val):
    if not root: return None
    if val < root.val:
        root.left = delete(root.left, val)
    elif val > root.val:
        root.right = delete(root.right, val)
    else:
        if not root.left: return root.right   # case 1 & 2
        if not root.right: return root.left
        # case 3: two children → inorder successor (min of right)
        successor = root.right
        while successor.left: successor = successor.left
        root.val = successor.val
        root.right = delete(root.right, successor.val)
    return root

# BST Validate
def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    if not root: return True
    if not (min_val < root.val < max_val): return False
    return (is_valid_bst(root.left, min_val, root.val) and
            is_valid_bst(root.right, root.val, max_val))
```

---

## Time & Space

| Operation | Balanced BST | Skewed BST |
| --------- | ------------ | ---------- |
| Search    | O(log n)     | O(n)       |
| Insert    | O(log n)     | O(n)       |
| Delete    | O(log n)     | O(n)       |
| Inorder   | O(n)         | O(n)       |

---

## Problems in This Folder

| File                      | Problem                      | Difficulty |
| ------------------------- | ---------------------------- | ---------- |
| `01_bst_insert_search.py` | BST insert, search, min, max | Easy       |
| `02_bst_delete.py`        | Delete node in BST (LC 450)  | Medium     |
| `03_bst_validation.py`    | Validate BST (LC 98)         | Medium     |
