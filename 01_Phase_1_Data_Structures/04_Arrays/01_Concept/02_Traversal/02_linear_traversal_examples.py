# ============================================
# PRACTICAL EXAMPLE 1: Sum of Array
# ============================================

print("\n--- Example 1: Sum of Array ---")

def array_sum(arr):
    """Array ke sabhi elements ka sum nikalo"""
    total = 0
    for num in arr:
        total += num
    return total

numbers = [5, 10, 15, 20, 25]
print(f"Array: {numbers}")
print(f"Sum: {array_sum(numbers)}")

# Built-in function bhi hai
print(f"Sum (built-in): {sum(numbers)}")

# ============================================
# PRACTICAL EXAMPLE 2: Find Maximum
# ============================================

print("\n--- Example 2: Find Maximum ---")

def find_max(arr):
    """Array mein sabse bada element dhundo"""
    if not arr:  # Empty array check
        return None
    
    max_val = arr[0]  # Pehla element as max assume karo
    
    for num in arr:
        if num > max_val:
            max_val = num
    
    return max_val

numbers = [23, 45, 12, 67, 34, 89, 21]
print(f"Array: {numbers}")
print(f"Maximum: {find_max(numbers)}")

# Built-in function
print(f"Maximum (built-in): {max(numbers)}")

# ============================================
# PRACTICAL EXAMPLE 3: Find Minimum
# ============================================

print("\n--- Example 3: Find Minimum ---")

def find_min(arr):
    """Array mein sabse chhota element dhundo"""
    if not arr:
        return None
    
    min_val = arr[0]
    
    for num in arr:
        if num < min_val:
            min_val = num
    
    return min_val

numbers = [23, 45, 12, 67, 34, 89, 21]
print(f"Array: {numbers}")
print(f"Minimum: {find_min(numbers)}")

# Built-in function
print(f"Minimum (built-in): {min(numbers)}")

# ============================================
# PRACTICAL EXAMPLE 4: Count Even Numbers
# ============================================

print("\n--- Example 4: Count Even Numbers ---")

def count_even(arr):
    """Array mein kitne even numbers hain?"""
    count = 0
    for num in arr:
        if num & 1 == 0:  # Even check
            count += 1
    return count

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Array: {numbers}")
print(f"Even numbers count: {count_even(numbers)}")

# ============================================
# PRACTICAL EXAMPLE 5: Print Even Numbers
# ============================================

print("\n--- Example 5: Print Even Numbers ---")

def print_even(arr):
    """Sirf even numbers print karo"""
    print("Even numbers:", end=" ")
    for num in arr:
        if num & 1 == 0:
            print(num, end=" ")
    print()

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print_even(numbers)

# ============================================
# PRACTICAL EXAMPLE 6: Average of Array
# ============================================

print("\n--- Example 6: Average ---")

def calculate_average(arr):
    """Array ka average nikalo"""
    if not arr:
        return 0
    
    total = sum(arr)
    return total / len(arr)

marks = [85, 90, 78, 92, 88]
print(f"Marks: {marks}")
print(f"Average: {calculate_average(marks):.2f}")

# ============================================
# PRACTICAL EXAMPLE 7: Search Element
# ============================================

print("\n--- Example 7: Linear Search ---")

def linear_search(arr, target):
    """
    Array mein target element dhundo
    Mil gaya to index return karo, nahi to -1
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Found! Index return karo
    return -1  # Not found

numbers = [10, 25, 30, 45, 50]
target = 30
result = linear_search(numbers, target)

if result != -1:
    print(f"{target} found at index {result}")
else:
    print(f"{target} not found")

# ============================================
# PRACTICAL EXAMPLE 8: Count Occurrences
# ============================================

print("\n--- Example 8: Count Occurrences ---")

def count_occurrences(arr, target):
    """Target element kitni baar aaya?"""
    count = 0
    for num in arr:
        if num == target:
            count += 1
    return count

numbers = [1, 2, 3, 2, 4, 2, 5]
target = 2
print(f"Array: {numbers}")
print(f"{target} appears {count_occurrences(numbers, target)} times")

# ============================================
# PRACTICAL EXAMPLE 9: Create New Array
# ============================================

print("\n--- Example 9: Double Each Element ---")

def double_elements(arr):
    """Har element ko double kar do"""
    result = []
    for num in arr:
        result.append(num * 2)
    return result

numbers = [1, 2, 3, 4, 5]
doubled = double_elements(numbers)
print(f"Original: {numbers}")
print(f"Doubled: {doubled}")

# List comprehension se bhi kar sakte ho (Pythonic way!)
doubled_v2 = [num * 2 for num in numbers]
print(f"Doubled (comprehension): {doubled_v2}")

# ============================================
# PRACTICAL EXAMPLE 10: Validation
# ============================================

print("\n--- Example 10: Check if All Positive ---")

def all_positive(arr):
    """Kya sabhi numbers positive hain?"""
    for num in arr:
        if num <= 0:
            return False  # Ek bhi negative/zero mila to False
    return True  # Sab positive hain

numbers1 = [1, 2, 3, 4, 5]
numbers2 = [1, -2, 3, 4, 5]

print(f"{numbers1} all positive? {all_positive(numbers1)}")
print(f"{numbers2} all positive? {all_positive(numbers2)}")