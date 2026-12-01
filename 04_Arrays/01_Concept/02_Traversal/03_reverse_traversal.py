"""
Reverse Traversal - Array ko end se start tak traverse karna
Useful for many problems!
"""

# ============================================
# METHOD 1: Using negative indexing
# ============================================

print("--- Method 1: Negative Indexing ---")

arr = [10, 20, 30, 40, 50]

# -1 se start karo (last element)
for i in range(-1, -len(arr)-1, -1):
    print(arr[i], end=" ")
print()

# Time: O(n), Space: O(1)

# ============================================
# METHOD 2: Using reversed range
# ============================================

print("\n--- Method 2: Reversed Range (Most Common!) ---")

arr = [10, 20, 30, 40, 50]

# len(arr)-1 se 0 tak, -1 step
for i in range(len(arr)-1, -1, -1):
    print(f"Index {i}: {arr[i]}")

# Time: O(n), Space: O(1)

# ============================================
# METHOD 3: Using reversed() function
# ============================================

print("\n--- Method 3: reversed() Function ---")

arr = [10, 20, 30, 40, 50]

# reversed() ek iterator return karta hai
for element in reversed(arr):
    print(element, end=" ")
print()

# Time: O(n), Space: O(1)
# Note: Original array change nahi hota!

# ============================================
# METHOD 4: Using slicing [::-1]
# ============================================

print("\n--- Method 4: Slicing [::-1] ---")

arr = [10, 20, 30, 40, 50]

# Reverse slice banao
for element in arr[::-1]:
    print(element, end=" ")
print()

# Time: O(n), Space: O(n) - New array banta hai!

# ============================================
# METHOD 5: Using while loop
# ============================================

print("\n--- Method 5: While Loop ---")

arr = [10, 20, 30, 40, 50]
i = len(arr) - 1

while i >= 0:
    print(arr[i], end=" ")
    i -= 1
print()

# Time: O(n), Space: O(1)

# ============================================
# COMPARISON: Forward vs Reverse Traversal
# ============================================

print("\n--- Forward vs Reverse Comparison ---")

arr = [10, 20, 30, 40, 50]

print("Forward traversal:")
for i in range(len(arr)):
    print(f"Index {i}: {arr[i]}")

print("\nReverse traversal:")
for i in range(len(arr)-1, -1, -1):
    print(f"Index {i}: {arr[i]}")

# ============================================
# TIME & SPACE COMPLEXITY
# ============================================

"""
REVERSE TRAVERSAL:
------------------
Time Complexity: O(n)
- Har element ko ek baar visit karte hain
- Forward traversal ke barabar

Space Complexity: O(1)
- In-place operations
- Slicing [::-1] uses O(n) space (new array)

When to use:
- Palindrome check
- Reverse array/string
- Compare from both ends
- Process from end to start
- Two pointer problems
"""

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Reverse traversal = End se start tak
range(len-1, -1, -1) most common
reversed() function bhi use kar sakte ho
Two pointer technique for in-place reverse
Palindrome check mein useful
Time: O(n), Space: O(1) (in-place)
[::-1] creates new array (O(n) space)
"""
