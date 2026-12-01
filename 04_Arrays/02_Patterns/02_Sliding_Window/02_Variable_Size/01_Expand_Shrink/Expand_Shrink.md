# Variable-Size Sliding Window: Expand & Shrink

A complete, intuitive guide to the classic two-pointer sliding window pattern where the window size dynamically expands and shrinks.

---

## 1. What is an "Expand & Shrink" Window?

Unlike fixed-size windows where the window size $k$ is given to you, here the **window size changes dynamically**. 

Think of it like an **inchworm (caterpillar)** crawling forward:
1. **The Head (Right Pointer) Stretches Forward:** You expand the window by moving `right` to include new elements and absorb more data.
2. **The Tail (Left Pointer) Catches Up:** When a condition is met (or broken), you shrink the window by moving `left` forward to discard old elements.

```text
       [  Head expands right ->  ]
Array: [ 2   3   1   2   4   3 ]
         ▲               ▲
        left           right
       [ ->  Tail shrinks right  ]
```

### Why Does This Run in $O(n)$ Time? (Amortized Analysis)
At first glance, seeing a `while` loop inside a `for` loop looks like $O(n^2)$.
However, observe the pointers:
- `right` starts at `0` and moves forward at most $n$ times.
- `left` starts at `0` and moves forward at most $n$ times.
- **Each element is added to the window at most once and removed from the window at most once.**
- Total operations across the entire algorithm $\le 2n \implies \mathbf{O(n)}$ time!

---

## 2. The Two Core Paradigms

![Minimum vs Maximum Sliding Window](../../assets/minimum_vs_maximum_sliding_window.jpg)

### Paradigm A: Finding the MINIMUM Window (Shrink While Valid)
1. Keep moving `right` to make the window **valid** (e.g., `curr_sum >= target`).
2. Once valid, update `min_len = min(min_len, right - left + 1)`.
3. Shrink from `left` using a `while` loop to see if we can find an even smaller valid window.

### Paradigm B: Finding the MAXIMUM Window (Shrink While Invalid)
1. Keep moving `right` and updating state (e.g., counting zeros).
2. If the window becomes **invalid** (e.g., `zeros > k`), shrink from `left` using a `while` loop until it becomes valid again.
3. Once valid, update `max_len = max(max_len, right - left + 1)`.

---

## 3. Reusable Python Templates

### Template 1: Minimum Window Size
```python
def min_window_template(nums, target):
    left = 0
    curr_state = 0
    min_len = float('inf')

    for right in range(len(nums)):
        curr_state += nums[right]  # 1. Expand right

        while condition_met(curr_state):  # 2. Valid! Try to minimize
            min_len = min(min_len, right - left + 1)
            curr_state -= nums[left]      # 3. Shrink left
            left += 1

    return min_len if min_len != float('inf') else 0
```

### Template 2: Maximum Window Size
```python
def max_window_template(nums, k):
    left = 0
    curr_state = 0
    max_len = 0

    for right in range(len(nums)):
        curr_state += nums[right]  # 1. Expand right

        while not condition_met(curr_state):  # 2. Invalid! Shrink until valid
            curr_state -= nums[left]          # 3. Shrink left
            left += 1

        # 4. Now valid, update maximum
        max_len = max(max_len, right - left + 1)

    return max_len
```

---

## 4. Problems in This Folder

This folder contains two foundational problems:

1. **[01_minimum_size_subarray_sum.py](./01_minimum_size_subarray_sum.py)** — *LeetCode 209 (Medium)*
2. **[02_longest_subarray_ones.py](./02_longest_subarray_ones.py)** — *LeetCode 1004 (Medium)*

---

### Problem 1: Minimum Size Subarray Sum (LeetCode 209)

#### Problem Statement
Given an array of positive integers `nums` and a positive integer `target`, return the minimal length of a contiguous subarray whose sum is greater than or equal to `target`. If there is no such subarray, return `0`.

#### Step-by-Step Execution Walkthrough
Let `target = 7`, `nums = [2, 3, 1, 2, 4, 3]`

```text
right=0: add nums[0]=2 -> sum=2 (< 7)
right=1: add nums[1]=3 -> sum=5 (< 7)
right=2: add nums[2]=1 -> sum=6 (< 7)
right=3: add nums[3]=2 -> sum=8 (>= 7)  -> VALID!
   Window: [2, 3, 1, 2], len = 4. min_len = 4
   Shrink left=0 (subtract 2): sum=6 (< 7), left becomes 1

right=4: add nums[4]=4 -> sum=10 (>= 7) -> VALID!
   Window: [3, 1, 2, 4], len = 4. min_len = 4
   Shrink left=1 (subtract 3): sum=7 (>= 7) -> Still VALID!
   Window: [1, 2, 4], len = 3. min_len = min(4, 3) = 3
   Shrink left=2 (subtract 1): sum=6 (< 7), left becomes 3

right=5: add nums[5]=3 -> sum=9 (>= 7)  -> VALID!
   Window: [2, 4, 3], len = 3. min_len = 3
   Shrink left=3 (subtract 2): sum=7 (>= 7) -> Still VALID!
   Window: [4, 3], len = 2. min_len = min(3, 2) = 2
   Shrink left=4 (subtract 4): sum=3 (< 7), left becomes 5

Final Answer: min_len = 2 (Subarray [4, 3])
```

#### Why All Three Approaches Matter:
- **Brute Force:** Try every $(i, j)$ pair $\implies O(n^2)$ time, $O(1)$ space.
- **Prefix Sum + Binary Search:** Works because all numbers are positive, so prefix sums are strictly increasing $\implies O(n \log n)$ time, $O(n)$ space.
- **Sliding Window:** Optimal two pointers $\implies \mathbf{O(n)}$ time, $\mathbf{O(1)}$ space.

---

### Problem 2: Max Consecutive Ones III (LeetCode 1004)

#### Problem Statement
Given a binary array `nums` and an integer `k`, return the maximum number of consecutive `1`s in the array if you can flip at most `k` `0`s.

#### Key Intuition: Reframing the Problem
Instead of actually "flipping" bits, rephrase the problem:

> *"Find the longest subarray that contains **at most $k$ zeros**."*

Whenever the number of zeros inside our window exceeds $k$, the window is **invalid**. We shrink `left` until the count of zeros drops back down to $\le k$.

#### Step-by-Step Execution Walkthrough
Let `nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]`, `k = 2`

```text
right=0..2: nums[right]=1 -> zeros=0, window [1, 1, 1], max_len=3
right=3:    nums[3]=0     -> zeros=1 (<= 2), window [1, 1, 1, 0], max_len=4
right=4:    nums[4]=0     -> zeros=2 (<= 2), window [1, 1, 1, 0, 0], max_len=5
right=5:    nums[5]=0     -> zeros=3 (> 2)  -> INVALID!
            Shrink left:
            left=0: nums[0]=1, left->1
            left=1: nums[1]=1, left->2
            left=2: nums[2]=1, left->3
            left=3: nums[3]=0, zeros becomes 2, left->4 -> VALID AGAIN!
            Window is now indices [4..5]: [0, 0], len = 2

right=6..9: add 1s        -> zeros stays 2, window grows from [0, 0] to [0, 0, 1, 1, 1, 1]
            Window length = 6. max_len = max(5, 6) = 6!

right=10:   nums[10]=0    -> zeros=3 (> 2)  -> INVALID!
            Shrink left until zeros <= 2.

Final Answer: max_len = 6
```

---

## 5. Summary & Decision Table

| Requirement | Approach | Loop Structure |
| :--- | :--- | :--- |
| **Shortest / Minimum Subarray** | Expand to satisfy condition, then **shrink while valid** | `while condition_is_valid:` shrink left |
| **Longest / Maximum Subarray** | Expand freely, **shrink while invalid** | `while condition_is_broken:` shrink left |
| **Time Complexity** | $O(n)$ amortized | Both `left` and `right` traverse array at most once |
| **Space Complexity** | $O(1)$ | No extra arrays or data structures required |
