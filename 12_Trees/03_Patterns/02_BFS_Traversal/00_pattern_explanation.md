# Pattern 2: BFS Traversal — Level Order, Zigzag, Right Side View

## What is it?

BFS (Breadth First Search) = **level by level** tree traverse karo.
Queue (deque) use hoti hai — FIFO ensures same level ke nodes ek saath process hote hain.

```
Tree:
        1
       / \
      2   3
     / \   \
    4   5   6

Level 0: [1]
Level 1: [2, 3]
Level 2: [4, 5, 6]

BFS = Queue mein root se shuru, ek level ke saare nodes process, next level enqueue.
```

---

## Core BFS Template

```python
from collections import deque

def bfs(root):
    if not root: return []
    result = []
    q = deque([root])
    while q:
        level_size = len(q)          # ← Is level ke kitne nodes hain
        level = []
        for _ in range(level_size):  # ← Sirf is level ke nodes process karo
            node = q.popleft()
            level.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        result.append(level)
    return result
```

---

## BFS vs DFS — When to Use

| Use BFS when...                | Use DFS when...                  |
| ------------------------------ | -------------------------------- |
| Level-based processing chahiye | Path problems (root to leaf)     |
| Minimum depth / shortest path  | Height, diameter, balance        |
| Right/left side view           | BST operations (inorder)         |
| Zigzag level order             | Tree copy / serialize            |
| Find nodes at specific level   | Postorder bottom-up computations |

---

## Variants

```
Level Order:    → → →     (left to right, every level)
Zigzag:         → → →     even levels left-to-right
                ← ← ←     odd levels right-to-left
Right Side View: only rightmost node of each level
```

---

## Time & Space

- Time: O(n) — har node ek baar
- Space: O(w) — w = max width (worst case O(n) for perfect tree)

---

## Problems Table

| File                       | Problem                           | LC  |
| -------------------------- | --------------------------------- | --- |
| `01_level_order.py`        | Binary Tree Level Order Traversal | 102 |
| `02_zigzag_level_order.py` | Binary Tree Zigzag Level Order    | 103 |
| `03_right_side_view.py`    | Binary Tree Right Side View       | 199 |
