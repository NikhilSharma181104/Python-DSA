"""
Queue / Deque Traversal
Elements ko visit karo — destructive aur non-destructive approaches.

deque Python mein O(1) index access deta hai — so non-destructive traversal easy hai.
Pure Queue mein sirf dequeue/enqueue allowed — destructive ya rotate approach.

Time: O(n), Space: O(1) for deque index approach
"""

from collections import deque

# ============================================
# APPROACH 1: DESTRUCTIVE (dequeue karte jao)
# ============================================

print("--- Approach 1: Destructive Traversal ---")

"""
Elements ko front se dequeue karo, print karo.
Queue permanently empty ho jaata hai.

Time: O(n), Space: O(1)
"""

q = deque([10, 20, 30, 40, 50])
print(f"  Original: {list(q)}")
print("  Traversal (front→rear):")
while q:
    print(f"    {q.popleft()}")
print(f"  After: {list(q)}  (empty)")


# ============================================
# APPROACH 2: ROTATE (dequeue then re-enqueue)
# ============================================

print("\n--- Approach 2: Rotate (non-destructive, pure queue) ---")

"""
Dequeue element → print → enqueue at rear.
After n iterations, queue restored to original order.

Time: O(n), Space: O(1)
"""

q = deque([10, 20, 30, 40, 50])
n = len(q)
print(f"  Original: {list(q)}")
print("  Traversal (rotate):")
for _ in range(n):
    val = q.popleft()
    print(f"    {val}")
    q.append(val)   # wapas daalo
print(f"  After: {list(q)}  (restored)")


# ============================================
# APPROACH 3: DEQUE INDEX ACCESS (best)
# ============================================

print("\n--- Approach 3: Direct Index Access (deque) ---")

"""
Python deque mein O(1) index access — safest approach.
dq[0] = front, dq[-1] = rear, dq[i] = ith element from front

Time: O(n), Space: O(1)
"""

dq = deque([10, 20, 30, 40, 50])
print(f"  Deque: {list(dq)}")
print("  Traversal (index):")
for i in range(len(dq)):
    print(f"    index {i}: {dq[i]}")

print(f"\n  Front (dq[0]):  {dq[0]}")
print(f"  Rear  (dq[-1]): {dq[-1]}")


# ============================================
# COMMON TRAVERSAL OPERATIONS
# ============================================

print("\n--- Common Operations via Traversal ---")

dq = deque([3, 1, 4, 1, 5, 9, 2, 6])
print(f"  Queue: {list(dq)}")
print(f"  Size:  {len(dq)}")
print(f"  Sum:   {sum(dq)}")
print(f"  Min:   {min(dq)}")
print(f"  Max:   {max(dq)}")

target = 5
print(f"  Search {target}: {'found' if target in dq else 'not found'}")

# Find index of element (from front)
def find_in_queue(dq, target):
    for i, val in enumerate(dq):
        if val == target:
            return i  # 0 = front
    return -1

print(f"  Index of {target}: {find_in_queue(dq, target)} from front")


# ============================================
# CIRCULAR QUEUE TRAVERSAL
# ============================================

print("\n--- Circular Queue Traversal (modulo) ---")

"""
Circular queue mein front aur rear pointers use karo.
Har element: (front + i) % capacity
"""

class CircularQTraverse:
    def __init__(self, cap):
        self.data = [None] * cap
        self.front = 0
        self.size = 0
        self.cap = cap

    def enqueue(self, v):
        rear = (self.front + self.size) % self.cap
        self.data[rear] = v
        self.size += 1

    def traverse(self):
        print("  Circular queue traversal:")
        for i in range(self.size):
            idx = (self.front + i) % self.cap
            print(f"    [pos {i}] index={idx}: {self.data[idx]}")

cq = CircularQTraverse(5)
for v in [10, 20, 30]:
    cq.enqueue(v)
cq.traverse()


# ============================================
# COMPARISON
# ============================================

print("\n--- Traversal Method Comparison ---")
"""
Method              | Modifies Queue | Time | Space | Best For
--------------------|----------------|------|-------|------------------
Destructive         | ✅ Yes         | O(n) | O(1)  | One-time read
Rotate              | ❌ No (restore)| O(n) | O(1)  | Pure FIFO queue
deque index access  | ❌ No          | O(n) | O(1)  | Python deque ✅
"""
print("Best: deque[i] index access — O(1) per element, O(n) total, non-destructive")
