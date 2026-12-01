# Pattern 5: Path-Based Problems

## What is a Path?

Path = sequence of nodes jahan **consecutive pairs ka parent-child edge** hota hai.
Path start/end anywhere — root ya leaf hona zaroori nahi!

```
        1
       / \
      2   3
     / \
    4   5

Valid paths:
  4 → 2 → 5       (through node 2)
  4 → 2 → 1 → 3   (through root)
  2 → 1 → 3       (through root)
  1               (single node)

"Path can go through any node — it can bend at one node"
```

---

## Key Insight — Path Bends at One Node

Jab ek path ek node pe "bend" karta hai (left se aaye + right tak jaye),
woh node path ka "apex" hai. Woh path usse upar propagate nahi ho sakti.

```
Path 4 → 2 → 5: bends at node 2
  Node 2 contributes: left_gain(4) + node_2 + right_gain(5)

But when propagating to parent (node 1):
  Node 2 can only extend ONE direction (left or right, not both)
  So contribution to parent = node_2 + max(left_gain, right_gain)
```

---

## Max Path Sum Template

```python
max_sum = float('-inf')  # Global max

def gain(node):
    if not node: return 0
    left_gain  = max(gain(node.left),  0)  # Negative hoga toh 0 (ignore)
    right_gain = max(gain(node.right), 0)
    # Path through current node (bend yahan)
    global max_sum
    max_sum = max(max_sum, node.val + left_gain + right_gain)
    # Parent ko sirf ek side extend kar sakte hain
    return node.val + max(left_gain, right_gain)
```

---

## Diameter Template

```python
diameter = [0]  # Global max diameter

def height(node):
    if not node: return 0
    left_h  = height(node.left)
    right_h = height(node.right)
    # Diameter through this node = left_h + right_h
    diameter[0] = max(diameter[0], left_h + right_h)
    return 1 + max(left_h, right_h)
```

---

## Time & Space

- Time: O(n) — single DFS
- Space: O(h) recursive stack

---

## Problems Table

| File                          | Problem                   | LC  |
| ----------------------------- | ------------------------- | --- |
| `01_max_path_sum.py`          | Binary Tree Max Path Sum  | 124 |
| `02_diameter_height_depth.py` | Diameter + Height + Depth | 543 |
