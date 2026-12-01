"""
Queue Using List — Class Implementation
List-based queue — shows the O(n) dequeue problem

Time: enqueue O(1), dequeue O(n) ← INEFFICIENT
Space: O(n)

Note: Use deque-based Queue for actual problems.
      This file exists to understand WHY list is bad.
"""

# ============================================
# QUEUE CLASS (LIST-BASED — educational)
# ============================================

class QueueList:
    """
    List-based queue.
    Rear = list[-1], Front = list[0]

    enqueue → list.append  — O(1)
    dequeue → list.pop(0)  — O(n) ← bad!

    Internal: [front, ..., rear]
    """

    def __init__(self):
        self._data = []

    def enqueue(self, val):
        """Rear pe add karo. Time: O(1)"""
        self._data.append(val)

    def dequeue(self):
        """
        Front se remove karo.
        Time: O(n) — baaki sab elements shift hote hain!
        """
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._data.pop(0)   # ← O(n) shift

    def peek(self):
        """Front element dekho. Time: O(1)"""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def display(self):
        if self.is_empty():
            print("Queue: [empty]")
            return
        print(f"Queue (front→rear): {self._data}")


# ============================================
# TESTS
# ============================================

print("--- Queue (List-based) ---")
q = QueueList()
print("Empty?", q.is_empty())   # True

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()                      # [10, 20, 30]

print("Peek:", q.peek())         # 10  (front)
print("Dequeue:", q.dequeue())   # 10
print("Dequeue:", q.dequeue())   # 20
q.display()                      # [30]
print("Size:", q.size())         # 1

print("\n--- Edge Cases ---")
q2 = QueueList()
try:
    q2.dequeue()
except IndexError as e:
    print("Dequeue empty →", e)


# ============================================
# PROBLEM DEMONSTRATION
# ============================================

print("\n--- O(n) Problem with list.pop(0) ---")

import time

sizes = [1_000, 10_000, 100_000]
for n in sizes:
    q_list = list(range(n))
    start = time.time()
    while q_list:
        q_list.pop(0)   # O(n) each call
    elapsed = time.time() - start
    print(f"  n={n:7,}: list.pop(0) took {elapsed:.4f}s")

print()
from collections import deque
for n in sizes:
    q_dq = deque(range(n))
    start = time.time()
    while q_dq:
        q_dq.popleft()  # O(1) each call
    elapsed = time.time() - start
    print(f"  n={n:7,}: deque.popleft() took {elapsed:.4f}s")

print("\n→ deque is much faster for queue operations!")
