# Fenwick Tree (Binary Indexed Tree) — Prefix Query

## What is a Fenwick Tree?

A compact, implicit tree structure stored as a flat array. Each index `i`
is responsible for storing the sum of a specific range of the original array,
determined by the **lowest set bit** of `i` (written `i & -i`).

```
Index i is responsible for the range [i - lowbit(i) + 1 .. i]
where lowbit(i) = i & (-i)

i=6 = 0110 → lowbit=2 → covers indices [5..6] (length 2)
i=4 = 0100 → lowbit=4 → covers indices [1..4] (length 4)
i=8 = 1000 → lowbit=8 → covers indices [1..8] (length 8)
```

---

## Two Core Operations

### Update: add `delta` at index `i` (1-indexed)

Walk upward through ancestors by adding `lowbit(i)`.

```python
def add(i, delta):
    while i <= n:
        tree[i] += delta
        i += i & (-i)    # move to next ancestor
```

```
Update i=3 (n=8):
  i=3  (0011): tree[3] += delta
  i=4  (0100): tree[4] += delta   (3 + 3&-3 = 3+1 = 4)
  i=8  (1000): tree[8] += delta   (4 + 4&-4 = 4+4 = 8)
  i=16 > 8: stop
```

### Prefix Query: sum of [1..i] (1-indexed)

Walk downward through sub-problems by subtracting `lowbit(i)`.

```python
def prefix(i):
    s = 0
    while i > 0:
        s += tree[i]
        i -= i & (-i)    # move to previous sub-problem
    return s
```

```
Query prefix(6):
  i=6  (0110): s += tree[6]   (covers [5..6])
  i=4  (0100): s += tree[4]   (covers [1..4])
  i=0: stop
  Total: tree[6] + tree[4] = sum[5..6] + sum[1..4] = sum[1..6]  ✓
```

### Range Query: sum of [l..r] (0-indexed)

```python
def range_sum(l, r):
    return prefix(r+1) - prefix(l)   # convert to 1-indexed prefix
```

---

## BIT Array Layout

```
arr =  [  _, 1,  3,  2,  7,  9, 11,  0,  5]   (1-indexed, ignore _)
tree = [  _, 1,  4,  2, 13,  9, 20,  0, 38]

tree[1] covers [1..1] = 1
tree[2] covers [1..2] = 4   (1+3)
tree[3] covers [3..3] = 2
tree[4] covers [1..4] = 13  (1+3+2+7)
tree[5] covers [5..5] = 9
tree[6] covers [5..6] = 20  (9+11)
tree[7] covers [7..7] = 0
tree[8] covers [1..8] = 38  (all)
```

---

## BIT for Range Updates

Two BITs can handle range-add + range-sum:

```
To add val to [l..r]:
  bit1.add(l,   val)
  bit1.add(r+1, -val)

Prefix sum up to i:
  Using bit1 (difference array) + bit2:
  sum[1..i] = bit1.prefix(i)*i - bit2.prefix(i)
```

This requires maintaining two BIT arrays.

---

## BIT vs Segment Tree

| | Fenwick Tree | Segment Tree |
|--|--|--|
| Code lines | ~15 | ~50 |
| Range query | O(log n) prefix only | O(log n) any range |
| Range update | Needs 2 BITs | O(log n) with lazy |
| Non-invertible ops | ✗ (no min/max) | ✓ |
| Space | O(n) | O(4n) |

---

## Time & Space

| Operation | Time |
|-----------|------|
| Build | O(n) or O(n log n) |
| Point update | O(log n) |
| Prefix query | O(log n) |
| Range query | O(log n) |
| Space | O(n) |

---

## Related LeetCode Problems

| # | Problem | Difficulty |
|---|---------|------------|
| 307 | Range Sum Query — Mutable | Medium |
| 315 | Count of Smaller Numbers After Self | Hard |
| 327 | Count of Range Sum | Hard |
| 493 | Reverse Pairs | Hard |

---

## Files in This Section

| File | Content |
|------|---------|
| `01_fenwick_tree.py` | BIT (point update + prefix query), range update BIT, LC307, count inversions |
