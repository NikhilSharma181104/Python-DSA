# Pattern 1: Monotonic Stack — The Technique

## What is it?

Ek stack jisme elements ek specific order mein hote hain —
ya to **strictly increasing** ya **strictly decreasing** (bottom se top tak).

```
Monotonic Increasing Stack (bottom → top):
  [1, 3, 5, 8]  ← each element > previous
  Use: Next Smaller, Previous Smaller, Histogram, Rain Water

Monotonic Decreasing Stack (bottom → top):
  [9, 6, 4, 2]  ← each element < previous
  Use: Next Greater, Previous Greater, Temperatures, Span
```

Jab bhi order violate hone lage, stack se pop karte hain — popped element ka answer mil jaata hai.

---

## Core Rule

| Stack Type | Maintain Order | Pop Condition   | What Pop Gives     |
| ---------- | -------------- | --------------- | ------------------ |
| Increasing | small → large  | `top > current` | NSE (Next Smaller) |
| Decreasing | large → small  | `top < current` | NGE (Next Greater) |

---

## Two Sub-Types

### Increasing Stack Template

```python
stack = []
for i in range(n):
    while stack and nums[stack[-1]] > nums[i]:   # pop if top is larger
        idx = stack.pop()
        result[idx] = nums[i]   # nums[i] = NSE for nums[idx]
    stack.append(i)
```

### Decreasing Stack Template

```python
stack = []
for i in range(n):
    while stack and nums[stack[-1]] < nums[i]:   # pop if top is smaller
        idx = stack.pop()
        result[idx] = nums[i]   # nums[i] = NGE for nums[idx]
    stack.append(i)
```

---

## All 4 Variants (NGE / NSE / PGE / PSE)

| Variant                | Stack Type | Traverse | On Pop                |
| ---------------------- | ---------- | -------- | --------------------- |
| NGE (Next Greater)     | Decreasing | L → R    | result[pop] = current |
| NSE (Next Smaller)     | Increasing | L → R    | result[pop] = current |
| PGE (Previous Greater) | Decreasing | L → R    | result[i] = stack top |
| PSE (Previous Smaller) | Increasing | L → R    | result[i] = stack top |

---

## Time & Space

- Time: O(n) — har element at most ek baar push aur ek baar pop
- Space: O(n)

---

## Files in This Folder

| File                         | Topic                                  |
| ---------------------------- | -------------------------------------- |
| `01_increasing_stack.py`     | Increasing stack technique + NSE + PSE |
| `02_decreasing_stack.py`     | Decreasing stack technique + NGE + PGE |
| `03_previous_variants.py`    | PGE, PSE — all 4 variants side by side |
| `04_next_greater_element.py` | LC 496 — NGE with hashmap              |
| `05_next_smaller_element.py` | NSE — custom problem                   |
| `06_daily_temperatures.py`   | LC 739 — Daily Temperatures            |
