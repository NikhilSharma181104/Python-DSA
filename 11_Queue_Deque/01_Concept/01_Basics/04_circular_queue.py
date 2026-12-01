"""
Circular Queue — Fixed-Size Array Implementation
Modulo arithmetic se wrap-around achieve karo.

Why Circular Queue?
  Regular array queue mein:
    - Dequeue ke baad front index aage badhta hai
    - Rear index poora array cross kar le to "full" lagta hai
    - But front ke pehle space waste ho raha hota hai!

  Circular Queue mein:
    - rear = (rear + 1) % capacity → wrap around to start

Time: O(1) all operations
Space: O(k) — k = capacity
"""

# ============================================
# CIRCULAR QUEUE CLASS
# ============================================

class CircularQueue:
    """
    Fixed array + front/rear/size pointers.

    Visual wrap-around:

    capacity = 5
    After enqueue(1,2,3):
      [1][2][3][ ][ ]
       ↑        ↑
      front    rear (index 2)

    After dequeue(), dequeue():
      [ ][ ][3][ ][ ]
              ↑
             front (index 2)

    After enqueue(4,5,6):
      [6][ ][3][4][5]
       ↑     ↑
      rear  front
      (rear wrapped around!)
    """

    def __init__(self, capacity):
        self.capacity = capacity
        self._data = [None] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0

    def enqueue(self, val):
        """
        Rear pe add karo.
        rear = (rear + 1) % capacity  ← wrap-around trick
        Time: O(1)
        """
        if self.is_full():
            raise OverflowError("Circular queue is full")
        self.rear = (self.rear + 1) % self.capacity
        self._data[self.rear] = val
        self.size += 1

    def dequeue(self):
        """
        Front se remove karo.
        front = (front + 1) % capacity  ← wrap-around
        Time: O(1)
        """
        if self.is_empty():
            raise IndexError("Circular queue is empty")
        val = self._data[self.front]
        self._data[self.front] = None   # optional cleanup
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return val

    def peek_front(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._data[self.front]

    def peek_rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._data[self.rear]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def display(self):
        if self.is_empty():
            print("CircularQueue: [empty]")
            return
        items = []
        for i in range(self.size):
            idx = (self.front + i) % self.capacity
            items.append(str(self._data[idx]))
        raw = [str(x) if x is not None else '_' for x in self._data]
        print(f"  Logical  (front→rear): [{', '.join(items)}]")
        print(f"  Physical (array):      [{', '.join(raw)}]  front={self.front}, rear={self.rear}")


# ============================================
# TRACE — WRAP-AROUND
# ============================================

print("--- Circular Queue Wrap-Around Trace ---")
cq = CircularQueue(4)
print("Capacity: 4")

for v in [10, 20, 30, 40]:
    cq.enqueue(v)
    print(f"  enqueue({v:2}): ", end="")
    cq.display()

print(f"\n  Is full: {cq.is_full()}")

print("\n  Dequeue 10, 20:")
cq.dequeue()
cq.dequeue()
cq.display()

print("\n  Enqueue 50, 60 (wrap-around):")
cq.enqueue(50)
cq.enqueue(60)
cq.display()


# ============================================
# TESTS
# ============================================

print("\n--- Circular Queue Tests ---")
cq2 = CircularQueue(3)
print("Empty?", cq2.is_empty())   # True

cq2.enqueue(1)
cq2.enqueue(2)
cq2.enqueue(3)
print("Full?", cq2.is_full())     # True

print("Dequeue:", cq2.dequeue())   # 1
print("Dequeue:", cq2.dequeue())   # 2
cq2.enqueue(4)
cq2.enqueue(5)
cq2.display()

try:
    cq2.enqueue(6)   # full
except OverflowError as e:
    print("Overflow:", e)
