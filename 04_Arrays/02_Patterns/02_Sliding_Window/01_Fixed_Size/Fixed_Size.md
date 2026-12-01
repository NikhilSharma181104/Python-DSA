# Fixed-Size Sliding Window

A comprehensive, beginner-friendly guide to solving fixed-size sliding window problems.

---

## 1. What is a Fixed-Size Sliding Window?

Imagine looking at a long train through a stationary camera frame that can only capture exactly **$k$ wagons** at any given moment. As the train moves forward:
- One new wagon enters the frame from the **right**.
- One old wagon leaves the frame from the **left**.
- The number of wagons in view **always stays exactly $k$**.

```text
Initial Window (first k=3 elements):
[ 2   1   5 ]  1   3   2
  ▲       ▲
left    right      Window Sum = 2 + 1 + 5 = 8

Slide 1 Step Right:
  2 [ 1   5   1 ]  3   2
      ▲       ▲
    left    right      Window Sum = 8 - (2) + (1) = 7
                                       ▲       ▲
                                    leftout  incoming
```

### Why Do We Need It? (Brute Force vs. Sliding Window)

If an array has size $n$ and window size is $k$:
- **Brute Force:** Recalculate the sum of all $k$ elements from scratch for every possible starting position.
  - Number of windows = $n - k + 1$
  - Time per window = $O(k)$
  - Total Time = **$O(n \cdot k)$** ❌
- **Sliding Window:** Reuse the previous window's sum! Only add the new incoming element and subtract the outgoing element.
  - Work per slide = $O(1)$
  - Total Time = **$O(n)$** ✅

---

## 2. The Universal Golden Rule

Whenever a window slides by 1 position to the right:

$$\text{New Window Sum} = \text{Old Window Sum} + \text{nums}[i] - \text{nums}[i - k]$$

Where:
- `nums[i]` is the **incoming element** entering the right side of the window.
- `nums[i - k]` is the **outgoing element** falling off the left side of the window.

---

## 3. The Standard Python Template

```python
def fixed_sliding_window(nums, k):
    n = len(nums)
    if n < k:
        return 0  # Edge case: array smaller than window size

    # Step 1: Compute the result for the very first window of size k
    window_sum = sum(nums[:k])
    best_result = window_sum  # or whatever condition is tracked

    # Step 2: Slide the window from index k to the end of the array
    for i in range(k, n):
        # Add incoming element (nums[i]) and remove outgoing element (nums[i - k])
        window_sum += nums[i] - nums[i - k]
        
        # Update your answer with the new window
        best_result = max(best_result, window_sum)

    return best_result
```

---

## 4. Problems in This Folder

This folder contains two classic fixed-size sliding window problems:

1. **[01_maximum_average_subarray.py](./01_maximum_average_subarray.py)** — *LeetCode 643 (Easy)*
2. **[02_subarray_avg_gte_threshold.py](./02_subarray_avg_gte_threshold.py)** — *LeetCode 1343 (Medium)*

---

### Problem 1: Maximum Average Subarray I (LeetCode 643)

#### Problem Statement
Given an array `nums` consisting of `n` integers and an integer `k`, find a contiguous subarray whose length is equal to `k` that has the maximum average value, and return this value.

#### Key Intuition
Since the length of the window $k$ is constant, maximizing the average:

$$\text{Average} = \frac{\text{Sum}}{k}$$

is mathematically identical to **maximizing the window sum**.
Instead of performing floating-point division on every single slide, maintain the maximum sum as an integer and divide by $k$ only once at the end!

#### Step-by-Step Execution Walkthrough
Let `nums = [1, 12, -5, -6, 50, 3]`, `k = 4`

```text
Step 0: Build initial window [0 .. 3]
Window: [1, 12, -5, -6]
Window Sum = 1 + 12 + (-5) + (-6) = 2
max_sum = 2

Step 1: Slide to index 4 (incoming = nums[4] = 50, outgoing = nums[4-4] = nums[0] = 1)
Window: [12, -5, -6, 50]
Window Sum = 2 + 50 - 1 = 51
max_sum = max(2, 51) = 51

Step 2: Slide to index 5 (incoming = nums[5] = 3, outgoing = nums[5-4] = nums[1] = 12)
Window: [-5, -6, 50, 3]
Window Sum = 51 + 3 - 12 = 42
max_sum = max(51, 42) = 51

Result = max_sum / k = 51 / 4 = 12.75
```

#### Complexity
- **Time Complexity:** $O(n)$ — We touch each element at most twice (once entering, once leaving).
- **Space Complexity:** $O(1)$ — Only a couple of integer variables are used.

---

### Problem 2: Number of Sub-arrays of Size K and Average >= Threshold (LeetCode 1343)

#### Problem Statement
Given an array of integers `arr` and two integers `k` and `threshold`, return the number of sub-arrays of size `k` and average greater than or equal to `threshold`.

#### Key Intuition
The condition is:

$$\frac{\text{window\_sum}}{k} \ge \text{threshold} \iff \text{window\_sum} \ge k \times \text{threshold}$$

> **Pro Tip:** Multiplying $k \times \text{threshold}$ upfront converts the condition into an integer comparison, avoiding potential floating-point rounding issues and shaving off unnecessary division operations.

#### Step-by-Step Execution Walkthrough
Let `arr = [2, 2, 2, 2, 5, 5, 5, 8]`, `k = 3`, `threshold = 4`
Target Sum $= k \times \text{threshold} = 3 \times 4 = 12$

```text
Step 0: First window [2, 2, 2] (indices 0..2)
Sum = 6. Is 6 >= 12? No. Count = 0

Step 1: Slide to index 3 (in: arr[3]=2, out: arr[0]=2)
Sum = 6 + 2 - 2 = 6. Is 6 >= 12? No. Count = 0

Step 2: Slide to index 4 (in: arr[4]=5, out: arr[1]=2)
Sum = 6 + 5 - 2 = 9. Is 9 >= 12? No. Count = 0

Step 3: Slide to index 5 (in: arr[5]=5, out: arr[2]=2)
Sum = 9 + 5 - 2 = 12. Is 12 >= 12? Yes! Count = 1 (Subarray: [2, 5, 5])

Step 4: Slide to index 6 (in: arr[6]=5, out: arr[3]=2)
Sum = 12 + 5 - 2 = 15. Is 15 >= 12? Yes! Count = 2 (Subarray: [5, 5, 5])

Step 5: Slide to index 7 (in: arr[7]=8, out: arr[4]=5)
Sum = 15 + 8 - 5 = 18. Is 18 >= 12? Yes! Count = 3 (Subarray: [5, 5, 8])

Total Count = 3
```

#### Complexity
- **Time Complexity:** $O(n)$ — Single pass over `arr`.
- **Space Complexity:** $O(1)$ — Only counter and sum variables.

---

## 5. Summary & Key Takeaways

| Feature | Fixed-Size Window |
| :--- | :--- |
| **Window Length** | Constant $k$ |
| **Number of Pointers** | Often 1 running index $i$ with implicit left pointer at $i - k + 1$ |
| **State Update** | Add right element (`+ nums[i]`), remove left element (`- nums[i - k]`) |
| **Time Complexity** | $O(n)$ |
| **Auxiliary Space** | $O(1)$ |
| **Typical Problem Signals** | *"of length k"*, *"subarray of size k"*, *"consecutive k elements"* |
