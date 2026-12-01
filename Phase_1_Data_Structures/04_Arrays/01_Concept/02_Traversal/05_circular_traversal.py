"""
Circular Traversal - Array ko circular manner mein traverse karna
Jab array ka end aaye to wapas start se shuru karo
"""

# ============================================
# CONCEPT: Circular Array
# ============================================

"""
Normal Array:  [0] [1] [2] [3] [4]
                ↓   ↓   ↓   ↓   ↓
Circular:      [0]→[1]→[2]→[3]→[4]→[0]→[1]...
                ↑_______________________|

Last element ke baad first element aata hai!
"""

# ============================================
# METHOD 1: Using Modulo Operator (%)
# ============================================

print("--- Method 1: Modulo Operator (Best!) ---")

arr = [10, 20, 30, 40, 50]
n = len(arr)
start = 2  # Index 2 se start karo

print(f"Array: {arr}")
print(f"Starting from index {start}:")

# n elements print karo (ek complete circle)
for i in range(n):
    index = (start + i) % n  # Modulo se circular ban jata hai!
    print(f"Index {index}: {arr[index]}")

# Time: O(n), Space: O(1)

# ============================================
# METHOD 2: Circular Traversal K times
# ============================================

print("\n--- Method 2: Traverse K Times ---")

def circular_traverse(arr, start, k):
    """
    Start index se k elements print karo (circular)
    k > n ho sakta hai (multiple rounds)
    """
    n = len(arr)
    
    for i in range(k):
        index = (start + i) % n
        print(arr[index], end=" ")
    print()

arr = [1, 2, 3, 4, 5]
print(f"Array: {arr}")
print("Traverse 8 elements from index 3:")
circular_traverse(arr, 3, 8)  # 4,5,1,2,3,4,5,1

# ============================================
# MODULO ARITHMETIC TRICKS
# ============================================

print("\n--- Modulo Tricks for Circular ---")

n = 5  # Array size

# Forward circular movement
print("Forward movement:")
for i in range(10):
    index = i % n
    print(f"i={i} -> index={index}")

# Backward circular movement
print("\nBackward movement:")
for i in range(10):
    index = (-i) % n  # Negative modulo
    print(f"i={i} -> index={index}")

# ============================================
# TIME & SPACE COMPLEXITY
# ============================================

"""
CIRCULAR TRAVERSAL:
-------------------
Time Complexity: O(n) or O(k)
- Depends on kitne elements traverse kar rahe ho
- Modulo operation O(1) hai

Space Complexity: O(1)
- Extra space nahi chahiye (usually)

Key Formula:
- Next index: (current + 1) % n
- Previous index: (current - 1 + n) % n
- Jump k steps: (current + k) % n

When to use:
- Rotation problems
- Circular buffers
- Round-robin scheduling
- Josephus problem
- Circular arrays
"""

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Circular = Last ke baad first aata hai
Modulo (%) operator is the key!
Next: (i + 1) % n
Previous: (i - 1 + n) % n
Rotation = Circular traversal
Useful for: buffers, scheduling, games
Time: O(n), Space: O(1)
"""

