"""
Queue and Deque Using collections.deque
All operations O(1)

Time: O(1) all operations
Space: O(n)
"""

from collections import deque

# ============================================
# QUEUE CLASS (DEQUE-BASED)
# ============================================

class Queue:
    """
    deque-based Queue — all O(1).
    Rear = right side, Front = left side.

    enqueue → deque.append     — O(1)
    dequeue → deque.popleft()  — O(1)
    """

    def __init__(self):
        self._data = deque()

    def enqueue(self, val):
        """Rear pe add karo. Time: O(1)"""
        self._data.append(val)

    def dequeue(self):
        """Front se remove karo. Time: O(1)"""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._data.popleft()

    def peek(self):
        """Front element dekho (remove nahi). Time: O(1)"""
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
        items = list(self._data)
        print(f"Queue: {items[0]} (front) ... {items[-1]} (rear)  {items}")


# ============================================
# DEQUE CLASS (BOTH ENDS)
# ============================================

class Deque:
    """
    Full Deque — both ends O(1).

    Operations:
      push_front  → appendleft   front pe add
      push_rear   → append       rear pe add
      pop_front   → popleft      front se remove
      pop_rear    → pop          rear se remove
      peek_front  → [0]          front dekho
      peek_rear   → [-1]         rear dekho
    """

    def __init__(self):
        self._data = deque()

    def push_front(self, val):
        """Front pe add karo. Time: O(1)"""
        self._data.appendleft(val)

    def push_rear(self, val):
        """Rear pe add karo. Time: O(1)"""
        self._data.append(val)

    def pop_front(self):
        """Front se remove karo. Time: O(1)"""
        if self.is_empty():
            raise IndexError("pop_front from empty deque")
        return self._data.popleft()

    def pop_rear(self):
        """Rear se remove karo. Time: O(1)"""
        if self.is_empty():
            raise IndexError("pop_rear from empty deque")
        return self._data.pop()

    def peek_front(self):
        if self.is_empty():
            raise IndexError("peek_front on empty deque")
        return self._data[0]

    def peek_rear(self):
        if self.is_empty():
            raise IndexError("peek_rear on empty deque")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def display(self):
        if self.is_empty():
            print("Deque: [empty]")
            return
        print(f"Deque (front→rear): {list(self._data)}")


# ============================================
# TESTS — QUEUE
# ============================================

print("--- Queue (deque-based) ---")
q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()                     # [10, 20, 30]
print("Peek:", q.peek())        # 10
print("Dequeue:", q.dequeue())  # 10
print("Dequeue:", q.dequeue())  # 20
q.display()                     # [30]


# ============================================
# TESTS — DEQUE
# ============================================

print("\n--- Deque (both ends) ---")
dq = Deque()
dq.push_rear(2)
dq.push_rear(3)
dq.push_rear(4)
dq.push_front(1)   # add to front
dq.push_rear(5)    # add to rear
dq.display()       # [1, 2, 3, 4, 5]

print("pop_front:", dq.pop_front())   # 1
print("pop_rear: ", dq.pop_rear())    # 5
dq.display()       # [2, 3, 4]


# ============================================
# BOUNDED DEQUE APPLICATION
# ============================================

print("\n--- Bounded Deque (maxlen=3) ---")

"""
maxlen deque — moving window ke liye perfect.
Jab window full ho aur naya element aaye → oldest auto-remove.
"""

window = deque(maxlen=3)
for x in [10, 20, 30, 40, 50]:
    window.append(x)
    print(f"  append({x:2}) → {list(window)}  (sum={sum(window)})")
