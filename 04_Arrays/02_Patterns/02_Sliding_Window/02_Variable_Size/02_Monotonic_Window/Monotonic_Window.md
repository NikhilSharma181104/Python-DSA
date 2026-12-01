# Monotonic Window: Monotonic Deque & Queue Patterns

A detailed, intuitive guide to mastering advanced sliding window problems using **Monotonic Deques**.

---

## 1. Why Do Standard Two Pointers Fail?

Standard two-pointer sliding window relies on **monotonicity**:
- Growing the window (moving `right`) always increases a value or drives towards a goal.
- Shrinking the window (moving `left`) always decreases a value.

However, two major scenarios break this simple behavior:

### Scenario A: Finding the Extrema (Maximum or Minimum) in a Sliding Window
- Suppose your current maximum leaves the window as it slides.
- **Who is the next maximum?**
- A standard variable window doesn't know without rescanning all $k$ elements ($O(k)$ time) or querying a heap ($O(\log k)$ time).

### Scenario B: Negative Numbers in Array Subarrays
- If an array contains negative numbers, expanding `right` might **decrease** the subarray sum.
- Shrinking `left` might **increase** the subarray sum.
- The two-pointer guarantee is broken!

---

## 2. The Solution: The Monotonic Deque (`collections.deque`)

A **Deque (Double-Ended Queue)** allows $O(1)$ insertions and removals from **both the front and the back**.

A **Monotonic Deque** is a deque whose elements are kept strictly sorted (either monotonically decreasing or monotonically increasing) by discarding elements that can no longer possibly be optimal.

```text
Monotonic Decreasing Deque (for Window Maximum):
Front (Oldest & Largest) ──> [ 10,  7,  4,  1 ] <── Back (Youngest & Smallest)
                               ▲
                 Always the maximum element!
```

### The "Domination" Principle (Why It Works)
> *"If an incoming element `nums[i]` is both **newer** (will stay in the window longer) and **greater** than older elements in the deque, those older elements are completely useless. They can never be the maximum again. Drop them from the back!"*

---

## 3. The Two Operations on a Monotonic Deque

1. **Pop from Back (Maintain Order):** Before adding `nums[i]`, remove any elements from the back of the deque that are dominated by `nums[i]`.
2. **Pop from Front (Evict Expired Elements):** Remove elements from the front if their index has fallen outside the current window boundary (`dq[0] < i - k + 1`).

---

## 4. Problems in This Folder

This folder contains two classic hard-tier problems:

1. **[01_sliding_window_maximum.py](./01_sliding_window_maximum.py)** — *LeetCode 239 (Hard)*
2. **[02_shortest_subarray_sum_k.py](./02_shortest_subarray_sum_k.py)** — *LeetCode 862 (Hard)*

---

### Problem 1: Sliding Window Maximum (LeetCode 239)

#### Problem Statement
Given an array of integers `nums` and a sliding window of size `k` moving from left to right, return the max value in each sliding window.

#### Step-by-Step Execution Walkthrough
Let `nums = [1, 3, -1, -3, 5, 3, 6, 7]`, `k = 3`
*(We store indices in the deque, shown below with their corresponding values)*

```text
i=0 (val=1):
  Deque empty. Add index 0.
  Deque (indices): [0] (vals: [1])

i=1 (val=3):
  nums[1]=3 is greater than nums[0]=1. Pop 0 from back!
  Add index 1.
  Deque: [1] (vals: [3])

i=2 (val=-1):
  nums[2]=-1 is smaller than 3. Add index 2.
  Deque: [1, 2] (vals: [3, -1])
  First full window reached! Window max = nums[dq[0]] = nums[1] = 3.
  Output: [3]

i=3 (val=-3):
  Expired check: dq[0]=1 >= 3 - 3 + 1 = 1 (valid).
  nums[3]=-3 is smaller than -1. Add index 3.
  Deque: [1, 2, 3] (vals: [3, -1, -3])
  Window max = nums[dq[0]] = nums[1] = 3.
  Output: [3, 3]

i=4 (val=5):
  Expired check: dq[0]=1 < 4 - 3 + 1 = 2. Index 1 expired! Pop front!
  Now compare from back: 5 dominates -3 (pop 3), dominates -1 (pop 2).
  Add index 4.
  Deque: [4] (vals: [5])
  Window max = nums[4] = 5.
  Output: [3, 3, 5]

i=5 (val=3):
  nums[5]=3 < 5. Add index 5.
  Deque: [4, 5] (vals: [5, 3])
  Window max = nums[4] = 5.
  Output: [3, 3, 5, 5]

i=6 (val=6):
  nums[6]=6 dominates 3 (pop 5) and dominates 5 (pop 4).
  Add index 6.
  Deque: [6] (vals: [6])
  Window max = nums[6] = 6.
  Output: [3, 3, 5, 5, 6]

i=7 (val=7):
  nums[7]=7 dominates 6 (pop 6).
  Add index 7.
  Deque: [7] (vals: [7])
  Window max = nums[7] = 7.
  Output: [3, 3, 5, 5, 6, 7]
```

#### Comparison of Approaches
| Approach | Data Structure | Time Complexity | Space Complexity |
| :--- | :--- | :---: | :---: |
| **Brute Force** | Scan slice `nums[i:i+k]` | $O(n \cdot k)$ | $O(1)$ |
| **Max Heap** | Priority Queue (`heapq`) | $O(n \log k)$ | $O(n)$ |
| **Monotonic Deque** | `collections.deque` | **$O(n)$** | **$O(k)$** |

---

### Problem 2: Shortest Subarray with Sum at Least K (LeetCode 862)

#### Problem Statement
Given an integer array `nums` and an integer `k`, return the length of the shortest non-empty subarray with a sum of at least `k`. If there is no such subarray, return `-1`.
*(Crucially, `nums` can contain **negative** numbers!)*

#### The Core Insight: Prefix Sums + Monotonic Increasing Deque
Let $P[i]$ be the prefix sum: $P[i] = \sum_{j=0}^{i-1} \text{nums}[j]$ (with $P[0] = 0$).
A subarray from index $j$ to $i-1$ has sum:

$$\text{Subarray Sum} = P[i] - P[j] \ge k$$

We want to find $i$ and $j$ ($j < i$) such that $P[i] - P[j] \ge k$ with the **minimum** distance $i - j$.

#### Why Pop From FRONT? (Once Satisfied, It Cannot Be Better)
If $P[i] - P[dq[0]] \ge k$, the window length is $i - dq[0]$.
Could this same $dq[0]$ yield a shorter valid subarray for a future index $i' > i$?
**No!** For any $i' > i$, the distance $i' - dq[0]$ would be strictly longer than $i - dq[0]$.
Therefore, we can safely **pop $dq[0]$ from the front forever**.

#### Why Pop From BACK? (Pruning Worse Candidates)
If $P[dq[-1]] \ge P[i]$, then index $i$ has a smaller (or equal) prefix sum and appears at a later index than $dq[-1]$.
For any future target, choosing $i$ over $dq[-1]$ will result in a larger difference $P[\text{future}] - P[i]$ AND a shorter subarray length!
Thus, $dq[-1]$ is strictly worse in every way. We **pop from the back** to maintain a strictly increasing deque.

#### Step-by-Step Execution Walkthrough
Let `nums = [2, -1, 2]`, `k = 3`
Prefix sums: `P = [0, 2, 1, 3]` (indices 0, 1, 2, 3)

```text
i=0: dq=[0] (P[0]=0)

i=1 (P[1]=2):
  Check front: P[1] - P[0] = 2 - 0 = 2 (< 3). Keep.
  Check back: P[0] = 0 < 2. Keep.
  dq=[0, 1]

i=2 (P[2]=1):
  Check front: P[2] - P[0] = 1 (< 3). Keep.
  Check back: P[dq[-1]] = P[1] = 2. Since 2 >= 1, pop 1!
  Add 2 -> dq=[0, 2]

i=3 (P[3]=3):
  Check front: P[3] - P[dq[0]] = 3 - P[0] = 3 - 0 = 3 (>= 3) -> VALID!
  Candidate len = 3 - 0 = 3. Pop 0!
  Check front again: P[3] - P[dq[0]] = 3 - P[2] = 3 - 1 = 2 (< 3).
  Add 3 -> dq=[2, 3]

Final Result: 3
```

---

## 5. Summary & Deque Rulebook

| Condition | Action on Deque | Why? |
| :--- | :--- | :--- |
| **New element dominates back** | `dq.pop()` (from back) | The older element at the back can never be part of an optimal answer. |
| **Front element out of range** | `dq.popleft()` (from front) | It has fallen outside the sliding window boundary. |
| **Front element satisfies goal (LC 862)** | `dq.popleft()` (from front) | Future windows would only be wider, so this starting point cannot beat current min length. |
| **Each element touched** | At most twice (1 push, 1 pop) | Yields guaranteed **$O(n)$ overall runtime**. |
