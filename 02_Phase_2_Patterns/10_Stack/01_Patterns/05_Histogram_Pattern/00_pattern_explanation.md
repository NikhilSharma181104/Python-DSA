# Pattern 7: Histogram Pattern

## What is it?

Bar chart / histogram pe kaam karo — stack se boundaries dhundo
aur maximum area ya trapped water calculate karo.

```
Largest Rectangle in Histogram:
  heights = [2, 1, 5, 6, 2, 3]

  For each bar, dhundo:
    → Left boundary:  first bar on LEFT that is SHORTER
    → Right boundary: first bar on RIGHT that is SHORTER

  Bar at index 2 (h=5):
    Left boundary  = index 1 (h=1 < 5)
    Right boundary = index 4 (h=2 < 5)
    Width = 4 - 1 - 1 = 2
    Area  = 5 × 2 = 10

  Maximum area = 10 ✅

Trapping Rain Water:
  heights = [0,1,0,2,1,0,1,3,2,1,2,1]

  Each position mein water:
    = min(max_left, max_right) - height[i]

  Total water = 6
```

---

## When to Use?

- "Largest rectangle in histogram"
- "Trapping rain water"
- "Maximal rectangle in binary matrix"
- "Largest rectangle of 1s"

---

## Template: Largest Rectangle (Monotonic Increasing Stack)

```python
def largest_rectangle(heights):
    stack = []       # monotonic increasing (indices)
    max_area = 0
    heights = heights + [0]   # sentinel to flush all bars

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width  = i - stack[-1] - 1 if stack else i
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area
```

**Sentinel trick:** `heights + [0]` ensures all remaining bars are processed when loop ends.

---

## Template: Trapping Rain Water (Stack)

```python
def trap(height):
    stack = []
    water = 0
    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            valley = stack.pop()
            if not stack:
                break
            left = stack[-1]
            w = i - left - 1
            bounded_h = min(height[left], h) - height[valley]
            water += bounded_h * w
        stack.append(i)
    return water
```

---

## Time & Space

- Time: O(n)
- Space: O(n)

---

## Files in This Folder

| File                              | Topic                                        | Difficulty |
| --------------------------------- | -------------------------------------------- | ---------- |
| `01_largest_rectangle.py`         | Largest Rectangle in Histogram (LC 84)       | Hard       |
| `02_trapping_rain_water_stack.py` | Trapping Rain Water — stack approach (LC 42) | Hard       |
