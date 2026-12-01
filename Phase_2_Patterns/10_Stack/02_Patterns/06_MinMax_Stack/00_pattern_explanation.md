# Pattern 4: Stack with Extra Info

## What is it?

Regular stack ke saath extra information track karo —
jaise minimum ya maximum — bina traversal ke O(1) mein.

```
MinStack:
  Push 5: main=[5], min_stack=[5]
  Push 2: main=[5,2], min_stack=[5,2]   ← 2 is new min
  Push 8: main=[5,2,8], min_stack=[5,2,2] ← min still 2
  Push 1: main=[5,2,8,1], min_stack=[5,2,2,1]

  getMin() → 1   (top of min_stack)
  pop() → 1, min_stack=[5,2,2]
  getMin() → 2   (top of min_stack again)
```

---

## When to Use?

- "O(1) mein minimum/maximum dhundo"
- "Stack design with additional query"
- "Get min/max at any point in time"
- "Implement queue/deque with min"

---

## Min Stack Template

```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []   # auxiliary: current min at each level

    def push(self, val):
        self.stack.append(val)
        # min_stack mein push karo min of (val, current_min)
        curr_min = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(curr_min)

    def pop(self):
        self.stack.pop()
        self.min_stack.pop()   # dono saath pop hote hain

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]   # O(1)
```

---

## Why Auxiliary Stack Works

Har push pe, min_stack mein current minimum store karo.
Jab pop hota hai, dono stacks saath pop hote hain.
`min_stack[-1]` = current state mein minimum — always accurate.

---

## Time & Space

- Time: O(1) for all operations
- Space: O(n) — two stacks

---

## Problems in This Folder

| File              | Problem            | Difficulty |
| ----------------- | ------------------ | ---------- |
| `01_min_stack.py` | Min Stack (LC 155) | Medium     |
| `02_max_stack.py` | Max Stack (custom) | Medium     |
