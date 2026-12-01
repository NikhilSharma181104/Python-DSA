# The Complete Guide to the Sliding Window Pattern

A definitive, beginner-to-advanced guide explaining **how the sliding window pattern works**, **how to spot it in problems**, and **which exact pattern variation to apply**.

---

## 1. What is the Sliding Window Pattern?

The **Sliding Window** technique is an algorithmic pattern designed for arrays and strings. It transforms inefficient brute-force algorithms that check every possible subarray into single-pass linear time solutions:

$$\text{Brute Force: } O(n^2) \text{ or } O(n \cdot k) \implies \text{Sliding Window: } \mathbf{O(n)}$$

### The Core Problem: Wasteful Recomputation
In brute force, you compute the result for every subarray from scratch:

```text
Window 1:  [ 2   1   5 ] 1   3   2   -> Sum = 2 + 1 + 5 = 8  (3 additions)
Window 2:    2 [ 1   5   1 ] 3   2   -> Sum = 1 + 5 + 1 = 7  (3 additions)
Window 3:    2   1 [ 5   1   3 ] 2   -> Sum = 5 + 1 + 3 = 9  (3 additions)
```
Notice that **Window 1** and **Window 2** share `[1, 5]`. Brute force throws away `1 + 5 = 6` and recalculates it!

### The Sliding Window Solution: Reusing State
Instead of recalculating the shared elements, treat the subarray like a **window with physical boundaries**:

```text
Current Window: [ 2   1   5 ] 1   3   2     (Sum = 8)
                  -           +
               (leaves)    (enters)

Next Window:      2 [ 1   5   1 ] 3   2     (New Sum = 8 - 2 + 1 = 7)
```
By adding the single incoming element on the right and subtracting the single outgoing element on the left, each slide takes **$O(1)$ constant time** regardless of the window length!

---

## 2. How to Identify a Sliding Window Problem

Before writing code, verify that the problem meets these conditions:

### 1. Mandatory Signal: "Contiguous" Sequence
The problem must ask about a contiguous subarray or substring:
- ✅ *Valid:* Subarray, substring, contiguous segment, consecutive elements.
- ❌ *Invalid:* Subsequence or subset (elements can be skipped $\to$ Greedy, DP, or Backtracking).

### 2. Common Problem Triggers
Look for phrases like:
- *"Find the maximum / minimum sum of a subarray of size $k$"*
- *"Find the longest / shortest substring that satisfies condition X"*
- *"Find the number of subarrays with at most $k$ distinct elements"*
- *"Find if array contains an anagram / permutation of string $S$"*

### 3. When Sliding Window FAILS (Red Flags)
- **Negative numbers with dynamic sum constraints:** If an array has negative numbers, adding an element does not always increase the sum, and dropping an element does not always decrease it. (Standard two pointers breaks; you need **Prefix Sum + Monotonic Deque** or **Hash Maps**).
- **Non-contiguous requirements:** Subsequences, combinations, subsets.
- **Tree or Graph traversal:** Unless flattened into an Euler tour or array.

---

## 3. Decision Framework: Which Pattern to Apply?

![Sliding Window Pattern Selection Guide](./assets/sliding_window_pattern_selection_guide.jpg)

---

## 4. Deep-Dive: The 4 Core Sliding Window Patterns

---

### Pattern 1: Fixed-Size Sliding Window
* **Window Size:** Constant $k$ (never grows or shrinks).
* **Pointer Movement:** Both pointers shift together by 1 at each step.
* **Core Rule:** $\text{new\_state} = \text{old\_state} + \text{nums}[i] - \text{nums}[i - k]$

#### Working Mechanics:
1. Compute the state for the first window of size $k$ (`nums[0 ... k-1]`).
2. Loop $i$ from $k$ to $n - 1$:
   - Add incoming: `nums[i]`
   - Remove outgoing: `nums[i - k]`
   - Update best answer.

#### Python Template:
```python
def fixed_window(nums, k):
    # Phase 1: Build the initial window
    window_state = sum(nums[:k])
    best = window_state

    # Phase 2: Slide the window across the array
    for i in range(k, len(nums)):
        window_state += nums[i] - nums[i - k]  # Add incoming, drop outgoing
        best = max(best, window_state)

    return best
```
* **Folder Implementations:**
  - [01_maximum_average_subarray.py](./01_Fixed_Size/01_maximum_average_subarray.py) (LeetCode 643)
  - [02_subarray_avg_gte_threshold.py](./01_Fixed_Size/02_subarray_avg_gte_threshold.py) (LeetCode 1343)
* **Detailed Guide:** [Fixed_Size.md](./01_Fixed_Size/Fixed_Size.md)

---

### Pattern 2: Variable-Size — Finding Minimum Window
* **Goal:** Find the **shortest** subarray that satisfies a condition (e.g., `sum >= target`).
* **Strategy:** Expand to reach validity, then contract as much as possible while maintaining validity.

#### Working Mechanics:
1. Move `right` pointer forward, adding `nums[right]` to window state.
2. While the window condition is **valid**:
   - Record `min_len = min(min_len, right - left + 1)`
   - Remove `nums[left]` from state and increment `left` (shrink).

#### Python Template:
```python
def min_variable_window(nums, target):
    left = 0
    curr_sum = 0
    min_len = float('inf')

    for right in range(len(nums)):
        curr_sum += nums[right]  # Expand right

        while curr_sum >= target:  # Valid window! Contract to find minimum
            min_len = min(min_len, right - left + 1)
            curr_sum -= nums[left]  # Shrink left
            left += 1

    return min_len if min_len != float('inf') else 0
```
* **Folder Implementation:**
  - [01_minimum_size_subarray_sum.py](./02_Variable_Size/01_Expand_Shrink/01_minimum_size_subarray_sum.py) (LeetCode 209)
* **Detailed Guide:** [Expand_Shrink.md](./02_Variable_Size/01_Expand_Shrink/Expand_Shrink.md)

---

### Pattern 3: Variable-Size — Finding Maximum Window
* **Goal:** Find the **longest** subarray that satisfies a constraint (e.g., at most $k$ zeros, at most $k$ distinct characters).
* **Strategy:** Greedily expand `right`. The moment the condition is violated, shrink `left` until the window is valid again.

#### Working Mechanics:
1. Move `right` pointer forward and update state.
2. If state violates constraint (`while state_is_invalid`):
   - Remove `nums[left]` from state and increment `left`.
3. Record `max_len = max(max_len, right - left + 1)`.

#### Python Template:
```python
def max_variable_window(nums, k):
    left = 0
    zeros = 0
    max_len = 0

    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1

        while zeros > k:  # Invalid window! Shrink until valid again
            if nums[left] == 0:
                zeros -= 1
            left += 1

        max_len = max(max_len, right - left + 1)  # Window is valid here

    return max_len
```
* **Folder Implementation:**
  - [02_longest_subarray_ones.py](./02_Variable_Size/01_Expand_Shrink/02_longest_subarray_ones.py) (LeetCode 1004)
* **Detailed Guide:** [Expand_Shrink.md](./02_Variable_Size/01_Expand_Shrink/Expand_Shrink.md)

---

### Pattern 4: Advanced Monotonic Window (Deques & Negative Sums)
* **Goal:** Handle problems where simple two pointers fail:
  1. Need to know the **maximum or minimum value** inside a sliding window in $O(1)$ time.
  2. Need the **shortest subarray with sum $\ge k$** when elements can be **negative**.
* **Data Structure:** `collections.deque` (Double-ended queue storing indices).

#### Working Mechanics:
- **Domination Principle:** When a new element arrives, any older element in the deque that is worse (smaller for max-window, or larger prefix for min-subarray) is evicted from the back: `dq.pop()`.
- **Expiry:** Elements whose indices fall out of the sliding window are evicted from the front: `dq.popleft()`.

#### Python Template (Sliding Window Maximum):
```python
from collections import deque

def sliding_window_max(nums, k):
    dq = deque()  # Stores indices, values are decreasing
    result = []

    for i in range(len(nums)):
        # 1. Remove expired indices from front
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # 2. Maintain decreasing order: evict smaller elements from back
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        dq.append(i)

        # 3. Front of deque is always the maximum of current window
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result
```
* **Folder Implementations:**
  - [01_sliding_window_maximum.py](./02_Variable_Size/02_Monotonic_Window/01_sliding_window_maximum.py) (LeetCode 239)
  - [02_shortest_subarray_sum_k.py](./02_Variable_Size/02_Monotonic_Window/02_shortest_subarray_sum_k.py) (LeetCode 862)
* **Detailed Guide:** [Monotonic_Window.md](./02_Variable_Size/02_Monotonic_Window/Monotonic_Window.md)

---

## 5. Master Comparison Table

| Pattern | Window Size | Condition Loop | Aux Space | Typical Problems |
| :--- | :--- | :--- | :---: | :--- |
| **Fixed Size** | Constant $k$ | No inner loop (single slide) | $O(1)$ | Max Average Subarray (LC 643), Threshold (LC 1343) |
| **Variable Min** | Stretches & Shrinks | `while valid:` shrink `left` | $O(1)$ | Min Size Subarray Sum (LC 209), Min Window Substring (LC 76) |
| **Variable Max** | Stretches & Shrinks | `while invalid:` shrink `left` | $O(1)$ | Max Consecutive Ones III (LC 1004), Longest Substring Without Repeating Chars (LC 3) |
| **Monotonic Window** | Fixed $k$ or Variable | Deque back-prune & front-evict | $O(k)$ or $O(n)$ | Sliding Window Maximum (LC 239), Shortest Subarray Sum $\ge K$ with negatives (LC 862) |
