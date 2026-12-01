"""
Stack Traversal
Stack ke elements ko visit karo — bina permanently destroy kiye.

Problem: Stack is LIFO — direct index access nahi hai.
Solution: 3 approaches

Time: O(n), Space: O(n) for non-destructive approaches
"""

# ============================================
# SETUP — Stack helpers
# ============================================

def make_stack(arr):
    """list as stack — arr[-1] = top"""
    return list(arr)

def print_stack(stack, label="Stack"):
    print(f"  {label} (bottom→top): {stack}")


# ============================================
# APPROACH 1: DESTRUCTIVE (pop karte jao)
# ============================================

print("--- Approach 1: Destructive Traversal ---")

"""
Stack ko pop karte jao — elements top se bottom tak milenge.
Stack permanently empty ho jaata hai.

Time: O(n), Space: O(1)
"""

stack = make_stack([1, 2, 3, 4, 5])
print_stack(stack, "Original")
print("  Traversal (top→bottom):")
while stack:
    print(f"    {stack.pop()}")
print_stack(stack, "After (empty)")


# ============================================
# APPROACH 2: TEMP STACK (order preserve)
# ============================================

print("\n--- Approach 2: Temp Stack (Non-destructive) ---")

"""
Elements ko temp stack mein move karo.
Print karo, phir wapas move karo — original restore.

Time: O(n), Space: O(n)
"""

def traverse_non_destructive(stack):
    temp = []
    print("  Traversal (top→bottom):")
    # Move to temp
    while stack:
        temp.append(stack.pop())
    # Print from temp (top of temp = original top)
    for val in reversed(temp):
        print(f"    {val}")
    # Restore original
    while temp:
        stack.append(temp.pop())

stack = make_stack([10, 20, 30, 40, 50])
print_stack(stack, "Original")
traverse_non_destructive(stack)
print_stack(stack, "After (restored)")


# ============================================
# APPROACH 3: LIST SLICE (safest, Pythonic)
# ============================================

print("\n--- Approach 3: List Slice View ---")

"""
Python list as stack hai — directly slice karke view karo.
Stack is NOT modified.

Time: O(n), Space: O(1) — no copy, just iteration
"""

stack = make_stack([10, 20, 30, 40, 50])
print_stack(stack, "Stack")

# Top to bottom (traversal order)
print("  Top → Bottom:", stack[::-1])

# Bottom to top
print("  Bottom → Top:", stack)

# Peek at index from top (0 = top)
def peek_at(stack, index_from_top):
    """index 0 = top, index 1 = second from top, ..."""
    if index_from_top >= len(stack):
        return None
    return stack[-(index_from_top + 1)]

print("  peek_at(0) =", peek_at(stack, 0))   # 50 (top)
print("  peek_at(2) =", peek_at(stack, 2))   # 30


# ============================================
# APPROACH 4: COUNT / SUM / SEARCH
# ============================================

print("\n--- Approach 4: Common Traversal Operations ---")

stack = make_stack([3, 1, 4, 1, 5, 9, 2, 6])
print_stack(stack, "Stack")

# Count elements
print("  Count:", len(stack))

# Sum
print("  Sum:", sum(stack))

# Find element
target = 5
found = target in stack
print(f"  Search {target}: {'found' if found else 'not found'} (O(n))")

# Min / Max (no sorting needed)
print("  Min:", min(stack))
print("  Max:", max(stack))


# ============================================
# COMPARISON
# ============================================

print("\n--- Traversal Method Comparison ---")
"""
Method              | Modifies Stack | Time | Space | Pythonic?
--------------------|----------------|------|-------|----------
Destructive (pop)   | ✅ Yes         | O(n) | O(1)  | ✅
Temp Stack          | ❌ No (restore)| O(n) | O(n)  | ✅
List Slice          | ❌ No          | O(n) | O(1)  | ✅✅ Best
"""
print("Best for DSA problems: List slice — stack[::-1] to view top→bottom")
print("Best to preserve LIFO semantics: Temp stack approach")
