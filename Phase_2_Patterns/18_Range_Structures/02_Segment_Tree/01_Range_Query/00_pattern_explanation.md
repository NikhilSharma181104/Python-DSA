# Segment Tree — Range Query

## What is a Segment Tree?

A binary tree where each node stores the aggregate of a contiguous
subarray. Node `i` covers range `[l, r]`:
- **Leaf** (l == r): stores `arr[l]`
- **Internal**: stores `f(left_child, right_child)` where f is sum/min/max/GCD…

The tree is stored in a flat array of size 4n (1-indexed, node 1 = root).
Children of node `i` are `2i` (left) and `2i+1` (right).

---

## Tree Structure

```
arr = [1, 3, 2, 7, 9, 11, 0, 5]   (n=8)

                  [0..7]=38
              /               \
         [0..3]=13           [4..7]=25
         /      \            /       \
     [0..1]=4  [2..3]=9  [4..5]=20  [6..7]=5
     /    \    /    \    /     \    /    \
    [0]=1 [1]=3[2]=2 [3]=7[4]=9[5]=11[6]=0[7]=5

Node index (1-based):
  1 → [0..7]=38
  2 → [0..3]=13   3 → [4..7]=25
  4 → [0..1]=4    5 → [2..3]=9    6 → [4..5]=20   7 → [6..7]=5
  8..15 → leaves
```

---

## Three Core Operations

### 1. Build — O(n)

Recursively compute each node bottom-up from leaves.

```python
def build(node, l, r):
    if l == r:
        tree[node] = arr[l]; return
    mid = (l + r) // 2
    build(2*node, l, mid)
    build(2*node+1, mid+1, r)
    tree[node] = tree[2*node] + tree[2*node+1]   # merge
```

### 2. Point Update — O(log n)

Update `arr[i]`. Walk from root to the leaf covering `i`,
update the leaf, then pull up (recompute internal nodes on the path).

```python
def update(node, l, r, i, val):
    if l == r:
        tree[node] = val; return
    mid = (l + r) // 2
    if i <= mid: update(2*node,   l,   mid, i, val)
    else:        update(2*node+1, mid+1, r, i, val)
    tree[node] = tree[2*node] + tree[2*node+1]   # pull up
```

### 3. Range Query — O(log n)

Query aggregate over `[ql, qr]`. At each node:
- **No overlap**: return identity (0 for sum, ∞ for min)
- **Full coverage** (node range ⊆ [ql,qr]): return node value
- **Partial overlap**: recurse into both children, merge results

```python
def query(node, l, r, ql, qr):
    if qr < l or r < ql: return 0         # no overlap
    if ql <= l and r <= qr: return tree[node]  # full coverage
    mid = (l + r) // 2
    return query(2*node, l, mid, ql, qr) + query(2*node+1, mid+1, r, ql, qr)
```

---

## Query Decomposition Trace

```
Query sum [2..5] on arr=[1,3,2,7,9,11,0,5]:

  node1=[0..7] partial → recurse
    node2=[0..3] partial → recurse
      node4=[0..1] no overlap (1<2) → 0
      node5=[2..3] full [2..3]⊆[2..5] → 9
    node3=[4..7] partial → recurse
      node6=[4..5] full [4..5]⊆[2..5] → 20
      node7=[6..7] no overlap (6>5) → 0

  Result: 0 + 9 + 20 + 0 = 29  ✓
```

At most **4 log n** nodes are visited per query.

---

## Supported Aggregates

| Operation | Identity | Merge |
|-----------|----------|-------|
| Sum | 0 | `a + b` |
| Min | +∞ | `min(a, b)` |
| Max | -∞ | `max(a, b)` |
| GCD | 0 | `gcd(a, b)` |
| XOR | 0 | `a ^ b` |
| Product | 1 | `a * b` |

---

## Time & Space

| Operation | Time |
|-----------|------|
| Build | O(n) |
| Point update | O(log n) |
| Range query | O(log n) |
| Space | O(4n) |

---

## Related LeetCode Problems

| # | Problem | Difficulty |
|---|---------|------------|
| 307 | Range Sum Query — Mutable | Medium |
| 315 | Count of Smaller Numbers After Self | Hard |
| 493 | Reverse Pairs | Hard |
| 2407 | Longest Increasing Subsequence II | Hard |

---

## Files in This Section

| File | Content |
|------|---------|
| `01_segment_tree.py` | Generic seg tree (sum/min/max), LC307, coordinate compression |
