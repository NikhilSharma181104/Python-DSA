# Pattern 3: Circular Queue Pattern

## What is it?

Fixed-size array ko circular manner mein use karo.
Rear ka wrap-around front ke baad — space waste nahi hota.

```
Capacity = 4:

After enqueue(1,2,3,4):
  [1][2][3][4]
   ↑          ↑
  front      rear

After dequeue(), dequeue():
  [_][_][3][4]
         ↑   ↑
        front rear

After enqueue(5, 6) — WRAP AROUND:
  [5][6][3][4]
         ↑   ↑
        front rear (6 is at index 1, wrapped!)
```

**Key trick:** `rear = (rear + 1) % capacity`

---

## When to Use?

- "Fixed-size buffer design karo"
- "Ring buffer / circular buffer"
- "Streaming data with fixed window"
- "Design Circular Queue / Deque"
- "Producer-consumer buffer"

---

## Template

```python
class CircularQueue:
    def __init__(self, k):
        self.data = [0] * k
        self.front = 0
        self.rear = -1
        self.size = 0
        self.capacity = k

    def enqueue(self, val):
        if self.size == self.capacity:
            return False
        self.rear = (self.rear + 1) % self.capacity
        self.data[self.rear] = val
        self.size += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True
```

---

## Time & Space

- Time: O(1) all operations
- Space: O(k) — fixed capacity k

---

## Problems in This Folder

| File                          | Problem                             | Difficulty |
| ----------------------------- | ----------------------------------- | ---------- |
| `01_design_circular_queue.py` | Design Circular Queue (LC 622)      | Medium     |
| `02_circular_buffer.py`       | Ring Buffer — producer/consumer sim | Medium     |
