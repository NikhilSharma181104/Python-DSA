# Segment Tree — Lazy Propagation

## Why Lazy Propagation?

Without lazy propagation, a **range update** (e.g., add 5 to every element
in [l..r]) requires updating all affected leaf nodes individually → O(n log n).

Lazy propagation defers updates: store a **pending update tag** at each node
and only push it down when necessary. This reduces range update to O(log n).

---

## The Core Idea

```
"Don't update all children immediately.
 Mark the current node with a lazy tag.
 Push the tag down only when you need to visit children."
```

When we visit a node and it has a pending tag, we:
1. Apply the tag to the node's own value (update aggregate).
2. Push the tag to both children.
3. Clear the tag on the current node.

This is called a **push-down** (or `propagate`).

---

## Lazy Tag Semantics (for Add Updates)

```
lazy[node] = pending addition to ALL elements in node's range

Apply tag to node:
  tree[node] += lazy[node] * (r - l + 1)   # sum increases by tag × length

Push down to children:
  lazy[2*node]   += lazy[node]
  lazy[2*node+1] += lazy[node]
  lazy[node]      = 0   # clear current tag
```

---

## Three Operations

### Range Update: add `val` to all elements in [ul..ur]

```python
def range_update(node, l, r, ul, ur, val):
    if ur < l or r < ul: return        # no overlap
    if ul <= l and r <= ur:            # full coverage
        tree[node] += val*(r-l+1)      # apply directly
        lazy[node] += val              # mark children for later
        return
    push_down(node, l, r)              # partial: push first, then recurse
    mid = (l+r)//2
    range_update(2*node,   l,   mid, ul, ur, val)
    range_update(2*node+1, mid+1, r, ul, ur, val)
    tree[node] = tree[2*node] + tree[2*node+1]   # pull up
```

### Range Query: sum of [ql..qr]

```python
def range_query(node, l, r, ql, qr):
    if qr < l or r < ql: return 0
    if ql <= l and r <= qr: return tree[node]
    push_down(node, l, r)              # push before visiting children
    mid = (l+r)//2
    return (range_query(2*node,   l,   mid, ql, qr) +
            range_query(2*node+1, mid+1, r, ql, qr))
```

### Push Down

```python
def push_down(node, l, r):
    if lazy[node] != 0:
        mid = (l+r)//2
        # Apply tag to left child
        tree[2*node]   += lazy[node] * (mid-l+1)
        lazy[2*node]   += lazy[node]
        # Apply tag to right child
        tree[2*node+1] += lazy[node] * (r-mid)
        lazy[2*node+1] += lazy[node]
        lazy[node]      = 0     # clear this node's tag
```

---

## Trace: Range Update then Query

```
arr = [1, 3, 2, 7, 9, 11]
Add 2 to [1..4]:

  node1=[0..5] partial → push_down(no-op), recurse
    node2=[0..2] partial → push_down, recurse
      node4=[0..1] partial → push_down, recurse
        node8=[0..0] no overlap
        node9=[1..1] full → tree[9]+=2=5, lazy[9]+=2
      node5=[2..2] full → tree[5]+=2=4, lazy[5]+=2
    node3=[3..5] partial → push_down, recurse
      node6=[3..4] full → tree[6]+=2*2=20, lazy[6]+=2
      node7=[5..5] no overlap

After update:
  arr conceptually = [1, 5, 4, 9, 11, 11]
  (lazy tags not yet applied to leaves until next access)

Query sum [0..5]:
  node1 = full → 49  ✓
```

---

## Types of Lazy Tags

| Update Type | Tag Value | Apply to Node | Compose Tags |
|-------------|-----------|---------------|--------------|
| Add k to range | `k` | `node += k × len` | `tag += k` |
| Set range to k | `k` | `node = k × len` | `tag = k` (overwrite) |
| Multiply by k | `k` | `node *= k` | `tag *= k` |

For "set" operations the compose rule is **overwrite**, not add.
For combined add+set, need both fields in lazy tag.

---

## Time & Space

| Operation | Time |
|-----------|------|
| Build | O(n) |
| Range update | O(log n) |
| Range query | O(log n) |
| Space | O(4n) nodes + O(4n) lazy tags |

---

## Related LeetCode Problems

| # | Problem | Difficulty |
|---|---------|------------|
| 307 | Range Sum Query — Mutable (point update) | Medium |
| 1109 | Corporate Flight Bookings | Medium |
| 732 | My Calendar III | Hard |
| 699 | Falling Squares | Hard |
| 715 | Range Module | Hard |

---

## Files in This Section

| File | Content |
|------|---------|
| `01_lazy_segment_tree.py` | Add-lazy tree, set-lazy tree, LC1109, LC732 |
