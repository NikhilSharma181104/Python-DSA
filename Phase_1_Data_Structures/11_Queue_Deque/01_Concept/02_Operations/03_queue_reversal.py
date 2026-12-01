"""
Reverse a Queue
Queue ka order ulta karo — rear front ban jaye, front rear.

Input:  queue = [1, 2, 3, 4, 5]  (front = 1)
Output: queue = [5, 4, 3, 2, 1]  (front = 5)

Three approaches:
1. Stack use karo — O(n) time, O(n) space
2. Recursion   — O(n) time, O(n) call stack
3. Python deque reverse — simplest
"""

from collections import deque

# ============================================
# APPROACH 1: USING A STACK
# ============================================

print("--- Approach 1: Using a Stack ---")

"""
Queue ke saare elements stack mein push karo.
Stack se pop karte waqt queue mein wapas daalo.
LIFO property se queue reversed ho jaata hai.

Time: O(n), Space: O(n)
"""

def reverse_queue_stack(q):
    stack = []
    # Queue → Stack
    while q:
        stack.append(q.popleft())
    # Stack → Queue (LIFO reverses order)
    while stack:
        q.append(stack.pop())
    return q

q = deque([1, 2, 3, 4, 5])
print(f"Original: {list(q)}")
q = reverse_queue_stack(q)
print(f"Reversed: {list(q)}")


# ============================================
# APPROACH 2: RECURSION
# ============================================

print("\n--- Approach 2: Recursion ---")

"""
Base case: queue khaali → return
Recursive:
  front element uthao → baaki reverse karo → front ko rear mein daalo

Time: O(n), Space: O(n) call stack
"""

def reverse_queue_recursive(q):
    if not q:
        return q
    front = q.popleft()            # front element uthao
    reverse_queue_recursive(q)     # baaki reverse karo
    q.append(front)                # front ko end mein daalo
    return q

q = deque([1, 2, 3, 4, 5])
print(f"Original: {list(q)}")
q = reverse_queue_recursive(q)
print(f"Reversed: {list(q)}")


# ============================================
# TRACE — RECURSION
# ============================================

print("\n--- Recursion Trace on [1,2,3] ---")

"""
reverse([1,2,3]):
  front=1, reverse([2,3]) called
    front=2, reverse([3]) called
      front=3, reverse([]) called → base case, return []
      append(3) → [3]
    append(2) → [3,2]
  append(1) → [3,2,1]
"""
q = deque([1, 2, 3])
print(f"  Before: {list(q)}")
reverse_queue_recursive(q)
print(f"  After:  {list(q)}")


# ============================================
# APPROACH 3: PYTHON DEQUE (simplest)
# ============================================

print("\n--- Approach 3: Python Deque Reverse ---")

"""
deque ko reverse karna Python mein trivial hai.
"""

q = deque([1, 2, 3, 4, 5])
print(f"Original: {list(q)}")

# Method 1: rotate
q.rotate(len(q))    # deque rotate by n = reverse
# Actually rotate rotates, not reverses — let's use correct method

q = deque([1, 2, 3, 4, 5])
q_reversed = deque(reversed(q))   # reversed() returns an iterator
print(f"reversed(): {list(q_reversed)}")

# Method 2: list conversion
q = deque([1, 2, 3, 4, 5])
lst = list(q)
lst.reverse()
q = deque(lst)
print(f"list.reverse(): {list(q)}")


# ============================================
# TESTS
# ============================================

print("\n--- Tests ---")
for approach, fn in [("Stack", reverse_queue_stack),
                      ("Recursion", reverse_queue_recursive)]:
    q = deque([10, 20, 30, 40, 50])
    result = fn(q)
    print(f"  {approach}: {list(result)}")   # [50,40,30,20,10]
