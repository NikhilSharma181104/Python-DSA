# Asymptotic Notations (एसिम्प्टोटिक नोटेशन्स)

## Introduction

Asymptotic notations are mathematical tools to describe the behavior of algorithms as input size grows.

**Simple meaning:** Jab input bahut bada ho jaye, tab algorithm ka performance kya hoga?

Think of it like describing a car's speed:

- **Maximum speed** (can't go faster than this) → Big O
- **Minimum speed** (won't go slower than this) → Big Omega
- **Exact speed** (always this speed) → Big Theta
- **Strictly less than** → Little o
- **Strictly more than** → Little omega

---

## The 5 Asymptotic Notations

### 1. Big O (O) - Upper Bound 📈

**"Algorithm itne se ZYADA time NAHI lega"**

Big O gives the **maximum** time/space an algorithm will take.

#### Mathematical Definition:

```
f(n) = O(g(n)) if there exist constants c and n₀ such that:
f(n) ≤ c × g(n) for all n ≥ n₀
```

**Simple meaning:** f(n) grows NO FASTER than g(n)

#### Example:

```python
def example(n):
    for i in range(n):      # n iterations
        print(i)            # O(1) work

    for j in range(n):      # n iterations
        print(j)            # O(1) work

# Total work: 2n
# We say: O(n)
# Why? Because 2n ≤ c × n (where c = 3, for large n)
```

#### Visual Representation:

```
Time
  |     f(n)
  |    /
  |   /_____ c × g(n) (upper bound)
  | /
  |/________
      Input Size (n)

f(n) never crosses c × g(n)
```

#### Real-World Analogy:

Speed limit sign: "Maximum 60 km/h"

- You can go 30, 40, 50, or 60
- But NOT more than 60!

#### Common Usage:

- **Worst case analysis** (most common!)
- Guarantees algorithm won't be slower

#### Examples:

```python
# Example 1: O(1)
def get_first(arr):
    return arr[0]  # Always 1 operation
# O(1) - Constant time

# Example 2: O(n)
def print_all(arr):
    for item in arr:  # n operations
        print(item)
# O(n) - Linear time

# Example 3: O(n²)
def print_pairs(arr):
    for i in arr:
        for j in arr:
            print(i, j)
# O(n²) - Quadratic time
```

---

### 2. Big Omega (Ω) - Lower Bound 📉

**"Algorithm itne se KAM time NAHI lega"**

Big Omega gives the **minimum** time/space an algorithm will take.

#### Mathematical Definition:

```
f(n) = Ω(g(n)) if there exist constants c and n₀ such that:
f(n) ≥ c × g(n) for all n ≥ n₀
```

**Simple meaning:** f(n) grows AT LEAST as fast as g(n)

#### Example:

```python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Best case: Target at first position
# Time: Ω(1) - At least 1 comparison needed
```

#### Visual Representation:

```
Time
  |     f(n)
  |    /
  |   /
  | /_____ c × g(n) (lower bound)
  |/
  |________
      Input Size (n)

f(n) never goes below c × g(n)
```

#### Real-World Analogy:

Minimum wage: "At least ₹500 per day"

- You can earn ₹500, ₹600, ₹1000
- But NOT less than ₹500!

#### Common Usage:

- **Best case analysis**
- Shows minimum work required

#### Examples:

```python
# Example 1: Ω(n)
def find_max(arr):
    max_val = arr[0]
    for num in arr:  # Must check all elements
        if num > max_val:
            max_val = num
    return max_val
# Ω(n) - Must look at every element at least once

# Example 2: Ω(1)
def is_empty(arr):
    return len(arr) == 0
# Ω(1) - Always constant time

# Example 3: Ω(n log n)
def comparison_sort(arr):
    # Any comparison-based sorting
    pass
# Ω(n log n) - Proven lower bound for comparison sorts
```

---

### 3. Big Theta (Θ) - Tight Bound 🎯

**"Algorithm EXACTLY itna time lega"**

Big Theta gives **both upper and lower bounds** (tight bound).

#### Mathematical Definition:

```
f(n) = Θ(g(n)) if:
f(n) = O(g(n)) AND f(n) = Ω(g(n))

Or: c₁ × g(n) ≤ f(n) ≤ c₂ × g(n)
```

**Simple meaning:** f(n) grows EXACTLY like g(n)

#### Example:

```python
def print_array(arr):
    for item in arr:  # Always n iterations
        print(item)

# Best case: n iterations
# Worst case: n iterations
# Always: n iterations
# Therefore: Θ(n)
```

#### Visual Representation:

```
Time
  |     c₂ × g(n) (upper bound)
  |    /
  |   /_____ f(n) (sandwiched)
  | /_____ c₁ × g(n) (lower bound)
  |/
  |________
      Input Size (n)

f(n) is sandwiched between two bounds
```

#### Real-World Analogy:

Fixed salary: "Exactly ₹50,000 per month"

- Not more, not less
- Always exactly ₹50,000!

#### Common Usage:

- **Average case analysis**
- When best case = worst case
- Most accurate description

#### Examples:

```python
# Example 1: Θ(n)
def sum_array(arr):
    total = 0
    for num in arr:  # Always n iterations
        total += num
    return total
# Θ(n) - Always linear

# Example 2: Θ(n²)
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(i+1, n):
            # comparisons
            pass
# Θ(n²) - Always quadratic, even if sorted

# Example 3: Θ(n log n)
def merge_sort(arr):
    # Divide and conquer
    pass
# Θ(n log n) - Always, regardless of input
```

---

### 4. Little o (o) - Strict Upper Bound 📈

**"Algorithm g(n) se STRICTLY KAM time lega"**

Little o is like Big O, but **strictly less than** (not equal).

#### Mathematical Definition:

```
f(n) = o(g(n)) if:
lim (n→∞) f(n)/g(n) = 0
```

**Simple meaning:** f(n) grows STRICTLY SLOWER than g(n)

#### Difference from Big O:

- **Big O:** f(n) ≤ c × g(n) (can be equal)
- **Little o:** f(n) < g(n) (strictly less, never equal)

#### Example:

```python
# If f(n) = n
# Then:
# f(n) = O(n)   ✅ (can be equal)
# f(n) = o(n)   ❌ (can't be equal to itself)
# f(n) = o(n²)  ✅ (strictly less than n²)
# f(n) = o(n³)  ✅ (strictly less than n³)
```

#### Visual Representation:

```
Time
  |        g(n)
  |       /
  |      /
  |     /_____ f(n) (always below, never touches)
  |    /
  |   /
  |  /
  | /
  |/________
      Input Size (n)

f(n) is always strictly below g(n)
```

#### Real-World Analogy:

"Strictly less than 100"

- Can be 99, 50, 10
- But NOT 100!

#### Examples:

```python
# Example 1:
# n = o(n²)  ✅
# n grows slower than n²

# Example 2:
# n² = o(n²)  ❌
# Can't be equal to itself

# Example 3:
# log n = o(n)  ✅
# log n grows slower than n

# Example 4:
# n log n = o(n²)  ✅
# n log n grows slower than n²
```

#### Common Usage:

- Theoretical analysis
- Rarely used in practice
- Shows strict dominance

---

### 5. Little omega (ω) - Strict Lower Bound 📉

**"Algorithm g(n) se STRICTLY ZYADA time lega"**

Little omega is like Big Omega, but **strictly greater than** (not equal).

#### Mathematical Definition:

```
f(n) = ω(g(n)) if:
lim (n→∞) f(n)/g(n) = ∞
```

**Simple meaning:** f(n) grows STRICTLY FASTER than g(n)

#### Difference from Big Omega:

- **Big Omega:** f(n) ≥ c × g(n) (can be equal)
- **Little omega:** f(n) > g(n) (strictly greater, never equal)

#### Example:

```python
# If f(n) = n²
# Then:
# f(n) = Ω(n²)  ✅ (can be equal)
# f(n) = ω(n²)  ❌ (can't be equal to itself)
# f(n) = ω(n)   ✅ (strictly greater than n)
# f(n) = ω(log n) ✅ (strictly greater than log n)
```

#### Visual Representation:

```
Time
  |     f(n) (always above, never touches)
  |    /
  |   /
  |  /_____ g(n)
  | /
  |/
  |________
      Input Size (n)

f(n) is always strictly above g(n)
```

#### Real-World Analogy:

"Strictly more than ₹1000"

- Can be ₹1001, ₹2000, ₹10000
- But NOT ₹1000!

#### Examples:

```python
# Example 1:
# n² = ω(n)  ✅
# n² grows faster than n

# Example 2:
# n = ω(n)  ❌
# Can't be equal to itself

# Example 3:
# n = ω(log n)  ✅
# n grows faster than log n

# Example 4:
# 2ⁿ = ω(n³)  ✅
# Exponential grows faster than polynomial
```

#### Common Usage:

- Theoretical analysis
- Rarely used in practice
- Shows strict dominance

---

## Comparison Table

| Notation             | Meaning          | Analogy            | Usage         |
| -------------------- | ---------------- | ------------------ | ------------- |
| **O** (Big O)        | Upper bound (≤)  | Speed limit        | Worst case    |
| **Ω** (Omega)        | Lower bound (≥)  | Minimum wage       | Best case     |
| **Θ** (Theta)        | Tight bound (=)  | Fixed salary       | Average/Exact |
| **o** (Little o)     | Strict upper (<) | Strictly less than | Theoretical   |
| **ω** (Little omega) | Strict lower (>) | Strictly more than | Theoretical   |

---

## Relationships Between Notations

### Visual Hierarchy:

```
        O(g(n))
       /       \
    o(g(n))   Θ(g(n))
                 |
              Ω(g(n))
                 |
              ω(g(n))
```

### Key Relationships:

```python
# If f(n) = Θ(g(n)), then:
# f(n) = O(g(n))  ✅
# f(n) = Ω(g(n))  ✅

# If f(n) = o(g(n)), then:
# f(n) = O(g(n))  ✅
# f(n) ≠ Θ(g(n))  ❌

# If f(n) = ω(g(n)), then:
# f(n) = Ω(g(n))  ✅
# f(n) ≠ Θ(g(n))  ❌
```

---

## Practical Examples

### Example 1: Linear Search

```python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
```

**Analysis:**

- **Best case:** Ω(1) - Target at first position
- **Worst case:** O(n) - Target at end or not present
- **Average case:** Θ(n) - Expected n/2 comparisons
- **Also:** o(n²) - Grows slower than n²
- **Also:** ω(1) - Grows faster than constant

---

### Example 2: Binary Search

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

**Analysis:**

- **Best case:** Ω(1) - Target at middle
- **Worst case:** O(log n) - Target at end or not present
- **Average case:** Θ(log n) - Expected log n comparisons
- **Also:** o(n) - Grows slower than n
- **Also:** ω(1) - Grows faster than constant

---

### Example 3: Bubble Sort

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
```

**Analysis:**

- **Best case:** Ω(n²) - Even if sorted (without optimization)
- **Worst case:** O(n²) - Reverse sorted
- **Average case:** Θ(n²) - Random order
- **Also:** o(n³) - Grows slower than n³
- **Also:** ω(n) - Grows faster than n

---

### Example 4: Merge Sort

```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)
```

**Analysis:**

- **Best case:** Ω(n log n)
- **Worst case:** O(n log n)
- **Average case:** Θ(n log n)
- **Tight bound:** Θ(n log n) - Always same!
- **Also:** o(n²) - Grows slower than n²
- **Also:** ω(n) - Grows faster than n

---

## When to Use Which Notation?

### In Interviews:

- **Use Big O (O)** - Default choice, worst case
- Mention Omega (Ω) if best case is significantly different
- Use Theta (Θ) if all cases are same

### In Academic Papers:

- Use all notations for complete analysis
- Little o and little omega for theoretical bounds

### In Practice:

- Big O is 99% of the time sufficient
- Theta when you want to be precise

---

## Common Mistakes ❌

### Mistake 1: Confusing O with Θ

```python
# Wrong: "Merge sort is O(n²)"
# Technically true, but misleading!
# Correct: "Merge sort is Θ(n log n)"
```

### Mistake 2: Using = instead of ∈

```python
# Technically wrong: f(n) = O(n)
# Correct: f(n) ∈ O(n) or f(n) is O(n)
# But everyone uses = in practice!
```

### Mistake 3: Thinking O means exact

```python
# If f(n) = n
# Then f(n) = O(n)   ✅
# And f(n) = O(n²)   ✅ (also true!)
# And f(n) = O(n³)   ✅ (also true!)
# But we use the tightest bound: O(n)
```

---

## Growth Rate Comparison

From slowest to fastest:

```
O(1) < O(log log n) < O(log n) < O(√n) < O(n) < O(n log n)
< O(n²) < O(n³) < O(2ⁿ) < O(n!) < O(nⁿ)
```

### With Little o:

```
1 = o(log n)
log n = o(n)
n = o(n log n)
n log n = o(n²)
n² = o(n³)
n³ = o(2ⁿ)
2ⁿ = o(n!)
```

---

## Summary

### Quick Reference:

| Notation     | Symbol | Meaning           | Interview Usage       |
| ------------ | ------ | ----------------- | --------------------- |
| Big O        | O      | ≤ (at most)       | ⭐⭐⭐⭐⭐ Always use |
| Big Omega    | Ω      | ≥ (at least)      | ⭐⭐⭐ Sometimes      |
| Big Theta    | Θ      | = (exactly)       | ⭐⭐⭐⭐ When precise |
| Little o     | o      | < (strictly less) | ⭐ Rarely             |
| Little omega | ω      | > (strictly more) | ⭐ Rarely             |

### Remember:

- **Big O** - Most important, use by default
- **Big Omega** - Mention if best case matters
- **Big Theta** - Use when all cases are same
- **Little o/ω** - Mostly theoretical

**Pro Tip:** In interviews, Big O is enough 99% of the time! 🎯

---

_Previous: Big O Notation_
_Next: Best, Average, and Worst Case Analysis_
