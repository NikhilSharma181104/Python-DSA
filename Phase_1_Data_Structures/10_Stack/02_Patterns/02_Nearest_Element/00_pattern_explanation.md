# Pattern 2: Nearest Element

## What is it?

Har element ke liye uska **nearest** greater/smaller element dhundo —
right side (next) ya left side (previous).

```
arr = [2, 1, 5, 3, 6]

NGE (Next Greater):      [5, 5, 6, 6, -1]
NSE (Next Smaller):      [1, -1, 3, -1, -1]
PGE (Previous Greater):  [-1, 2, -1, 5, -1]
PSE (Previous Smaller):  [-1, -1, 1, 1, 3]
```

---

## When to Use?

- "Right side mein pehla bada/chota element dhundo"
- "Left side mein pehla bada/chota element dhundo"
- "Span/width calculate karo (how far until blocked)"
- "Visible buildings / buildings with view"

---

## Quick Reference

| Problem                  | Stack Type | Direction                    |
| ------------------------ | ---------- | ---------------------------- |
| Next Greater Element     | Decreasing | L → R, pop on smaller        |
| Next Smaller Element     | Increasing | L → R, pop on larger         |
| Previous Greater Element | Decreasing | L → R, check top before push |
| Previous Smaller Element | Increasing | L → R, check top before push |

---

## Template: All 4 in One Pass (NGE + PSE combined)

```python
# Often NGE and PSE are needed together (e.g., histogram area)
nge_stack = []   # decreasing
pse_stack = []   # increasing (values)

for i in range(n):
    # NGE
    while nge_stack and nums[nge_stack[-1]] < nums[i]:
        nge[nge_stack.pop()] = nums[i]
    nge_stack.append(i)

    # PSE
    while pse_stack and pse_stack[-1] >= nums[i]:
        pse_stack.pop()
    pse[i] = pse_stack[-1] if pse_stack else -1
    pse_stack.append(nums[i])
```

---

## Time & Space

- Time: O(n) — single pass for each variant
- Space: O(n)

---

## Files in This Folder

| File                         | Topic                             | Difficulty |
| ---------------------------- | --------------------------------- | ---------- |
| `01_next_greater_element.py` | NGE — right side greater (LC 496) | Easy       |
| `02_next_smaller_element.py` | NSE — right side smaller          | Easy       |
| `03_previous_variants.py`    | PGE + PSE — left side variants    | Easy       |
| `04_all_four_combined.py`    | NGE+NSE+PGE+PSE in one file       | Medium     |
