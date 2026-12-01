"""
Design Circular Queue
LeetCode 622 — https://leetcode.com/problems/design-circular-queue/

MyCircularQueue(k): size k ki circular queue design karo.
  enQueue(value) → True if success
  deQueue()      → True if success
  Front()        → front element, -1 if empty
  Rear()         → rear element, -1 if empty
  isEmpty()
  isFull()

Time: O(1) all, Space: O(k)
"""

# ============================================
# SOLUTION
# ============================================

class MyCircularQueue:
    """
    Array + front pointer + size counter.
    rear = (front + size - 1) % k

    Modulo trick:
      enQueue: rear = (front + size) % k  → new rear position
      deQueue: front = (front + 1) % k   → advance front
    """

    def __init__(self, k: int):
        self.data = [0] * k
        self.capacity = k
        self.front = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        rear = (self.front + self.size) % self.capacity
        self.data[rear] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def Front(self) -> int:
        return -1 if self.isEmpty() else self.data[self.front]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        rear = (self.front + self.size - 1) % self.capacity
        return self.data[rear]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity


# ============================================
# TESTS
# ============================================

print("--- Design Circular Queue ---")
q = MyCircularQueue(3)
print(q.enQueue(1))    # True
print(q.enQueue(2))    # True
print(q.enQueue(3))    # True
print(q.enQueue(4))    # False (full)
print(q.Rear())        # 3
print(q.isFull())      # True
print(q.deQueue())     # True
print(q.enQueue(4))    # True
print(q.Rear())        # 4

print("\n--- Wrap-around test ---")
q2 = MyCircularQueue(3)
q2.enQueue(10); q2.enQueue(20); q2.enQueue(30)
print("Front:", q2.Front(), "Rear:", q2.Rear())  # 10, 30
q2.deQueue(); q2.deQueue()
print("Front:", q2.Front(), "Rear:", q2.Rear())  # 30, 30
q2.enQueue(40); q2.enQueue(50)
print("Front:", q2.Front(), "Rear:", q2.Rear())  # 30, 50
print("Array:", q2.data, "front_idx:", q2.front) # shows wrap
