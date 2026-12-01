# Pattern 3: Range / Span

## What is it?

Har element ke liye **span** ya **range** calculate karo —
kitne consecutive elements left ya right mein current element se chote/bade hain.

```
Stock Span Example:
  prices = [100, 80, 60, 70, 60, 85, 100]
  span   = [  1,  1,  1,  2,  1,  4,   6]

  Day 4 (price=85):
    Day 3 (70) < 85 → count
    Day 2 (60) < 85 → count
    Day 1 (80) < 85 → count
    Day 0 (100) > 85 → stop
    Span = 4 (days 1,2,3,4 ki prices <= 85)

Largest Rectangle:
  heights = [2, 1, 5, 6, 2, 3]
  For bar at index 2 (height=5):
    Left boundary: index 1 (height=1 < 5) → stops here
    Right boundary: index 4 (height=2 < 5) → stops here
    Width = 4 - 1 - 1 = 2
    Area = 5 * 2 = 10
```

---

## When to Use?

- "Stock span problem"
- "How many consecutive days was price lower?"
- "Visible buildings from left"
- "Maximum width of a range"

---

## Template: Stock Span

```python
def stock_span(prices):
    n = len(prices)
    span = [1] * n
    stack = []   # indices, decreasing by price

    for i in range(n):
        while stack and prices[stack[-1]] <= prices[i]:
            stack.pop()
        span[i] = i - stack[-1] if stack else i + 1
        stack.append(i)

    return span
```

**Key insight:** span[i] = i − (index of last price > prices[i])

---

## Time & Space

- Time: O(n)
- Space: O(n)

---

## Files in This Folder

| File                | Topic                         | Difficulty |
| ------------------- | ----------------------------- | ---------- |
| `01_stock_span.py`  | Stock Span Problem (LC 901)   | Medium     |
| `02_online_span.py` | Online Stock Span class-based | Medium     |
