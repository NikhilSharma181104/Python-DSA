# Pattern 1: DFS Traversal — Pre / In / Post Order

## What is it?

DFS (Depth First Search) tree mein **deep first** jata hai — root se leaf tak, phir backtrack.
Teen variants hain: Preorder, Inorder, Postorder.

```
Tree:
        1
       / \
      2   3
     / \
    4   5

Preorder  (Root → L → R):  1  2  4  5  3   ← Root pehle
Inorder   (L → Root → R):  4  2  5  1  3   ← Root beech mein (BST = sorted!)
Postorder (L → R → Root):  4  5  2  3  1   ← Root aakhir (bottom-up)
```

---

## When to Use Which

| Order     | Visit Timing | Use Case                                     |
| --------- | ------------ | -------------------------------------------- |
| Preorder  | Root first   | Tree copy, serialize, root-to-leaf paths     |
| Inorder   | Root middle  | BST sorted order, kth smallest, validate BST |
| Postorder | Root last    | Height, diameter, balance, delete tree       |

---

## Templates

### Preorder Template

```python
def preorder(root, ...params):
    if not root: return
    # process root (PEHLE)
    preorder(root.left, ...params)
    preorder(root.right, ...params)
```

### Inorder Template

```python
def inorder(root):
    if not root: return
    inorder(root.left)
    # process root (BEECH MEIN)
    inorder(root.right)
```

### Postorder Template

```python
def postorder(root):
    if not root: return 0  # or None
    left_val  = postorder(root.left)
    right_val = postorder(root.right)
    # process root using left_val + right_val (AAKHIR MEIN)
    return result
```

---

## Time & Space

- Time: O(n) — har node ek baar
- Space: O(h) recursive stack (h = height = O(log n) balanced, O(n) skewed)

---

## Problems Table

| File                       | Problem                         | Pattern Used  |
| -------------------------- | ------------------------------- | ------------- |
| `01_preorder_problems.py`  | Root-to-leaf paths, path finder | Preorder DFS  |
| `02_inorder_problems.py`   | Kth Smallest BST (LC 230)       | Inorder DFS   |
| `02_inorder_problems.py`   | Validate BST via inorder        | Inorder DFS   |
| `03_postorder_problems.py` | Tree height                     | Postorder DFS |
| `03_postorder_problems.py` | Check balanced (LC 110)         | Postorder DFS |
