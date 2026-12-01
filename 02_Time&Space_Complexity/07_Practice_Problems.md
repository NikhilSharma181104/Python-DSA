# Practice Problems - Time & Space Complexity

## How to Use This Guide

For each problem:
1. Try to solve it yourself first
2. Calculate time and space complexity
3. Then check the answer
4. Understand the explanation

---

## Level 1: Beginner Problems 🟢

### Problem 1: Simple Loop
```python
def problem1(n):
    for i in range(n):
        print(i)
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n)
- Loop runs n times
- Each print is O(1)
- Total: n × O(1) = O(n)

**Space Complexity:** O(1)
- Only variable i
- No extra data structures

</details>

---

### Problem 2: Two Separate Loops
```python
def problem2(n):
    for i in range(n):
        print(i)
    
    for j in range(n):
        print(j)
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n)
- First loop: O(n)
- Second loop: O(n)
- Total: O(n) + O(n) = O(2n) = O(n)
- Constants dropped!

**Space Complexity:** O(1)
- Only variables i and j

</details>

---

### Problem 3: Nested Loops
```python
def problem3(n):
    for i in range(n):
        for j in range(n):
            print(i, j)
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n²)
- Outer loop: n times
- Inner loop: n times for each outer
- Total: n × n = n²

**Space Complexity:** O(1)
- Only variables i and j

</details>

---

### Problem 4: Array Creation
```python
def problem4(n):
    arr = []
    for i in range(n):
        arr.append(i)
    return arr
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n)
- Loop runs n times
- Each append is O(1) amortized

**Space Complexity:** O(n)
- Array stores n elements

</details>

---

### Problem 5: Constant Operations
```python
def problem5(arr):
    if len(arr) > 0:
        return arr[0]
    return None
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(1)
- len() is O(1)
- Array access is O(1)
- No loops!

**Space Complexity:** O(1)
- No extra space used

</details>

---

## Level 2: Intermediate Problems 🟡

### Problem 6: Dependent Nested Loop
```python
def problem6(n):
    for i in range(n):
        for j in range(i):
            print(i, j)
```

**Question:** What is the time complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n²)
- When i=0: 0 iterations
- When i=1: 1 iteration
- When i=2: 2 iterations
- ...
- When i=n-1: n-1 iterations
- Total: 0 + 1 + 2 + ... + (n-1) = n(n-1)/2 = O(n²)

**Space Complexity:** O(1)

</details>

---

### Problem 7: Halving Loop
```python
def problem7(n):
    i = n
    while i > 0:
        print(i)
        i = i // 2
```

**Question:** What is the time complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(log n)
- i: n → n/2 → n/4 → n/8 → ... → 1
- Halving each time
- Number of steps: log₂(n)

**Space Complexity:** O(1)

</details>

---

### Problem 8: Doubling Loop
```python
def problem8(n):
    i = 1
    while i < n:
        print(i)
        i = i * 2
```

**Question:** What is the time complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(log n)
- i: 1 → 2 → 4 → 8 → 16 → ... → n
- Doubling each time
- Number of steps: log₂(n)

**Space Complexity:** O(1)

</details>

---

### Problem 9: Linear Search
```python
def problem9(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
```

**Question:** Best, Average, and Worst case?

<details>
<summary>Click to see answer</summary>

**Best Case:** O(1)
- Target at first position

**Average Case:** O(n)
- Target somewhere in middle

**Worst Case:** O(n)
- Target at end or not present

**Space Complexity:** O(1)

</details>

---

### Problem 10: Create 2D Matrix
```python
def problem10(n):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        matrix.append(row)
    return matrix
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n²)
- Outer loop: n times
- Inner loop: n times
- Total: n × n = n²

**Space Complexity:** O(n²)
- Matrix has n × n elements

</details>

---

## Level 3: Advanced Problems 🔴

### Problem 11: Recursive Factorial
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n)
- n recursive calls
- Each call does O(1) work

**Space Complexity:** O(n)
- Recursion stack depth = n
- Call stack: factorial(n) → factorial(n-1) → ... → factorial(1)

</details>

---

### Problem 12: Fibonacci (Naive)
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(2ⁿ)
- Each call makes 2 more calls
- Tree of calls grows exponentially
- Very slow!

**Space Complexity:** O(n)
- Maximum recursion depth = n
- Only one path active at a time in stack

</details>

---

### Problem 13: Binary Search
```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(log n)
- Each iteration halves the search space
- n → n/2 → n/4 → ... → 1

**Space Complexity:** O(1)
- Only variables: left, right, mid

</details>

---

### Problem 14: Merge Two Sorted Arrays
```python
def merge_sorted(arr1, arr2):
    result = []
    i = j = 0
    
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n + m)
- n = len(arr1), m = len(arr2)
- Visit each element once

**Space Complexity:** O(n + m)
- Result array stores all elements

</details>

---

### Problem 15: Find Duplicates
```python
def find_duplicates(arr):
    seen = set()
    duplicates = []
    
    for num in arr:
        if num in seen:
            duplicates.append(num)
        else:
            seen.add(num)
    
    return duplicates
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n)
- Loop through array once
- Set operations (add, in) are O(1) average

**Space Complexity:** O(n)
- Set can store up to n elements
- Duplicates list can store up to n elements
- Total: O(n)

</details>

---

### Problem 16: Nested Loop with Break
```python
def problem16(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return (i, j)
    return None
```

**Question:** Best and Worst case?

<details>
<summary>Click to see answer</summary>

**Best Case:** O(1)
- First two elements sum to target
- Return immediately

**Worst Case:** O(n²)
- No pair found
- Check all pairs: n(n-1)/2 = O(n²)

**Space Complexity:** O(1)

</details>

---

### Problem 17: Recursive Binary Search
```python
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
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(log n)
- Halving search space each time

**Space Complexity:** O(log n)
- Recursion stack depth = log n
- Different from iterative version which is O(1) space!

</details>

---

### Problem 18: Three Nested Loops
```python
def problem18(n):
    for i in range(n):
        for j in range(n):
            for k in range(n):
                print(i, j, k)
```

**Question:** What is the time complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n³)
- Three nested loops
- n × n × n = n³

**Space Complexity:** O(1)

</details>

---

### Problem 19: Frequency Counter
```python
def count_frequency(arr):
    freq = {}
    for num in arr:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    return freq
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n)
- Loop through array once
- Dictionary operations are O(1) average

**Space Complexity:** O(n)
- Dictionary can have up to n unique elements
- Worst case: all elements unique

</details>

---

### Problem 20: Bubble Sort
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
```

**Question:** Best, Average, and Worst case?

<details>
<summary>Click to see answer</summary>

**Best Case:** O(n²)
- Even if sorted, still checks all pairs
- (Can be optimized to O(n) with flag)

**Average Case:** O(n²)

**Worst Case:** O(n²)
- Reverse sorted array
- Maximum swaps

**Space Complexity:** O(1)
- In-place sorting

</details>

---

## Challenge Problems 🔥

### Challenge 1: Mystery Function
```python
def mystery(n):
    if n <= 1:
        return
    
    for i in range(n):
        print(i)
    
    mystery(n // 2)
    mystery(n // 2)
```

**Question:** What is the time complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n)
- At each level: n + n/2 + n/2 = 2n work
- But only log n levels (halving each time)
- Total: n + n + n + ... (log n times) = O(n log n)

Wait, let me recalculate:
- Level 0: n work
- Level 1: 2 × (n/2) = n work
- Level 2: 4 × (n/4) = n work
- ...
- Total levels: log n
- Total work: n × log n = O(n log n)

**Space Complexity:** O(log n)
- Recursion depth = log n

</details>

---

### Challenge 2: Palindrome Check
```python
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
```

**Question:** What is the time and space complexity?

<details>
<summary>Click to see answer</summary>

**Time Complexity:** O(n)
- Check at most n/2 pairs
- O(n/2) = O(n)

**Space Complexity:** O(1)
- Only two variables

</details>

---

## Summary Tips

### Quick Recognition Guide:

| Pattern | Complexity |
|---------|------------|
| No loops | O(1) |
| One loop | O(n) |
| Two nested loops | O(n²) |
| Three nested loops | O(n³) |
| Halving/Doubling | O(log n) |
| Loop + Halving | O(n log n) |
| Two branches recursion | O(2ⁿ) |

### Space Complexity Tips:

| Pattern | Space |
|---------|-------|
| Few variables | O(1) |
| Array of size n | O(n) |
| 2D array | O(n²) |
| Recursion depth n | O(n) |
| Recursion depth log n | O(log n) |

---

**Practice makes perfect! Har problem ko khud solve karo pehle! 💪**

---

### Next Advanced Topics in this Module:
- [08_Recurrence_Relations_&_Master_Theorem.md](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/02_Time&Space_Complexity/08_Recurrence_Relations_&_Master_Theorem.md) ⚡
- [09_Linear_Recurrences_&_Fibonacci.md](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/02_Time&Space_Complexity/09_Linear_Recurrences_&_Fibonacci.md) 🔢
- [10_Recursion_Space_&_NP_Completeness.md](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/02_Time&Space_Complexity/10_Recursion_Space_&_NP_Completeness.md) 🌐

