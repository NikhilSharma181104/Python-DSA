"""
Design Circular Deque
LeetCode 641 — https://leetcode.com/problems/design-circular-deque/

MyCircularDeque(k):
  insertFront(value) → bool
  insertLast(value)  → bool
  deleteFront()      → bool
  deleteLast()       → bool
  getFront()         → int (-1 if empty)
  getRear()          → int (-1 if empty)
  isEmpty()          → bool
  isFull()           → bool

Time: O(1) all, Space: O(k)
"""

class MyCircularDeque:
    """
    Array + front pointer + size.
    front pe insertFront: front = (front-1+k) % k
    rear pe insertLast: rear = (front+size) % k
    """

    def __init__(self, k: int):
        self.data = [0] * k
        self.capacity = k
        self.front = 0
        self.size = 0

    def insertFront(self, value: int) -> bool:
        if self.isFull(): return False
        self.front = (self.front - 1 + self.capacity) % self.capacity
        self.data[self.front] = value
        self.size += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull(): return False
        rear = (self.front + self.size) % self.capacity
        self.data[rear] = value
        self.size += 1
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty(): return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty(): return False
        self.size -= 1
        return True

    def getFront(self) -> int:
        return -1 if self.isEmpty() else self.data[self.front]

    def getRear(self) -> int:
        if self.isEmpty(): return -1
        return self.data[(self.front + self.size - 1) % self.capacity]

    def isEmpty(self) -> bool: return self.size == 0
    def isFull(self) -> bool: return self.size == self.capacity

print("--- Design Circular Deque ---")
dq = MyCircularDeque(3)
print(dq.insertLast(1))    # True
print(dq.insertLast(2))    # True
print(dq.insertFront(3))   # True
print(dq.insertFront(4))   # False (full)
print(dq.getRear())        # 2
print(dq.isFull())         # True
print(dq.deleteLast())     # True
print(dq.insertFront(4))   # True
print(dq.getFront())       # 4
