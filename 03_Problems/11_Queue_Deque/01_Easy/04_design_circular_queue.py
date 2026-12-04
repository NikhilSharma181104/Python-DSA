"""
Design Circular Queue
LeetCode 622 — https://leetcode.com/problems/design-circular-queue/

MyCircularQueue(k): k-size circular queue.
enQueue, deQueue, Front, Rear, isEmpty, isFull — all O(1).
"""

class MyCircularQueue:
    def __init__(self, k: int):
        self.data = [0] * k
        self.capacity = k
        self.front = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull(): return False
        rear = (self.front + self.size) % self.capacity
        self.data[rear] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty(): return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def Front(self) -> int:
        return -1 if self.isEmpty() else self.data[self.front]

    def Rear(self) -> int:
        if self.isEmpty(): return -1
        return self.data[(self.front + self.size - 1) % self.capacity]

    def isEmpty(self) -> bool: return self.size == 0
    def isFull(self) -> bool: return self.size == self.capacity

print("--- Design Circular Queue ---")
q = MyCircularQueue(3)
print(q.enQueue(1))  # True
print(q.enQueue(2))  # True
print(q.enQueue(3))  # True
print(q.enQueue(4))  # False (full)
print(q.Rear())      # 3
print(q.isFull())    # True
print(q.deQueue())   # True
print(q.enQueue(4))  # True
print(q.Rear())      # 4
