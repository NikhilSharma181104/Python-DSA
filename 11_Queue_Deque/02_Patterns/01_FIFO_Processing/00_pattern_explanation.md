# Pattern 1: FIFO Processing

## What is it?

Tasks/requests ko queue mein daalo aur order mein process karo.
Jo pehle aaya woh pehle process hoga — no skipping, no priority (unless otherwise).

```
Task Queue:
  Enqueue: [T1] → [T2] → [T3] → [T4]
                            ↑ front
  Process T1 → T2 → T3 → T4 in order
```

---

## When to Use?

- "Tasks ko order mein process karo"
- "Requests ka count track karo in a time window"
- "First come first serve simulation"
- "Print queue / scheduler simulation"
- "Level-order traversal (without trees — just using queue levels)"

---

## Template

```python
from collections import deque

queue = deque()

# Add tasks
for task in tasks:
    queue.append(task)

# Process in FIFO order
while queue:
    task = queue.popleft()
    process(task)
```

## Sliding Time Window (Recent Counter)

```python
queue = deque()

def ping(t):
    queue.append(t)
    # Remove requests older than [t-3000, t]
    while queue[0] < t - 3000:
        queue.popleft()
    return len(queue)
```

---

## Time & Space

- Time: O(1) per enqueue/dequeue
- Space: O(n) — n tasks in queue

---

## Problems in This Folder

| File                              | Problem                         | Difficulty |
| --------------------------------- | ------------------------------- | ---------- |
| `01_task_scheduler_simulation.py` | Task queue simulation           | Easy       |
| `02_recent_counter.py`            | Number of Recent Calls (LC 933) | Easy       |
