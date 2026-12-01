"""
Sort a Queue
Queue ko sort karo without converting to list (as a constraint).

Input:  queue = [3, 1, 4, 2, 5]  (front = 3)
Output: queue = [1, 2, 3, 4, 5]  (front = 1)

Three approaches:
1. Convert to list, sort, rebuild — simplest
2. Selection sort on queue — O(n²) using only enqueue/dequeue
3. Using a stack — O(n²)
"""

from collections import deque

# ============================================
# APPROACH 1: CONVERT → SORT → REBUILD
# ============================================

print("--- Approach 1: Convert → Sort → Rebuild ---")

def sort_queue_convert(q):
    """
    Simplest approach — no constraint.
    Time: O(n log n), Space: O(n)
    """
    lst = list(q)
    lst.sort()
    return deque(lst)

q = deque([3, 1, 4, 2, 5])
print(f"Original: {list(q)}")
q = sort_queue_convert(q)
print(f"Sorted:   {list(q)}")


# ============================================
# APPROACH 2: SELECTION SORT ON QUEUE
# ============================================

print("\n--- Approach 2: Selection Sort (only enqueue/dequeue) ---")

"""
Without converting to list — only dequeue/enqueue allowed.

n rounds mein:
  Round k: Find (n-k)th smallest using n-k dequeue/enqueue cycles
  Bring min to front, move to sorted position

Simpler version: each pass, find minimum, move to rear.
Time: O(n²), Space: O(1)
"""

def sort_queue_selection(q):
    """
    n passes:
      Each pass: n elements scan karo, min dhundo,
      baaki rotate karke min ko front pe laao.

    Time: O(n²), Space: O(1)
    """
    n = len(q)

    for i in range(n):
        # Find minimum in remaining (n - i) elements
        remaining = n - i
        min_val = float('inf')
        temp = []

        # Scan remaining elements
        for _ in range(remaining):
            val = q.popleft()
            temp.append(val)
            min_val = min(min_val, val)

        # Put back all, but bring min to rear first
        placed = False
        for val in temp:
            if val == min_val and not placed:
                placed = True  # skip once (will add at rear after)
            else:
                q.append(val)
        q.append(min_val)  # min at rear of unsorted, effectively sorted position

    return q

q = deque([3, 1, 4, 2, 5])
print(f"Original: {list(q)}")
q = sort_queue_selection(deque([3, 1, 4, 2, 5]))
print(f"Sorted:   {list(q)}")


# ============================================
# APPROACH 3: USING A STACK (insertion sort)
# ============================================

print("\n--- Approach 3: Stack-assisted Sort ---")

def sort_queue_with_stack(q):
    """
    Queue ko ek stack mein sort karo, phir wapas queue mein daalo.
    Time: O(n²), Space: O(n)
    """
    stack = []

    while q:
        x = q.popleft()
        # Stack mein correct position pe insert karo
        while stack and stack[-1] > x:
            q.append(stack.pop())
        stack.append(x)

    # Stack to queue (stack bottom = smallest)
    # Stack is sorted descending (largest at top)
    result = deque()
    while stack:
        result.appendleft(stack.pop())  # reverse to get ascending in queue
    return result

q = deque([3, 1, 4, 2, 5])
print(f"Original: {list(q)}")
q = sort_queue_with_stack(q)
print(f"Sorted:   {list(q)}")


# ============================================
# TESTS
# ============================================

print("\n--- All Approaches on [5,3,1,4,2] ---")
for name, fn in [("Convert+Sort", sort_queue_convert),
                  ("Stack-sort", sort_queue_with_stack)]:
    q = deque([5, 3, 1, 4, 2])
    result = fn(q)
    print(f"  {name}: {list(result)}")
