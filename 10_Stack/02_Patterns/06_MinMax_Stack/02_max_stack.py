"""
Max Stack
Custom problem — O(1) getMax at all times

Design a stack that supports push, pop, top, and getMax in O(1).

Approach: Same as MinStack — auxiliary max_stack

Time: O(1) all operations
Space: O(n)
"""

# ============================================
# SOLUTION
# ============================================

class MaxStack:
    """
    Two stacks:
      stack     → main stack
      max_stack → current max at each level

    max_stack[-1] = current maximum in the whole stack.
    Jab pop hota hai, dono saath pop hote hain.
    """

    def __init__(self):
        self.stack = []
        self.max_stack = []

    def push(self, val):
        self.stack.append(val)
        curr_max = max(val, self.max_stack[-1] if self.max_stack else val)
        self.max_stack.append(curr_max)

    def pop(self):
        if not self.stack:
            raise IndexError("pop from empty stack")
        self.max_stack.pop()
        return self.stack.pop()

    def top(self):
        if not self.stack:
            raise IndexError("top of empty stack")
        return self.stack[-1]

    def getMax(self):
        if not self.max_stack:
            raise IndexError("getMax on empty stack")
        return self.max_stack[-1]

    def is_empty(self):
        return len(self.stack) == 0


# ============================================
# TESTS
# ============================================

print("--- Max Stack ---")
s = MaxStack()
s.push(3)
s.push(1)
s.push(5)
print("getMax:", s.getMax())   # 5
s.push(2)
print("getMax:", s.getMax())   # 5 (still)
print("pop:", s.pop())         # 2
print("getMax:", s.getMax())   # 5 (still)
s.pop()                        # pop 5
print("getMax:", s.getMax())   # 3

print("\n--- Max Stack: pushing in order ---")
s2 = MaxStack()
for v in [5, 1, 3, 2, 4]:
    s2.push(v)
    print(f"  push({v}) → max={s2.getMax()}, stack={s2.stack}")
while not s2.is_empty():
    print(f"  pop={s2.pop()} → max={'N/A' if s2.is_empty() else s2.getMax()}")
