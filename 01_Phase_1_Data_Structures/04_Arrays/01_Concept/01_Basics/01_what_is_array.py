"""
Array Basics - What is an Array?
Introduction to arrays and their fundamental concepts
"""

# ============================================
# WHAT IS AN ARRAY? (Array kya hai?)
# ============================================

"""
Array ek data structure hai jo:
1. Similar type ke elements store karta hai
2. Continuous memory mein store hota hai
3. Index-based access provide karta hai (0 se start)

Time: O(1) for access by index
Space: O(n) where n = number of elements
"""

# ============================================
# PYTHON LISTS (Dynamic Arrays)
# ============================================

# Python mein built-in array nahi hai, LIST hai
# List = Dynamic Array (size badh sakta hai)

# Example 1: Simple array/list banao
numbers = [10, 20, 30, 40, 50]
print("Array:", numbers)
print("Type:", type(numbers))

# ============================================
# INDEX-BASED ACCESS (Index se access karo)
# ============================================

# Index 0 se start hota hai
print("\n--- Index-based Access ---")
print("First element (index 0):", numbers[0])    # 10
print("Second element (index 1):", numbers[1])   # 20
print("Last element (index -1):", numbers[-1])   # 50 (negative indexing)
print("Second last (index -2):", numbers[-2])    # 40

# ============================================
# CONTINUOUS MEMORY (Ek ke baad ek memory)
# ============================================

"""
Memory mein kuch aisa dikhta hai:

Index:    0    1    2    3    4
Value:   [10] [20] [30] [40] [50]
Address: 100  104  108  112  116  (example addresses)

Har element continuous memory mein hai
Isliye index se direct access O(1) time mein hota hai!

Formula: address = base_address + (index x element_size)
"""

# ============================================
# FIXED vs DYNAMIC ARRAY
# ============================================

print("\n--- Fixed vs Dynamic ---")

# Fixed Array (C/C++ style - using array module)
import array as arr
fixed_arr = arr.array('i', [1, 2, 3, 4, 5])  # 'i' = integer type
print("Fixed array:", fixed_arr)
print("Type:", type(fixed_arr))
# Fixed array mein sirf same type ke elements

# Dynamic Array (Python list - recommended!)
dynamic_arr = [1, 2, 3, 4, 5]
dynamic_arr.append(6)  # Size badh gaya!
dynamic_arr.append(7)
print("\nDynamic array:", dynamic_arr)
print("Type:", type(dynamic_arr))
# Dynamic array mein size automatically badh jata hai

# ============================================
# ARRAY vs LIST (Python mein)
# ============================================

"""
ARRAY (array module):
- Fixed type (sirf int, float, etc.)
- Memory efficient
- Kam use hota hai
- C-style arrays

LIST (built-in):
- Any type (int, string, mixed)
- Easy to use
- Zyada use hota hai
- Dynamic size
- Python's default

DSA mein hum LIST use karenge!
"""

# Mixed type list (Python ki specialty)
mixed = [1, "hello", 3.14, True, [1, 2, 3]]
print("\n--- Mixed Type List ---")
print("Mixed list:", mixed)
print("Integer:", mixed[0], type(mixed[0]))
print("String:", mixed[1], type(mixed[1]))
print("Float:", mixed[2], type(mixed[2]))
print("Boolean:", mixed[3], type(mixed[3]))
print("Nested list:", mixed[4], type(mixed[4]))

# ============================================
# ARRAY PROPERTIES
# ============================================

arr = [5, 2, 8, 1, 9, 3]

print("\n--- Array Properties ---")
print("Original array:", arr)
print("Length:", len(arr))           # O(1)
print("Max element:", max(arr))      # O(n)
print("Min element:", min(arr))      # O(n)
print("Sum of elements:", sum(arr))  # O(n)
print("Count of 2:", arr.count(2))   # O(n)
print("Index of 8:", arr.index(8))   # O(n)

# Check if element exists
print("\nIs 5 in array?", 5 in arr)  # O(n)
print("\nIs 5 in array?", 5 not in arr)  # O(n)
print("Is 10 in array?", 10 in arr)  # O(n)
print("Is 10 in array?", 10 not in arr)  # O(n)

# ============================================
# TIME COMPLEXITY SUMMARY
# ============================================

"""
ARRAY OPERATIONS TIME COMPLEXITY:
----------------------------------
Operation               Time Complexity
-----------------------------------------
Access by index         O(1)  - Direct access
Search (unsorted)       O(n)  - Linear search
Length                  O(1)  - Stored property
Max/Min/Sum             O(n)  - Must check all
Count/Index             O(n)  - Linear search
Membership (in)         O(n)  - Linear search

SPACE COMPLEXITY:
-----------------
Array storage           O(n)  - n elements
"""

# ============================================
# PRACTICAL EXAMPLE
# ============================================

print("\n--- Practical Example: Student Marks ---")

# Student marks store karo
marks = [85, 92, 78, 95, 88]
names = ["Raj", "Priya", "Amit", "Sneha", "Vikram"]

print("Student Marks:")
for i in range(len(marks)):
    print(f"{names[i]}: {marks[i]}")

# Average nikalo
average = sum(marks) / len(marks)
print(f"\nClass Average: {average:.2f}")

# Highest marks
max_marks = max(marks)
topper_index = marks.index(max_marks)
print(f"Topper: {names[topper_index]} with {max_marks} marks")

# Students above average
above_avg = 0
for mark in marks:
    if mark > average:
        above_avg += 1
print(f"Students above average: {above_avg}")

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
Array = Collection of similar elements
Index 0 se start hota hai
Direct access = O(1) time
Python mein LIST use karo (dynamic array)
Continuous memory mein store hota hai
Negative indexing supported (-1 = last)
Mixed types allowed in Python lists
"""

