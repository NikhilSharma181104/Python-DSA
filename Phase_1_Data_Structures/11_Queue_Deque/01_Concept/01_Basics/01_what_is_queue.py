"""
Queue / Deque — What is it?
FIFO concept, Python deque, why list is bad for queue

Time: O(1) enqueue/dequeue with deque
Space: O(n)
"""

# ============================================
# WHAT IS A QUEUE?
# ============================================

"""
Queue = FIFO — First In, First Out

Real-world analogies:
  🎟️ Ticket counter queue — jo pehle aaya, woh pehle nikalta hai
  🖨️ Printer queue        — print jobs order mein process hote hain
  🚦 Traffic signal       — pehli gaadi pehle nikalti hai
  📬 Task scheduler       — CPU tasks FIFO order mein run hote hain

Enqueue sequence: 1 → 2 → 3

  After enqueue(1):    After enqueue(2):    After enqueue(3):
  Front  Rear          Front  Rear          Front        Rear
    ↓      ↓             ↓      ↓             ↓            ↓
  [ 1 ]                [ 1 ][ 2 ]           [ 1 ][ 2 ][ 3 ]

  dequeue() → returns 1  (FIFO — first in, first out)

  Front  Rear
    ↓      ↓
  [ 2 ][ 3 ]
"""


# ============================================
# WHY NOT USE LIST FOR QUEUE?
# ============================================

print("--- Why list is BAD for Queue ---")

"""
list.pop(0) = O(n):
  Har element ko ek position left shift karna padta hai.

  Before pop(0):  [1, 2, 3, 4, 5]
                   ↑ removed
  After:          [2, 3, 4, 5]  ← sabko shift kiya

  1 lakh elements? 1 lakh shifts!

deque.popleft() = O(1):
  Doubly linked internally — sirf front pointer update karo.
  No shifting needed.
"""

import time

# List queue — O(n) dequeue
lst = list(range(100_000))
start = time.time()
for _ in range(1000):
    lst.pop(0)     # O(n) each time!
list_time = time.time() - start

# Deque queue — O(1) dequeue
from collections import deque
dq = deque(range(100_000))
start = time.time()
for _ in range(1000):
    dq.popleft()   # O(1) each time
deque_time = time.time() - start

print(f"  list.pop(0)   × 1000 : {list_time:.4f}s  ← O(n) each")
print(f"  deque.popleft × 1000 : {deque_time:.4f}s  ← O(1) each")
if deque_time > 0:
    print(f"  Deque is ~{int(list_time/deque_time)}x faster!")
else:
    print(f"  Deque is so fast it's unmeasurable at this scale — effectively instant!")


# ============================================
# PYTHON DEQUE — QUEUE OPERATIONS
# ============================================

print("\n--- deque as Queue ---")

q = deque()

# ENQUEUE (add to rear)
q.append(10)
q.append(20)
q.append(30)
print("After enqueue 10,20,30:", list(q))   # [10, 20, 30]

# PEEK FRONT
print("Peek front:", q[0])    # 10
print("Peek rear:",  q[-1])   # 30

# DEQUEUE (remove from front)
val = q.popleft()
print("Dequeue:", val)         # 10
print("After dequeue:", list(q))  # [20, 30]

# SIZE & EMPTY
print("Size:", len(q))          # 2
print("Is empty:", len(q) == 0) # False


# ============================================
# PYTHON DEQUE — DEQUE OPERATIONS (both ends)
# ============================================

print("\n--- deque as Deque (both ends) ---")

dq = deque([2, 3, 4])
print("Initial:", list(dq))    # [2, 3, 4]

dq.appendleft(1)               # add to front
print("appendleft(1):", list(dq))  # [1, 2, 3, 4]

dq.append(5)                   # add to rear
print("append(5):", list(dq))  # [1, 2, 3, 4, 5]

front = dq.popleft()           # remove from front
print("popleft():", front, "→", list(dq))  # 1 → [2,3,4,5]

rear = dq.pop()                # remove from rear
print("pop():", rear, "→", list(dq))       # 5 → [2,3,4]


# ============================================
# BOUNDED DEQUE (maxlen)
# ============================================

print("\n--- Bounded Deque (maxlen) ---")

"""
maxlen=k: jab full ho aur naya element aaye →
  append:     leftmost (oldest) element auto-remove
  appendleft: rightmost element auto-remove

Use case: moving window, LRU-style buffer
"""

window = deque(maxlen=3)
for val in [1, 2, 3, 4, 5]:
    window.append(val)
    print(f"  append({val}) → window = {list(window)}")
# Output: auto-removes oldest when size > 3


# ============================================
# QUEUE vs STACK vs DEQUE
# ============================================

print("\n--- Comparison ---")

"""
            Stack (LIFO)      Queue (FIFO)      Deque
Insert      top only          rear only         both ends
Remove      top only          front only        both ends
Python      list.append/pop   deque.append/     deque
                              popleft
Use case    Undo, DFS,        BFS, scheduling,  Sliding window,
            brackets          task queue        monotonic deque

Rule of thumb:
  DFS  → Stack
  BFS  → Queue
  Sliding window max/min → Deque
"""

print("Stack: LIFO  — list (append/pop)")
print("Queue: FIFO  — deque (append/popleft)")
print("Deque: Both  — deque (appendleft/append/popleft/pop)")


# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Queue:
  - FIFO — First In, First Out
  - O(1) enqueue/dequeue with deque
  - NEVER use list.pop(0) for queue — it's O(n)
  - Python: from collections import deque

Deque:
  - Both ends O(1)
  - maxlen= se bounded window banana easy
  - Sliding window max/min problems mein use karo

deque cheat sheet:
  append(x)     → add to rear
  appendleft(x) → add to front
  pop()         → remove from rear
  popleft()     → remove from front
  dq[0]         → peek front
  dq[-1]        → peek rear
"""
