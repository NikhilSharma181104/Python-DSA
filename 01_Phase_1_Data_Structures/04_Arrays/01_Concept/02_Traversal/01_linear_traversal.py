"""
Linear Traversal - Array ko start se end tak traverse karna
Sabse basic aur important traversal technique
"""

# ============================================
# METHOD 1: Using for loop with elements
# ============================================

print("--- Method 1: Direct Element Access ---")

arr = [10, 20, 30, 40, 50]

# Har element ko directly access karo
for element in arr:
    print(element, end=" ")
print()

# Time Complexity: O(n)
# Space Complexity: O(1)

# ============================================
# METHOD 2: Using for loop with index
# ============================================

print("\n--- Method 2: Index-based Access ---")

arr = [10, 20, 30, 40, 50]

# Index ke through access karo
for i in range(len(arr)):
    print(f"Index {i}: {arr[i]}")

# Ye method tab use karo jab index bhi chahiye
# Time: O(n), Space: O(1)

# ============================================
# METHOD 3: Using while loop
# ============================================

print("\n--- Method 3: While Loop ---")

arr = [10, 20, 30, 40, 50]
i = 0

while i < len(arr):
    print(arr[i], end=" ")
    i += 1
print()

# Time: O(n), Space: O(1)

# ============================================
# METHOD 4: Using enumerate (Index + Element)
# ============================================

print("\n--- Method 4: Enumerate (Best for index + element) ---")

arr = [10, 20, 30, 40, 50]

# Index aur element dono chahiye? Use enumerate!
for index, element in enumerate(arr):
    print(f"arr[{index}] = {element}")

# Time: O(n), Space: O(1)

# ============================================
# TRAVERSAL WITH MULTIPLE ARRAYS
# ============================================

print("\n--- Traversal with Multiple Arrays ---")

names = ["Raj", "Priya", "Amit"]
ages = [25, 23, 27]
cities = ["Delhi", "Mumbai", "Bangalore"]

# Parallel traversal using zip
print("Student Details:")
for name, age, city in zip(names, ages, cities):
    print(f"{name} ({age} years) from {city}")

# ============================================
# COMMON PATTERNS IN TRAVERSAL
# ============================================

print("\n--- Common Patterns ---")

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Pattern 1: Process every element
print("All elements:", [x for x in arr])

# Pattern 2: Filter elements
print("Even only:", [x for x in arr if x % 2 == 0])

# Pattern 3: Transform elements
print("Squares:", [x**2 for x in arr])

# Pattern 4: Conditional transform
print("Double if even:", [x*2 if x%2==0 else x for x in arr])

# ============================================
# TIME & SPACE COMPLEXITY
# ============================================

"""
LINEAR TRAVERSAL:
-----------------
Time Complexity: O(n)
- Har element ko ek baar visit karte hain
- n = array length

Space Complexity: O(1)
- Sirf kuch variables use karte hain
- Extra array nahi banate (usually)

When to use:
- Jab har element ko process karna ho
- Sum, max, min, count, search
- Validation checks
- Transformation
"""

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Linear traversal = Start se end tak ek baar
Time: O(n) - Har element ek baar
Space: O(1) - Extra space nahi
Use cases: Sum, max, min, search, count
for loop sabse common
enumerate jab index bhi chahiye
List comprehension for transformations
"""

