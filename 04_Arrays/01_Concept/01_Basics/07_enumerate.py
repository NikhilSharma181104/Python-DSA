"""
enumerate() - Index aur value ek saath
Loop mein index track karne ka clean way

Time: O(n), Space: O(1)
"""

fruits = ["apple", "banana", "cherry", "date"]

# ============================================
# WITHOUT enumerate (old way)
# ============================================

print("--- Without enumerate ---")
for i in range(len(fruits)):
    print(i, fruits[i])

# ============================================
# WITH enumerate (clean way)
# ============================================

print("\n--- With enumerate ---")
for i, fruit in enumerate(fruits):
    print(i, fruit)

# ============================================
# CUSTOM START INDEX
# ============================================

print("\n--- Start from 1 ---")
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")

# ============================================
# PRACTICAL USES
# ============================================

print("\n--- Find index of max ---")
nums = [3, 7, 1, 9, 4, 6]
max_idx = 0
for i, val in enumerate(nums):
    if val > nums[max_idx]:
        max_idx = i
print(f"Max value {nums[max_idx]} at index {max_idx}")

print("\n--- Modify based on index ---")
arr = [1, 2, 3, 4, 5]
# Double elements at even indices
result = [val * 2 if i % 2 == 0 else val for i, val in enumerate(arr)]
print("Doubled at even indices:", result)

print("\n--- Create index-value pairs ---")
pairs = list(enumerate(fruits))
print("Pairs:", pairs)

# ============================================
# PROBLEMS
# ============================================

# Problem 1 (Easy): Return index of first element greater than target
# Input: arr = [2, 5, 1, 8, 3], target = 4
# Output: 1  (arr[1] = 5 > 4)
def first_greater(arr, target):
    for i, num in enumerate(arr):
        if num > target:
            return i
    
    return len(arr)

# Problem 2 (Medium): Find all indices where element equals its index
# Input: arr = [0, 2, 2, 3, 5]
# Output: [0, 2, 3]  (arr[0]=0, arr[2]=2, arr[3]=3)
def fixed_points(arr):
    return [i for i, val in enumerate(arr) if val == i]
    pass

