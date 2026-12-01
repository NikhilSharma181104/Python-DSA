# Pattern 4: Recursion Bottom-Up

## What is it?

Bottom-Up = **Children se information gather karo, parent ko return karo**.
Leaf nodes se shuru hota hai computation, phir root tak bubble up hota hai.

```
        root ← receives from children, computes final result
       /    \
     node    node  ← receives from their children
     / \     / \
  leaf leaf leaf leaf  ← base case: return 0 or 1
```

---

## Top-Down vs Bottom-Up (Comparison)

| Aspect      | Top-Down                   | Bottom-Up                       |
| ----------- | -------------------------- | ------------------------------- |
| Direction   | Root → Leaf                | Leaf → Root                     |
| Info flow   | Parameters pass DOWN       | Return values come UP           |
| Base case   | At leaf or None            | At None (return 0)              |
| When to use | Path tracking, subtraction | Height, balance, diameter       |
| Template    | Pass state in params       | Use return values from children |

---

## Bottom-Up Template

```python
def bottom_up(node):
    if not node: return 0  # Base case

    left_val  = bottom_up(node.left)   # Get from left child
    right_val = bottom_up(node.right)  # Get from right child

    # Compute at current node using children's values
    result = combine(left_val, right_val, node.val)
    return result
```

---

## Problems Table

| File                  | Problem              | LC  | What children return |
| --------------------- | -------------------- | --- | -------------------- |
| `01_tree_height.py`   | Max Depth            | 104 | height               |
| `02_balanced_tree.py` | Balanced Binary Tree | 110 | height or -1         |
