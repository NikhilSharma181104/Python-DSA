# Pattern 3: Recursion Top-Down

## What is it?

Top-Down = **Parent se child ko information pass karo** (parameters mein).
Root pe state/computation start hoti hai, aur neeche propagate hoti hai.

```
         root (start here with target=22)
        /    \
      node    node   ← receive: remaining=22-root.val
      / \     / \
    ...  ...        ← receive: remaining-=node.val
```

---

## Top-Down vs Bottom-Up

| Aspect      | Top-Down                          | Bottom-Up (Postorder)            |
| ----------- | --------------------------------- | -------------------------------- |
| Direction   | Root → Leaf (downward)            | Leaf → Root (upward)             |
| Info flow   | Parent passes state to child      | Child returns value to parent    |
| Parameters  | State grows in params             | Return values from children      |
| When to use | Path tracking, target subtraction | Height, diameter, balance        |
| Example     | Path Sum (subtract target)        | Max Path Sum (gather from below) |

---

## Top-Down Template

```python
def top_down(node, state):
    if not node: return
    # Update state using current node
    new_state = update(state, node.val)
    # Base case: leaf
    if not node.left and not node.right:
        check(new_state)
        return
    # Pass new_state DOWN to children
    top_down(node.left,  new_state)
    top_down(node.right, new_state)
```

---

## Problems Table

| File                | Problem     | LC  | State Passed Down |
| ------------------- | ----------- | --- | ----------------- |
| `01_path_sum.py`    | Path Sum    | 112 | remaining target  |
| `02_path_sum_ii.py` | Path Sum II | 113 | current path list |
