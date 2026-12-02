# What is Complexity? (कॉम्प्लेक्सिटी क्या है?)

## Introduction

When we solve a problem with code, getting the right output is only half the job. In technical interviews and real-world systems, **how fast** your code runs and **how much memory** it uses as the input grows matters just as much.

**Simple meaning:** Complexity measures how an algorithm's **time** and **memory** requirements grow when the input size `n` increases.

---

## Why Not Just Measure Execution Time in Seconds?

Suppose you run the same Python function on two machines:
- **Laptop A** (fast CPU, empty RAM): takes `0.02 seconds`
- **Laptop B** (older CPU, heavy background tasks): takes `0.15 seconds`

Wall-clock time depends on:
1. CPU speed & architecture
2. Programming language (C++ vs Python)
3. Compiler/interpreter optimizations
4. Background OS processes

So instead of measuring **seconds**, we count **how many basic operations** (comparisons, assignments, arithmetic steps) an algorithm performs as a function of input size `n`.

---

## Real-World Analogy

Imagine finding a friend's name in a **1,000-page phonebook**:

- **Method 1 (Linear Search):** Check page 1, page 2, page 3... one by one.
  - 1,000 pages → up to **1,000 checks**
  - 1,000,000 pages → up to **1,000,000 checks**
- **Method 2 (Binary Search):** Open the middle page, see if the name is before or after, and cut the search space in half each time.
  - 1,000 pages → at most **10 checks**
  - 1,000,000 pages → at most **20 checks**

Even if someone flips pages 10× faster in Method 1, Method 2 wins effortlessly as the book gets larger. That **growth rate** is what complexity captures.

---

## Two Types of Complexity

### 1. Time Complexity (समय जटिलता) ⏱️
Measures **how the number of operations grows** with input size `n`.

```python
# Approach A: Loop — operations grow linearly with n
def sum_loop(n):
    total = 0
    for i in range(1, n + 1):   # runs n times
        total += i
    return total

# Approach B: Formula — always a fixed number of operations
def sum_formula(n):
    return n * (n + 1) // 2     # runs 1 time regardless of n
```

- If `n = 10`: `sum_loop` takes ~10 steps, `sum_formula` takes 1 step.
- If `n = 10^8`: `sum_loop` takes ~100,000,000 steps, `sum_formula` **still takes 1 step**.

---

### 2. Space Complexity (मेमोरी जटिलता) 💾
Measures **how much extra memory** an algorithm needs as input size `n` grows (including variables, data structures, and the recursion call stack).

```python
# O(1) extra space — only uses a few variables
def double_sum(arr):
    total = 0
    for x in arr:
        total += 2 * x
    return total

# O(n) extra space — creates a new list of size n
def double_list(arr):
    result = []
    for x in arr:
        result.append(2 * x)
    return result
```

---

## Input Size `n` and Growth Rate

| Complexity | Name | `n = 10` | `n = 1,000` | `n = 1,000,000` | Example |
|---|---|---|---|---|---|
| $O(1)$ | Constant | 1 | 1 | 1 | Array index lookup `arr[i]` |
| $O(\log n)$ | Logarithmic | ~3 | ~10 | ~20 | Binary Search |
| $O(n)$ | Linear | 10 | 1,000 | 1,000,000 | Single loop / Linear Search |
| $O(n \log n)$ | Linearithmic | ~33 | ~10,000 | ~20,000,000 | Merge Sort / `list.sort()` |
| $O(n^2)$ | Quadratic | 100 | 1,000,000 | $10^{12}$ (Too slow!) | Nested loops (Bubble Sort) |
| $O(2^n)$ | Exponential | 1,024 | $\approx 10^{301}$ | — | Naive recursive subsets |

> **Rule of Thumb for Interviews (1-second limit ≈ $10^7$–$10^8$ operations in Python):**
> - `n ≤ 20` → $O(2^n)$ or $O(n!)$ is usually fine
> - `n ≤ 1,000` → $O(n^2)$ is acceptable
> - `n ≤ 10^5` → Aim for $O(n \log n)$ or $O(n)$
> - `n ≥ 10^7` → You likely need $O(\log n)$ or $O(1)$

---

## Key Takeaways

1. **Complexity is about growth rate**, not exact execution time in seconds.
2. **Time Complexity** counts how operations scale with `n`; **Space Complexity** counts how extra memory scales with `n`.
3. Constants and lower-order terms become negligible when `n` is large (covered next in Asymptotic Notations).
4. Always check input constraints first—they hint at the expected complexity!

---

## Next Steps

- Continue to [Asymptotic Notations](02_Asymptotic_Notations.md) to learn Big O, Big Omega ($\Omega$), and Big Theta ($\Theta$).
- Jump ahead to [Space Complexity](06_Space_Complexity.md) for auxiliary space vs. input space and recursion stack analysis.
