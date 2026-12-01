# Pattern 5: Tree DP / Bitmask DP

## Two Advanced DP Variants

---

## 5a. Tree DP

DP on a tree — state is computed at each node using results
from its children (post-order: children before parent).

```
Tree:         1
             / \
            2   3
           / \
          4   5

Post-order DFS: 4 → 5 → 2 → 3 → 1
At each node: dp[node] = f(dp[child1], dp[child2], ...)
```

### Classic: House Robber III (LC 337)
At each node, two choices:
- Rob this node:  gain = node.val + dp[left][skip] + dp[right][skip]
- Skip this node: gain = max(dp[left]) + max(dp[right])

```python
def dfs(node):
    if not node: return (0, 0)   # (rob, skip)
    lr, ls = dfs(node.left)
    rr, rs = dfs(node.right)
    rob  = node.val + ls + rs    # rob node → must skip children
    skip = max(lr, ls) + max(rr, rs)   # skip → children free choice
    return (rob, skip)
```

### Classic: Diameter of Binary Tree
At each node: diameter through this node = left_depth + right_depth
dp[node] = max depth of subtree rooted at node

---

## 5b. Bitmask DP

When n is small (≤ 20), use an integer bitmask to represent
a **subset of items**. Each bit = whether item i is included.

```
n=3 items:  bitmask 101 = {item0, item2}  (item1 excluded)

dp[mask] = best answer using exactly the items in mask

To iterate subsets of mask:
  sub = mask
  while sub:
      # process sub
      sub = (sub - 1) & mask   # next subset
```

### Classic: Travelling Salesman Problem (TSP)
dp[mask][i] = min cost to visit all cities in mask, ending at city i

```
dp[1<<i][i] = 0           # start at city i alone
For each mask, each city i in mask, each next city j not in mask:
    dp[mask|(1<<j)][j] = min(dp[mask|(1<<j)][j], dp[mask][i] + dist[i][j])
Answer: min(dp[(1<<n)-1][i] + dist[i][0]) for all i
```

---

## Time & Space

| Problem               | Time           | Space     |
| --------------------- | -------------- | --------- |
| Tree DP (rob/skip)    | O(n)           | O(h)      |
| Tree DP (diameter)    | O(n)           | O(h)      |
| Bitmask TSP           | O(2^n * n²)    | O(2^n * n)|
| Bitmask Assign (n≤20) | O(2^n * n)     | O(2^n)    |

---

## Files in This Section

| File                 | Problems                                              |
| -------------------- | ----------------------------------------------------- |
| `01_tree_dp.py`      | House Robber III (LC 337), Binary Tree Cameras (LC 968), Max Path Sum (LC 124) |
| `02_bitmask_dp.py`   | TSP, Assign Tasks (LC 1349), Distribute Repeating Integers (LC 1655) |
