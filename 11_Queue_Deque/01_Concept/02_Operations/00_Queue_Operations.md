# Queue / Deque — Operations

## Why is this section different from Arrays/Strings?

Queue mein FIFO constraint hai:

- **Traversal** = dequeue karte jao (destructive) ya deque ka index access use karo
- **Sorting** = queue ko sort karna — extra space ya convert approach
- **Reversing** = stack ya recursion use karo

deque Python mein directly indexable hai — `dq[i]` O(1) — so traversal is easier than pure queue.

---

## Files in This Section

| File                    | Topic                                                    |
| ----------------------- | -------------------------------------------------------- |
| `01_queue_traversal.py` | Print/visit all elements (destructive + non-destructive) |
| `02_queue_sorting.py`   | Sort a queue using extra space / deque                   |
| `03_queue_reversal.py`  | Reverse a queue using stack / recursion                  |

---

## 1. Queue Traversal

```
Queue: [10, 20, 30, 40]  ← front = 10

Option A: Destructive (dequeue karte jao)
  dequeue → 10, 20, 30, 40

Option B: Non-destructive (deque indexing)
  for i in range(len(dq)): print(dq[i])

Option C: Rotate (dequeue then re-enqueue)
  for _ in range(n):
    x = q.popleft()
    print(x)
    q.append(x)   ← wapas daalo
```

---

## 2. Queue Sorting

```
Queue: [3, 1, 4, 2]  → Sorted: [1, 2, 3, 4]

Option A: Convert to list, sort, rebuild
  lst = list(q); lst.sort(); q = deque(lst)

Option B: Selection sort style (k passes)
  n passes — each pass find min and move to rear
  Time: O(n²), Space: O(1)
```

---

## 3. Queue Reversal

```
Queue: [1, 2, 3, 4, 5]  → Reversed: [5, 4, 3, 2, 1]

Option A: Stack use karo
  Push all to stack → pop back to queue

Option B: Recursion
  Dequeue front → recurse → enqueue at end
```

---

## Time & Space

| Operation              | Time               | Space (extra)        |
| ---------------------- | ------------------ | -------------------- |
| Traversal (deque)      | O(n)               | O(1) — direct index  |
| Traversal (pure queue) | O(n)               | O(n) rotate          |
| Sorting                | O(n log n) convert | O(n)                 |
| Reversal               | O(n)               | O(n) stack/recursion |
