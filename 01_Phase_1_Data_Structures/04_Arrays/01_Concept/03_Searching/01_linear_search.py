"""
Linear Search - Sabse simple searching algorithm
Array mein element ko sequentially dhundo
"""

# ============================================
# BASIC LINEAR SEARCH
# ============================================

print("--- Basic Linear Search ---")

def linear_search(arr, target):
    """
    Array mein target element dhundo
    Mil gaya to index return karo, nahi to -1
    
    Time: O(n) - Worst case: poora array check
    Space: O(1) - Extra space nahi
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Found! Index return karo
    return -1  # Not found

# Test
numbers = [64, 34, 25, 12, 22, 11, 90]
target = 22

result = linear_search(numbers, target)
print(f"Array: {numbers}")
print(f"Searching for: {target}")

if result != -1:
    print(f"Found at index {result}")
else:
    print(f"Not found")

# ============================================
# LINEAR SEARCH - All Occurrences
# ============================================

print("\n--- Find All Occurrences ---")

def linear_search_all(arr, target):
    """
    Target element ke saare indices return karo
    """
    indices = []
    
    for i in range(len(arr)):
        if arr[i] == target:
            indices.append(i)
    
    return indices

numbers = [10, 20, 30, 20, 40, 20, 50]
target = 20

indices = linear_search_all(numbers, target)
print(f"Array: {numbers}")
print(f"Searching for: {target}")
print(f"Found at indices: {indices}")

# ============================================
# LINEAR SEARCH - Count Occurrences
# ============================================

print("\n--- Count Occurrences ---")

def count_occurrences(arr, target):
    """Target kitni baar aaya?"""
    count = 0
    
    for num in arr:
        if num == target:
            count += 1
    
    return count

numbers = [1, 2, 3, 2, 4, 2, 5]
target = 2

count = count_occurrences(numbers, target)
print(f"Array: {numbers}")
print(f"{target} appears {count} times")

# ============================================
# LINEAR SEARCH - First and Last Position
# ============================================

print("\n--- First and Last Position ---")

def find_first_last(arr, target):
    """
    Target ka first aur last position return karo
    """
    first = -1
    last = -1
    
    for i in range(len(arr)):
        if arr[i] == target:
            if first == -1:
                first = i  # First occurrence
            last = i  # Keep updating last
    
    return first, last

numbers = [1, 2, 3, 2, 4, 2, 5]
target = 2

first, last = find_first_last(numbers, target)
print(f"Array: {numbers}")
print(f"{target} first at: {first}, last at: {last}")

# ============================================
# LINEAR SEARCH - With Condition
# ============================================

print("\n--- Search with Condition ---")

def search_greater_than(arr, value):
    """
    Value se bada pehla element dhundo
    """
    for i in range(len(arr)):
        if arr[i] > value:
            return i
    return -1

numbers = [10, 20, 30, 40, 50]
value = 25

result = search_greater_than(numbers, value)
print(f"Array: {numbers}")
print(f"First element > {value} at index: {result}")

# ============================================
# LINEAR SEARCH - Minimum Element
# ============================================

print("\n--- Find Minimum Element ---")

def find_min_index(arr):
    """
    Sabse chhota element ka index return karo
    """
    if not arr:
        return -1
    
    min_index = 0
    
    for i in range(1, len(arr)):
        if arr[i] < arr[min_index]:
            min_index = i
    
    return min_index

numbers = [64, 34, 25, 12, 22, 11, 90]
min_idx = find_min_index(numbers)
print(f"Array: {numbers}")
print(f"Minimum element {numbers[min_idx]} at index {min_idx}")

# ============================================
# LINEAR SEARCH - Maximum Element
# ============================================

print("\n--- Find Maximum Element ---")

def find_max_index(arr):
    """Sabse bada element ka index return karo"""
    if not arr:
        return -1
    
    max_index = 0
    
    for i in range(1, len(arr)):
        if arr[i] > arr[max_index]:
            max_index = i
    
    return max_index

numbers = [64, 34, 25, 12, 22, 11, 90]
max_idx = find_max_index(numbers)
print(f"Array: {numbers}")
print(f"Maximum element {numbers[max_idx]} at index {max_idx}")

# ============================================
# LINEAR SEARCH - Search in Range
# ============================================

print("\n--- Search in Range ---")

def search_in_range(arr, target, start, end):
    """
    Array ke specific range mein search karo
    start se end tak (inclusive)
    """
    for i in range(start, end + 1):
        if i < len(arr) and arr[i] == target:
            return i
    return -1

numbers = [10, 20, 30, 40, 50, 60, 70]
target = 40

result = search_in_range(numbers, target, 2, 5)
print(f"Array: {numbers}")
print(f"Searching {target} in range [2, 5]")
if result != -1:
    print(f"Found at index {result}")

# ============================================
# BEST, AVERAGE, WORST CASE
# ============================================

print("\n--- Complexity Analysis ---")

"""
LINEAR SEARCH COMPLEXITY:
-------------------------

Best Case: O(1)
- Target pehle position pe mil gaya
- Example: [5, 2, 8, 1], target=5

Average Case: O(n/2) = O(n)
- Target middle mein somewhere
- Average n/2 comparisons

Worst Case: O(n)
- Target last position pe hai
- Ya target array mein hai hi nahi
- Poora array check karna padega

Space Complexity: O(1)
- Sirf kuch variables use karte hain
"""

# ============================================
# WHEN TO USE LINEAR SEARCH?
# ============================================

"""
LINEAR SEARCH USE KARO JAB:
---------------------------

[+] Array unsorted ho
[+] Array chhota ho (n < 100)
[+] Ek hi baar search karna ho
[+] Simple implementation chahiye
[+] Binary search implement nahi kar sakte

❌ LINEAR SEARCH MAT USE KARO JAB:
----------------------------------

❌ Array bahut bada ho (n > 10000)
❌ Multiple searches karne hain
❌ Array sorted hai (use binary search!)
❌ Performance critical hai
"""

# ============================================
# ADVANTAGES & DISADVANTAGES
# ============================================

"""
ADVANTAGES:
-----------
[+] Simple to implement
[+] Works on unsorted arrays
[+] Works on any data type
[+] No preprocessing needed
[+] Good for small arrays

DISADVANTAGES:
--------------
❌ Slow for large arrays
❌ O(n) time complexity
❌ Not efficient for multiple searches
❌ Better alternatives exist (binary search)
"""

# ============================================
# PRACTICAL APPLICATIONS
# ============================================

"""
REAL-WORLD USES:
----------------
1. Small datasets
2. Unsorted data
3. One-time searches
4. Finding all occurrences
5. Simple validation checks
6. Debugging and testing
"""

# ============================================
# KEY TAKEAWAYS
# ============================================

"""
[+] Linear search = Sequential search
[+] Check har element ek ek karke
[+] Time: O(n) - Worst case
[+] Space: O(1) - No extra space
[+] Works on unsorted arrays
[+] Simple but slow for large data
[+] Best case: O(1) - Element pehle position pe
[+] Use for small arrays or unsorted data
"""
