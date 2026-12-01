# Big O Notation (बिग ओ नोटेशन)

## What is Big O? (Big O kya hai?)

Big O is a mathematical way to describe how fast an algorithm grows when input size increases.

**Simple definition:** Big O tells us the **worst-case scenario** of our algorithm.

Think of it like a speed limit sign:
- Speed limit: 60 km/h → Maximum speed allowed
- Big O: O(n) → Maximum steps algorithm will take

## Why "O"?

"O" stands for **"Order of"** (growth rate ka order)

## The Big O Family (Common Complexities)

Let's understand each one with real examples:

### 1. O(1) - Constant Time ⚡
**"Chahe input kitna bhi bada ho, time same rahega!"**

```python
# Example 1: Array ka first element access karna
def get_first_element(arr):
    return arr[0]  # Bas ek hi step, always!

# Example 2: Simple calculation
def add_two_numbers(a, b):
    return a + b  # Ek hi operation

# Example 3: Dictionary lookup
def get_value(dictionary, key):
    return dictionary[key]  # Direct access
```

**Real-world analogy:** 
Opening your phone's lock screen - same time whether you have 10 apps or 1000 apps!

**Graph:**
```
Time
  |
  |__________ (Flat line - same time always)
      Input Size (n)
```

---

### 2. O(log n) - Logarithmic Time 📉
**"Input double ho, but steps sirf 1 badhenge!"**

```python
# Example: Binary Search
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid  # Mil gaya!
        elif arr[mid] < target:
            left = mid + 1  # Right half mein dhundo
        else:
            right = mid - 1  # Left half mein dhundo
    
    return -1  # Nahi mila

# Example: arr = [1,2,3,4,5,6,7,8,9,10]
# Target = 7
# Step 1: Check middle (5) - Nahi
# Step 2: Check middle of right half (7) - Mil gaya!
# Only 2 steps for 10 elements!
```

**Real-world analogy:**
Finding a word in dictionary:
- Open middle page
- Word before or after?
- Open middle of that half
- Repeat!

**Why so fast?**
- 10 elements → 4 steps max
- 100 elements → 7 steps max
- 1000 elements → 10 steps max
- 1,000,000 elements → 20 steps max!

---

### 3. O(n) - Linear Time 📈
**"Input double ho, time bhi double!"**

```python
# Example 1: Array traverse karna
def print_all_elements(arr):
    for element in arr:  # Har element ko ek baar dekhna padega
        print(element)

# Example 2: Sum calculate karna
def calculate_sum(arr):
    total = 0
    for num in arr:  # n elements = n steps
        total += num
    return total

# Example 3: Search in unsorted array
def linear_search(arr, target):
    for i in range(len(arr)):  # Worst case: poora array check karna padega
        if arr[i] == target:
            return i
    return -1
```

**Real-world analogy:**
Checking attendance in class - har student ka naam bolna padega!

**Graph:**
```
Time
  |     /
  |    /
  |   /
  |  /
  | /
  |/________
      Input Size (n)
```

---

### 4. O(n log n) - Linearithmic Time 📊
**"Linear se thoda zyada, but quadratic se bahut kam!"**

```python
# Example: Merge Sort (efficient sorting)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # Divide: Array ko half mein tod do
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Conquer: Merge kar do
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result
```

**Real-world analogy:**
Organizing a deck of cards by repeatedly splitting and merging!

**Common in:**
- Efficient sorting algorithms (Merge Sort, Quick Sort, Heap Sort)
- Most optimal sorting methods

---

### 5. O(n²) - Quadratic Time 🐌
**"Input double ho, time 4 times ho jata hai!"**

```python
# Example 1: Nested loops
def print_pairs(arr):
    for i in range(len(arr)):      # n times
        for j in range(len(arr)):  # n times for each i
            print(arr[i], arr[j])  # Total: n × n = n²

# Example 2: Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):           # Outer loop: n times
        for j in range(n - i - 1):  # Inner loop: n times
            if arr[j] > arr[j + 1]:
                # Swap
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Example 3: Check all pairs
def find_pair_with_sum(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return (arr[i], arr[j])
    return None
```

**Real-world analogy:**
Comparing every student with every other student in class for a project!

**Warning:** Slow for large inputs!
- 10 elements → 100 operations
- 100 elements → 10,000 operations
- 1000 elements → 1,000,000 operations!

---

### 6. O(2ⁿ) - Exponential Time 💥
**"Bahut slow! Input mein 1 add karo, time double ho jata hai!"**

```python
# Example: Naive Fibonacci (Bad approach!)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)  # Har call 2 aur calls karti hai!

# Why so slow?
# fibonacci(5) calls:
#       fib(5)
#      /      \
#   fib(4)   fib(3)
#   /   \     /   \
# fib(3) fib(2) fib(2) fib(1)
# ... and so on (bahut saare duplicate calls!)
```

**Real-world analogy:**
Chain letter - har person 2 logo ko bhejta hai, wo 2-2 ko, exponential growth!

**Warning:** Avoid at all costs for large inputs!
- n=10 → 1024 operations
- n=20 → 1,048,576 operations
- n=30 → 1,073,741,824 operations! 😱

---

### 7. O(n!) - Factorial Time 🔥
**"Sabse slow! Practically unusable for n > 10"**

```python
# Example: Generate all permutations
def permutations(arr):
    if len(arr) <= 1:
        return [arr]
    
    result = []
    for i in range(len(arr)):
        rest = arr[:i] + arr[i+1:]
        for p in permutations(rest):
            result.append([arr[i]] + p)
    return result

# Why so slow?
# n=3 → 6 permutations (3! = 3×2×1)
# n=5 → 120 permutations
# n=10 → 3,628,800 permutations!
```

**Real-world analogy:**
Trying all possible seating arrangements for n people!

---

## Comparison Chart (Chhote se bade tak)

```
Fastest ⚡
  ↓
O(1)        - Constant
O(log n)    - Logarithmic
O(n)        - Linear
O(n log n)  - Linearithmic
O(n²)       - Quadratic
O(n³)       - Cubic
O(2ⁿ)       - Exponential
O(n!)       - Factorial
  ↓
Slowest 🐌
```

## Visual Comparison (for n=10)

| Complexity | Operations | Example |
|------------|-----------|---------|
| O(1) | 1 | Array access |
| O(log n) | 3-4 | Binary search |
| O(n) | 10 | Linear search |
| O(n log n) | 30-40 | Merge sort |
| O(n²) | 100 | Bubble sort |
| O(2ⁿ) | 1,024 | Bad recursion |
| O(n!) | 3,628,800 | Permutations |

## How to Read Big O?

```python
# O(1) - "O of 1" or "Constant time"
# O(n) - "O of n" or "Linear time"
# O(n²) - "O of n squared" or "Quadratic time"
# O(log n) - "O of log n" or "Logarithmic time"
```

## Rules for Calculating Big O

### Rule 1: Drop Constants
```python
# O(2n) → O(n)
# O(500) → O(1)
# O(13n²) → O(n²)
```

### Rule 2: Drop Non-Dominant Terms
```python
# O(n² + n) → O(n²)  (n² dominates)
# O(n + log n) → O(n)  (n dominates)
# O(5*2ⁿ + 1000n¹⁰⁰) → O(2ⁿ)  (exponential dominates everything!)
```

### Rule 3: Different Inputs = Different Variables
```python
def process_two_arrays(arr1, arr2):
    for item in arr1:  # O(a) where a = len(arr1)
        print(item)
    
    for item in arr2:  # O(b) where b = len(arr2)
        print(item)
    
    # Total: O(a + b), NOT O(n)!
```

## Practice Examples

### Example 1: What's the complexity?
```python
def mystery_function(n):
    for i in range(n):      # Loop 1: n times
        print(i)
    
    for j in range(n):      # Loop 2: n times
        print(j)
```
**Answer:** O(n + n) = O(2n) = O(n) ✅

### Example 2: What's the complexity?
```python
def mystery_function_2(n):
    for i in range(n):          # Outer: n times
        for j in range(n):      # Inner: n times
            print(i, j)
```
**Answer:** O(n × n) = O(n²) ✅

### Example 3: What's the complexity?
```python
def mystery_function_3(n):
    i = 1
    while i < n:
        print(i)
        i = i * 2  # i doubles each time!
```
**Answer:** O(log n) ✅ (i: 1→2→4→8→16... log₂n steps)

## Summary

- **O(1)** - Best! Constant time
- **O(log n)** - Excellent! Logarithmic
- **O(n)** - Good! Linear
- **O(n log n)** - Decent! Linearithmic
- **O(n²)** - Okay for small inputs, bad for large
- **O(2ⁿ)** - Avoid! Exponential
- **O(n!)** - Never use for large n!

**Golden Rule:** Aim for O(1), O(log n), or O(n) whenever possible! 🎯

---

*Next: Calculating Time Complexity of Your Code*
