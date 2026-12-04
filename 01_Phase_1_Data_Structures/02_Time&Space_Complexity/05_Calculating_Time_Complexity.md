# Calculating Time Complexity (टाइम कॉम्प्लेक्सिटी कैसे निकालें?)

## Step-by-Step Guide

Let's learn how to calculate time complexity of any code like a pro! 🎯

## Rule 1: Simple Statements = O(1)

**Single operations take constant time**

```python
# Example 1: Assignment
x = 5                    # O(1)
y = x + 10              # O(1)
z = x * y               # O(1)

# Example 2: Array access
arr = [1, 2, 3, 4, 5]
first = arr[0]          # O(1) - Direct access
last = arr[-1]          # O(1) - Direct access

# Example 3: Dictionary operations
my_dict = {"name": "Raj", "age": 25}
name = my_dict["name"]  # O(1) - Hash table lookup
my_dict["city"] = "Delhi"  # O(1) - Hash table insert

# Example 4: Math operations
result = (a + b) * c / d  # O(1)
```

**Key Point:** Agar koi loop nahi hai, usually O(1) hai!

---

## Rule 2: Single Loop = O(n)

**Ek loop jo n times chale = O(n)**

```python
# Example 1: Simple loop
def print_numbers(n):
    for i in range(n):  # n times chalega
        print(i)        # O(1) operation
    # Total: n × O(1) = O(n)

# Example 2: Array traversal
def sum_array(arr):
    total = 0           # O(1)
    for num in arr:     # n times (n = length of arr)
        total += num    # O(1)
    return total        # O(1)
    # Total: O(1) + O(n) + O(1) = O(n)

# Example 3: String operations
def count_vowels(s):
    count = 0
    for char in s:      # n times (n = length of string)
        if char in 'aeiou':  # O(1)
            count += 1
    return count
    # Total: O(n)
```

---

## Rule 3: Nested Loops = Multiply!

**Ek loop ke andar ek aur loop = O(n × m)**

### Case 1: Both loops depend on same n → O(n²)

```python
# Example 1: Print all pairs
def print_pairs(n):
    for i in range(n):      # Outer loop: n times
        for j in range(n):  # Inner loop: n times (for each i)
            print(i, j)     # O(1)
    # Total: n × n × O(1) = O(n²)

# Example 2: Bubble sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):              # n times
        for j in range(n - i - 1):  # approximately n times
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    # Total: O(n²)

# Example 3: Matrix operations
def print_matrix(matrix):
    for row in matrix:      # n rows
        for element in row: # m columns
            print(element)
    # Total: O(n × m) or O(n²) if square matrix
```

### Case 2: Independent loops → O(n + m)

```python
# Example: Two separate loops
def process_two_arrays(arr1, arr2):
    # First loop
    for item in arr1:   # n times
        print(item)
    
    # Second loop
    for item in arr2:   # m times
        print(item)
    
    # Total: O(n) + O(m) = O(n + m)
    # NOT O(n × m) because loops are separate!
```

---

## Rule 4: Logarithmic Patterns = O(log n)

**Jab input half hota rahe = O(log n)**

```python
# Example 1: Binary search
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:        # Kitni baar chalega?
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1      # Half reject kar diya!
        else:
            right = mid - 1     # Half reject kar diya!
    
    return -1
    # Har iteration mein half ho raha hai
    # n → n/2 → n/4 → n/8 → ... → 1
    # Total steps: log₂(n)
    # Time: O(log n)

# Example 2: Divide by 2 repeatedly
def count_divisions(n):
    count = 0
    while n > 1:
        n = n // 2  # Har baar half
        count += 1
    return count
    # Time: O(log n)

# Example 3: Powers of 2
def print_powers(n):
    i = 1
    while i < n:
        print(i)
        i = i * 2   # 1, 2, 4, 8, 16, 32...
    # Time: O(log n)
```

**Pattern to recognize:**
- Input half ho raha hai? → O(log n)
- Variable double ho raha hai? → O(log n)

---

## Rule 5: Recursive Functions

**Recursion ka complexity = (Number of calls) × (Work per call)**

### Case 1: Linear Recursion

```python
# Example 1: Factorial
def factorial(n):
    if n <= 1:          # Base case: O(1)
        return 1
    return n * factorial(n - 1)  # Recursive call

# Analysis:
# factorial(5) calls factorial(4)
# factorial(4) calls factorial(3)
# factorial(3) calls factorial(2)
# factorial(2) calls factorial(1)
# Total calls: n
# Work per call: O(1)
# Time: O(n)

# Example 2: Sum of array
def sum_recursive(arr, n):
    if n <= 0:
        return 0
    return arr[n-1] + sum_recursive(arr, n-1)
# Time: O(n)
```

### Case 2: Binary Recursion (Tree-like)

```python
# Example: Fibonacci (Naive approach - BAD!)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Analysis:
#           fib(5)
#          /      \
#      fib(4)    fib(3)
#      /   \      /   \
#   fib(3) fib(2) fib(2) fib(1)
#   ...
# Har call 2 aur calls karti hai
# Total calls: 2^n (approximately)
# Time: O(2^n) - VERY SLOW! 😱
```

### Case 3: Divide and Conquer

```python
# Example: Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])    # T(n/2)
    right = merge_sort(arr[mid:])   # T(n/2)
    
    return merge(left, right)       # O(n)

# Analysis:
# T(n) = 2 × T(n/2) + O(n)
# Using Master Theorem: O(n log n)
```

---

## Rule 6: Drop Constants and Lower Terms

```python
# Example 1: Multiple operations
def example1(n):
    # Part 1
    for i in range(n):      # O(n)
        print(i)
    
    # Part 2
    for j in range(n):      # O(n)
        print(j)
    
    # Part 3
    for k in range(n):      # O(n)
        print(k)
    
    # Total: O(n) + O(n) + O(n) = O(3n)
    # Simplified: O(n) ✅ (Drop constant 3)

# Example 2: Mixed complexities
def example2(n):
    # Part 1: Nested loops
    for i in range(n):
        for j in range(n):
            print(i, j)     # O(n²)
    
    # Part 2: Single loop
    for k in range(n):
        print(k)            # O(n)
    
    # Total: O(n²) + O(n) = O(n² + n)
    # Simplified: O(n²) ✅ (Drop lower term n)
```

**Why drop constants?**
- For large n, 3n ≈ n (difference doesn't matter)
- Big O focuses on growth rate, not exact count

**Why drop lower terms?**
- n² grows much faster than n
- For n=1000: n²=1,000,000 vs n=1,000
- n² dominates!

---

## Common Patterns to Recognize

### Pattern 1: Loop from 1 to n
```python
for i in range(n):
    # O(1) work
# Time: O(n)
```

### Pattern 2: Loop from 1 to n, i doubles
```python
i = 1
while i < n:
    # O(1) work
    i = i * 2
# Time: O(log n)
```

### Pattern 3: Loop from 1 to n, i increments by k
```python
for i in range(0, n, k):  # i += k each time
    # O(1) work
# Time: O(n/k) = O(n) (constant k dropped)
```

### Pattern 4: Nested loops with different ranges
```python
for i in range(n):
    for j in range(i):  # j goes from 0 to i
        # O(1) work
# Iterations: 0 + 1 + 2 + ... + (n-1) = n(n-1)/2
# Time: O(n²)
```

### Pattern 5: Loop with break
```python
for i in range(n):
    if condition:
        break  # Might exit early
    # O(1) work
# Best case: O(1)
# Worst case: O(n)
# We consider worst case: O(n)
```

---

## Practice Problems

### Problem 1: Calculate complexity
```python
def mystery1(n):
    for i in range(n):
        for j in range(i):
            print(i, j)
```
**Solution:**
- Outer loop: n times
- Inner loop: 0, 1, 2, ..., n-1 times
- Total: 0+1+2+...+(n-1) = n(n-1)/2 = O(n²) ✅

### Problem 2: Calculate complexity
```python
def mystery2(n):
    i = n
    while i > 0:
        print(i)
        i = i // 2
```
**Solution:**
- i: n → n/2 → n/4 → ... → 1
- Halving each time
- Time: O(log n) ✅

### Problem 3: Calculate complexity
```python
def mystery3(arr1, arr2):
    for i in arr1:
        print(i)
    
    for i in arr1:
        for j in arr2:
            print(i, j)
```
**Solution:**
- First loop: O(n) where n = len(arr1)
- Second nested loop: O(n × m) where m = len(arr2)
- Total: O(n) + O(n×m) = O(n×m) ✅ (n×m dominates)

### Problem 4: Calculate complexity
```python
def mystery4(n):
    for i in range(n):
        j = 1
        while j < n:
            print(i, j)
            j = j * 2
```
**Solution:**
- Outer loop: n times
- Inner loop: log n times (j doubles)
- Total: O(n × log n) = O(n log n) ✅

---

## Quick Reference Table

| Code Pattern | Complexity |
|--------------|------------|
| Single statement | O(1) |
| One loop (1 to n) | O(n) |
| Two nested loops | O(n²) |
| Three nested loops | O(n³) |
| Loop with i *= 2 | O(log n) |
| Loop with i /= 2 | O(log n) |
| Binary search | O(log n) |
| Linear search | O(n) |
| Merge sort | O(n log n) |
| Quick sort (avg) | O(n log n) |
| Bubble sort | O(n²) |
| Fibonacci (naive) | O(2ⁿ) |

---

## Tips for Calculating Complexity

1. **Identify loops** - Har loop ka contribution dekho
2. **Nested loops** - Multiply karo
3. **Sequential loops** - Add karo
4. **Recursion** - Tree draw karo
5. **Drop constants** - 5n → n
6. **Drop lower terms** - n² + n → n²
7. **Worst case** - Always consider worst case

**Remember:** Practice makes perfect! Jitna zyada code dekhoge, utna easy ho jayega! 💪

---

_Previous: [Best, Average, and Worst Case Analysis](04_Best_Average_Worst_Case.md)_  
_Next: [Space Complexity](06_Space_Complexity.md)_
