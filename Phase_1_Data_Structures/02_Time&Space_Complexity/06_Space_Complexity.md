# Space Complexity (स्पेस कॉम्प्लेक्सिटी)

## What is Space Complexity? (Space Complexity kya hai?)

Space complexity tells us **how much extra memory** our algorithm needs as input size grows.

**Simple definition:** Kitni memory chahiye algorithm ko run karne ke liye?

## Two Types of Space

### 1. Fixed Space (Input Space)

**Input ke liye jo space chahiye**

- Function parameters
- Input data
- We DON'T count this in space complexity!

### 2. Auxiliary Space (Extra Space)

**Algorithm ke liye extra jo space chahiye**

- Variables
- Data structures (arrays, lists, etc.)
- Recursion call stack
- We COUNT this in space complexity! ✅

**Space Complexity = Auxiliary Space** (usually)

---

## Common Space Complexities

### 1. O(1) - Constant Space ⚡

**"Input kitna bhi bada ho, extra memory same rahegi!"**

```python
# Example 1: Simple variables
def add_numbers(a, b):
    result = a + b      # Sirf ek variable
    return result
# Space: O(1) - Only one variable

# Example 2: Swap two numbers
def swap(a, b):
    temp = a    # Ek extra variable
    a = b
    b = temp
    return a, b
# Space: O(1) - Fixed number of variables

# Example 3: Find max in array
def find_max(arr):
    max_val = arr[0]    # Ek variable
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val
# Space: O(1) - Only one extra variable
# Note: arr is input, so we don't count it!

# Example 4: Loop with counter
def sum_array(arr):
    total = 0       # Variable 1
    for i in range(len(arr)):  # i is variable 2
        total += arr[i]
    return total
# Space: O(1) - Fixed variables (total, i)
```

**Key Point:** Agar sirf kuch variables use kar rahe ho (not dependent on n), then O(1)!

---

### 2. O(n) - Linear Space 📈

**"Input double ho, memory bhi double!"**

```python
# Example 1: Create new array
def create_copy(arr):
    new_arr = []
    for num in arr:
        new_arr.append(num)  # n elements store kar rahe hain
    return new_arr
# Space: O(n) - New array of size n

# Example 2: Store even numbers
def get_even_numbers(arr):
    evens = []
    for num in arr:
        if num % 2 == 0:
            evens.append(num)
    return evens
# Space: O(n) - Worst case: all numbers even

# Example 3: Reverse array (new array)
def reverse_array(arr):
    reversed_arr = []
    for i in range(len(arr) - 1, -1, -1):
        reversed_arr.append(arr[i])
    return reversed_arr
# Space: O(n) - New array of size n

# Example 4: Hash map for frequency
def count_frequency(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
    return freq
# Space: O(n) - Dictionary can have n unique elements
```

---

### 3. O(n²) - Quadratic Space 📊

**"2D arrays ya nested structures"**

```python
# Example 1: Create 2D matrix
def create_matrix(n):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        matrix.append(row)
    return matrix
# Space: O(n²) - n×n matrix

# Example 2: Store all pairs
def get_all_pairs(arr):
    pairs = []
    for i in range(len(arr)):
        for j in range(len(arr)):
            pairs.append((arr[i], arr[j]))
    return pairs
# Space: O(n²) - n² pairs stored

# Example 3: Adjacency matrix for graph
def create_graph(n):
    graph = [[0] * n for _ in range(n)]
    return graph
# Space: O(n²) - n×n matrix
```

---

### 4. O(log n) - Logarithmic Space 📉

**"Usually recursion with divide and conquer"**

```python
# Example 1: Binary search (recursive)
def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

# Space: O(log n)
# Why? Recursion stack depth = log n
# Each call: left → mid or mid → right (half each time)

# Example 2: Calculate power
def power(base, exp):
    if exp == 0:
        return 1

    half = power(base, exp // 2)

    if exp % 2 == 0:
        return half * half
    else:
        return base * half * half

# Space: O(log n) - Recursion depth = log n
```

---

## Recursion and Space Complexity

**Important:** Recursion uses call stack memory!

### Example 1: Linear Recursion

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Call stack:
# factorial(5)
#   → factorial(4)
#     → factorial(3)
#       → factorial(2)
#         → factorial(1) ✓
#
# Maximum depth: n
# Space: O(n) - Call stack
```

### Example 2: Binary Recursion (Call Stack Lifecycle)

Bohot saare beginners recursion ka space complexity nikalne mein galti karte hain:
> *"Fibonacci tree mein $2^n$ nodes hain, toh kya space complexity $O(2^n)$ hai?"*
> ❌ **BILKUL NAHI!** Space complexity **$O(n)$** hoti hai.

$$\mathbf{\text{Auxiliary Space Complexity of Recursion}} = \mathbf{\text{Height of the Call Tree}}$$

Computer memory mein call stack ek time par **sirf ek branch** ko store karta hai—do sibling recursive calls kabhi bhi call stack mein ek sath nahi hote:

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Call tree for fib(4):
#                fib(4)                     <-- Level 0 (Height 1)
#              /        \
#          fib(3)        fib(2)             <-- Level 1 (Height 2)
#         /      \       /    \
#      fib(2)   fib(1) fib(1) fib(0)        <-- Level 2 (Height 3)
#      /    \
#   fib(1) fib(0)                           <-- Level 3 (Height 4)
#
# Stack flow:
# 1. fib(4) -> [fib(4)]
# 2. fib(3) -> [fib(4), fib(3)]
# 3. fib(2) -> [fib(4), fib(3), fib(2)]
# 4. fib(1) -> [fib(4), fib(3), fib(2), fib(1)]  (Max depth = 4)
# 5. fib(1) returns -> [fib(4), fib(3), fib(2)], then fib(0) runs and pops
# 6. Right subtree fib(2) only enters stack AFTER left subtree finishes!
#
# Time: O(1.618^n) | Auxiliary Space: O(n)
```

| Algorithm Pattern | Recursion Recurrence | Time Complexity | Auxiliary Space (Tree Height) |
| :--- | :--- | :--- | :--- |
| **Factorial / Linear Recursion** | $T(n) = T(n-1) + O(1)$ | $O(n)$ | $\mathbf{O(n)}$ |
| **Binary Search (Recursive)** | $T(n) = T(n/2) + O(1)$ | $O(\log n)$ | $\mathbf{O(\log n)}$ |
| **Merge Sort** | $T(n) = 2T(n/2) + O(n)$ | $O(n \log n)$ | $\mathbf{O(n)}$ (Array) / $\mathbf{O(\log n)}$ (Stack) |
| **Fibonacci (Naive)** | $T(n) = T(n-1) + T(n-2)$ | $O(1.618^n)$ | $\mathbf{O(n)}$ |
| **Tower of Hanoi** | $T(n) = 2T(n-1) + O(1)$ | $O(2^n)$ | $\mathbf{O(n)}$ |
| **Generate Subsets (Powerset)** | $T(n) = 2T(n-1) + O(1)$ | $O(2^n)$ | $\mathbf{O(n)}$ |

### Example 3: Tail Recursion (Optimized)

```python
def factorial_tail(n, accumulator=1):
    if n <= 1:
        return accumulator
    return factorial_tail(n - 1, n * accumulator)

# Space: O(n) in Python (no tail call optimization)
# Space: O(1) in languages with tail call optimization
```

---

## In-Place vs Out-of-Place Algorithms

### In-Place: O(1) Space ✅

**Original array ko hi modify karo**

```python
# Example 1: Reverse array in-place
def reverse_in_place(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr
# Space: O(1) - Only two variables

# Example 2: Remove duplicates in-place
def remove_duplicates(arr):
    if not arr:
        return 0

    write_index = 1
    for i in range(1, len(arr)):
        if arr[i] != arr[i-1]:
            arr[write_index] = arr[i]
            write_index += 1
    return write_index
# Space: O(1) - Only counters
```

### Out-of-Place: O(n) Space

**Naya array banao**

```python
# Example 1: Reverse array (new array)
def reverse_new_array(arr):
    return arr[::-1]  # New array created
# Space: O(n)

# Example 2: Filter array
def filter_positive(arr):
    result = []
    for num in arr:
        if num > 0:
            result.append(num)
    return result
# Space: O(n)
```

---

## Common Mistakes

### Mistake 1: Counting Input Space ❌

```python
def process_array(arr):  # arr is input
    total = 0            # Only this counts!
    for num in arr:
        total += num
    return total
# Space: O(1) ✅ NOT O(n)
# arr is input, we don't count it
```

### Mistake 2: Confusing Time and Space ❌

```python
def print_array(arr):
    for num in arr:  # O(n) time
        print(num)   # O(1) space
# Time: O(n)
# Space: O(1) ✅
```

### Mistake 3: Not Counting Recursion Stack ❌

```python
def sum_recursive(arr, n):
    if n <= 0:
        return 0
    return arr[n-1] + sum_recursive(arr, n-1)
# Space: O(n) ✅ NOT O(1)
# Recursion stack has n calls
```

---

## Time vs Space Trade-off

Sometimes we can trade time for space or vice versa!

### Example: Fibonacci

#### Approach 1: Recursive (Simple but slow)

```python
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)
# Time: O(2^n) 😱
# Space: O(n) - Recursion stack
```

#### Approach 2: Memoization (Fast but uses memory)

```python
def fib_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]
# Time: O(n) ✅
# Space: O(n) - Memo dictionary + recursion
```

#### Approach 3: Iterative (Fast and memory efficient)

```python
def fib_iterative(n):
    if n <= 1:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr
# Time: O(n) ✅
# Space: O(1) ✅✅ Best!
```

---

## How to Calculate Space Complexity

### Step 1: Identify Extra Variables

```python
def example(arr):
    x = 5           # O(1)
    y = 10          # O(1)
    z = x + y       # O(1)
    # Total: O(1)
```

### Step 2: Identify Extra Data Structures

```python
def example(arr):
    new_list = []           # O(n) in worst case
    for num in arr:
        new_list.append(num)
    # Total: O(n)
```

### Step 3: Count Recursion Depth

```python
def example(n):
    if n <= 0:
        return
    example(n - 1)  # Recursion depth = n
    # Total: O(n)
```

### Step 4: Add Them Up

```python
def example(arr):
    # Part 1: Variables
    count = 0               # O(1)

    # Part 2: New array
    result = []             # O(n)
    for num in arr:
        result.append(num)

    # Total: O(1) + O(n) = O(n)
```

---

## Practice Problems

### Problem 1: What's the space complexity?

```python
def mystery1(n):
    for i in range(n):
        print(i)
```

**Answer:** O(1) - Only variable i, no extra structures

### Problem 2: What's the space complexity?

```python
def mystery2(arr):
    result = []
    for i in range(len(arr)):
        result.append(arr[i] * 2)
    return result
```

**Answer:** O(n) - New array of size n

### Problem 3: What's the space complexity?

```python
def mystery3(n):
    if n <= 0:
        return
    print(n)
    mystery3(n - 1)
```

**Answer:** O(n) - Recursion stack depth = n

### Problem 4: What's the space complexity?

```python
def mystery4(arr):
    seen = set()
    for num in arr:
        seen.add(num)
    return len(seen)
```

**Answer:** O(n) - Set can have n unique elements

---

## Quick Reference

| Operation             | Space    |
| --------------------- | -------- |
| Few variables         | O(1)     |
| Array of size n       | O(n)     |
| 2D array n×n          | O(n²)    |
| Recursion depth n     | O(n)     |
| Recursion depth log n | O(log n) |
| Hash map with n items | O(n)     |

---

## Key Takeaways

1. **Space = Extra memory needed** (not input)
2. **Count variables, arrays, recursion stack**
3. **In-place algorithms** = O(1) space (best!)
4. **Recursion uses stack space** = Don't forget!
5. **Trade-off exists** between time and space

**Pro Tip:** Agar interview mein space optimize karna ho, try in-place algorithms! 💡

---

_Previous: [Calculating Time Complexity](05_Calculating_Time_Complexity.md)_  
_Next: [Practice Problems](07_Practice_Problems.md)_
