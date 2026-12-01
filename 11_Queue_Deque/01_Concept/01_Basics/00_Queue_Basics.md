# Queue / Deque Basics

## Files in This Section

| File                      | Topic                                            |
| ------------------------- | ------------------------------------------------ |
| `01_what_is_queue.py`     | FIFO concept, why list bad, deque vs list timing |
| `02_queue_using_list.py`  | Queue class — list-based (shows O(n) problem)    |
| `03_queue_using_deque.py` | Queue + Deque class — all O(1) operations        |
| `04_circular_queue.py`    | Circular Queue using fixed array + modulo trick  |

---

## 1. What is a Queue?

Queue = FIFO — First In, First Out.
Jo pehle aaya, woh pehle nikalta hai.

```
Enqueue (add to rear):     Dequeue (remove from front):

  Rear →  [ 3 ]              Front →  [ 1 ] ← removed first
           [ 2 ]                       [ 2 ]
  Front → [ 1 ]                        [ 3 ] ← Rear
```

---

## 2. What is a Deque?

Deque = Double-Ended Queue.
Dono taraf se insert aur remove possible.

```
appendleft(0) → [ 0 | 1 | 2 | 3 ] ← append(4)
   popleft() ← [ 0 | 1 | 2 | 3 ] → pop()
```

---

## 3. Python Tools

| Tool              | Use Case                          | Import                          |
| ----------------- | --------------------------------- | ------------------------------- |
| `deque`           | Queue, Deque, BFS, sliding window | `from collections import deque` |
| `list`            | ❌ BAD for queue (pop(0) = O(n))  | built-in                        |
| `deque(maxlen=k)` | Bounded window, auto-eviction     | `from collections import deque` |
| `queue.Queue`     | Thread-safe queue (not for DSA)   | `import queue`                  |

---

## 4. Why NOT list for Queue?

```python
lst = list(range(100000))

lst.pop(0)     # O(n) — shifts ALL elements left  ← BAD
lst.pop()      # O(1) — removes last element      ← OK for stack

dq = deque(range(100000))
dq.popleft()   # O(1) — doubly linked internally  ← GOOD
```

---

## 5. Time Complexity

| Operation       | list (as queue)   | deque              |
| --------------- | ----------------- | ------------------ |
| enqueue (rear)  | O(1) — append     | O(1)               |
| dequeue (front) | **O(n) — pop(0)** | **O(1) — popleft** |
| peek front      | O(1) — [0]        | O(1)               |
| peek rear       | O(1) — [-1]       | O(1)               |
| appendleft      | O(n) — insert(0)  | O(1)               |

---

## 6. Space Complexity

O(n) — n elements store karne ke liye

---

## 7. Real-World Uses

| Use Case           | How Queue is Used                               |
| ------------------ | ----------------------------------------------- |
| BFS traversal      | Next nodes to visit queue mein                  |
| Task scheduling    | CPU tasks FIFO order mein process               |
| Printer queue      | Print jobs order mein process                   |
| Sliding window max | Monotonic deque with indices                    |
| Recent calls       | Sliding time window — deque se old calls remove |
| Circular buffer    | Fixed-size ring buffer (streaming data)         |
