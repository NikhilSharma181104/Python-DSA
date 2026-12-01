# Prefix Sum Pattern — Complete Guide ⭐⭐⭐

A comprehensive, beginner-to-advanced guide to solving range queries, subarray problems, and bidirectional accumulator problems using **Prefix Sums**.

---

## 1. What is Prefix Sum?

The **Prefix Sum** technique involves constructing an auxiliary array where each position stores the cumulative sum of all array elements up to that index.

Given an array `nums` of length $n$:
$$\text{prefix}[i] = \sum_{j=0}^{i-1} \text{nums}[j] = \text{nums}[0] + \text{nums}[1] + \dots + \text{nums}[i-1]$$

```text
Original Array (nums):
Index:       0      1      2      3      4      5
Value:     [ 2,     4,     1,     7,     3,     5 ]

Prefix Sum Array (1-indexed, size n + 1):
Index:   0      1      2      3      4      5      6
Value: [ 0,     2,     6,     7,    14,    17,    22 ]
         ▲      ▲      ▲      ▲      ▲      ▲      ▲
       base   +nums0 +nums1 +nums2 +nums3 +nums4 +nums5
```

### The Big O Advantage:
- **Brute Force Range Sum:** Summing elements from $L$ to $R$ takes **$O(R - L + 1) = O(n)$** time per query. For $Q$ queries, total runtime is **$O(Q \cdot n)$**.
- **Prefix Sum Range Sum:** An initial $O(n)$ build step enables **$O(1)$ constant time** for every subsequent query. For $Q$ queries, total runtime is **$O(n + Q)$**.

---

## 2. 1-Indexed vs. 0-Indexed Prefix Arrays

There are two primary styles for implementing prefix sums. Choosing the right one avoids off-by-one errors and edge-case conditionals.

### Style A: 1-Indexed Prefix Array (Recommended ⭐)
Allocate an array of size $n + 1$ with `prefix[0] = 0`.
Here, `prefix[i]` represents the sum of the first `i` elements (`nums[0 ... i-1]`).

```python
prefix = [0] * (n + 1)
for i in range(n):
    prefix[i + 1] = prefix[i] + nums[i]
```

**Range Query formula for `[left, right]` (inclusive):**
$$\text{Sum}(left \dots right) = \text{prefix}[right + 1] - \text{prefix}[left]$$

* **Advantage:** No `if left == 0:` conditional check is needed! When `left = 0`, `prefix[left] = prefix[0] = 0`.

### Style B: 0-Indexed Prefix Array
Allocate an array of size $n$, where `prefix[i]` is the sum of `nums[0 ... i]`.

```python
prefix = [0] * n
prefix[0] = nums[0]
for i in range(1, n):
    prefix[i] = prefix[i - 1] + nums[i]
```

**Range Query formula for `[left, right]` (inclusive):**
$$\text{Sum}(left \dots right) = \begin{cases} \text{prefix}[right] - \text{prefix}[left - 1] & \text{if } left > 0 \\ \text{prefix}[right] & \text{if } left = 0 \end{cases}$$

* **Disadvantage:** Requires handling `left = 0` as a special branch to prevent negative index indexing (`prefix[-1]`).

---

## 3. The 3 Core Patterns in This Directory

```text
                           Prefix Sum Patterns
                                     │
         ┌───────────────────────────┼───────────────────────────┐
         ▼                           ▼                           ▼
  1. Static Range Queries     2. Subarray Sum = K        3. Bi-directional
  (Immutable Arrays)         (Prefix Sum + HashMap)     (Prefix & Suffix Products)
  • O(1) query time           • Handles negative values  • No division allowed
  • O(n) space                • Count valid subarrays    • O(1) extra space
  • LeetCode 303              • LeetCode 560             • LeetCode 238
```

---

## 4. Pattern 1: Static Range Sum Queries

### Intuition & Visual Walkthrough
To find the sum of elements strictly between index $L$ and index $R$:
$$\text{sum}(L \dots R) = (\text{sum from } 0 \dots R) - (\text{sum from } 0 \dots L-1)$$

```text
Indices:     0       ...       L-1     L       ...       R       ...   n-1
Array:     [ ----------------------- | ----------------- | ----------- ]
           [ <------- sum(0..L-1) -> ] [ <- sum(L..R) -> ]
           [ <------------------- sum(0..R) -------------> ]

Formula:   sum(L..R) = sum(0..R) - sum(0..L-1)
                     = prefix[R + 1] - prefix[L]
```

### Python Template:
```python
class RangeSumQuery:
    def __init__(self, nums: list[int]):
        # Build 1-indexed prefix sum array
        self.prefix = [0] * (len(nums) + 1)
        for i, val in enumerate(nums):
            self.prefix[i + 1] = self.prefix[i] + val

    def query(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]
```

### Complexity:
- **Build Time:** $O(n)$
- **Query Time:** $O(1)$
- **Space Complexity:** $O(n)$

---

## 5. Pattern 2: Subarray Sum Equals $K$ (Prefix Sum + Hash Map)

### Why Two Pointers & Sliding Window Fail
When an array contains **negative numbers**, window sum is non-monotonic:
- Moving `right` forward can **decrease** the sum.
- Moving `left` forward can **increase** the sum.
Therefore, two-pointer sliding window has no deterministic way to decide which pointer to advance.

### The Prefix Sum + HashMap Solution
Instead of searching through all $O(n^2)$ pairs $(i, j)$, rewrite the subarray condition:

$$\text{Subarray Sum}(i \dots j) = \text{prefix}[j] - \text{prefix}[i - 1] = K$$

Rearranging the terms:
$$\mathbf{\text{prefix}[i - 1] = \text{prefix}[j] - K}$$

**Interpretation:**
As we iterate through index $j$ computing `current_prefix`:
> *"How many times in the past have we seen a prefix sum equal to `current_prefix - K`?"*
Every time such a prefix sum occurred earlier at some index $i-1$, the subarray between $i$ and $j$ sums to $K$.

```text
               j (current index)
               ▼
[ ... i-1 ] [ i ... j ]
  prefix      sum = K
  needed
  
current_prefix = prefix_needed + K
prefix_needed  = current_prefix - K
```

### Why We Initialize `seen = {0: 1}`:
A prefix sum of `0` exists before any elements are inspected.
Suppose $K = 5$, and at index $2$, `current_prefix = 5`.
Then `needed = current_prefix - K = 5 - 5 = 0`.
The subarray from index $0$ to $2$ sums to $5$. If `{0: 1}` were not in the map, this valid subarray would not be counted!

### Step-by-Step Trace:
Let `nums = [1, -1, 1, 1, 1]`, `k = 2`
Initialize: `prefix = 0`, `count = 0`, `seen = {0: 1}`

| Step ($j$) | `num` | `prefix` | `needed = prefix - k` | `seen.get(needed)` | `count` Updated | `seen` Map After Step |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Start** | — | 0 | — | — | 0 | `{0: 1}` |
| **0** | `1` | 1 | $1 - 2 = -1$ | 0 | 0 | `{0: 1, 1: 1}` |
| **1** | `-1` | 0 | $0 - 2 = -2$ | 0 | 0 | `{0: 2, 1: 1}` |
| **2** | `1` | 1 | $1 - 2 = -1$ | 0 | 0 | `{0: 2, 1: 2}` |
| **3** | `1` | 2 | $2 - 2 = 0$ | **2** (seen twice!) | **2** | `{0: 2, 1: 2, 2: 1}` |
| **4** | `1` | 3 | $3 - 2 = 1$ | **2** (seen twice!) | **4** | `{0: 2, 1: 2, 2: 1, 3: 1}` |

Total subarrays with sum 2 = **4**.

### Python Template:
```python
def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    prefix_sum = 0
    count = 0
    seen = {0: 1}  # prefix_sum -> frequency

    for num in nums:
        prefix_sum += num
        needed = prefix_sum - k
        count += seen.get(needed, 0)
        seen[prefix_sum] = seen.get(prefix_sum, 0) + 1

    return count
```

### Complexity:
- **Time Complexity:** $O(n)$ — Single linear pass.
- **Space Complexity:** $O(n)$ — Hash map storing prefix frequencies.

---

## 6. Pattern 3: Prefix & Suffix Products (Bi-directional Accumulators)

### The Problem (LeetCode 238)
Given an array `nums`, return an array `result` such that `result[i]` is equal to the product of all elements of `nums` except `nums[i]`, **without using division** and in $O(n)$ time.

### The Insight
The product of all numbers except `nums[i]` is:
$$\text{result}[i] = (\text{product of all elements left of } i) \times (\text{product of all elements right of } i)$$

$$\text{result}[i] = \text{PrefixProduct}[i - 1] \times \text{SuffixProduct}[i + 1]$$

```text
Array:              [   2,        3,        4,        5   ]
                        ▲
                        i = 1

Left Product:       [   2   ]                           = 2
Right Product:                          [   4,        5   ] = 20

Result[1] = 2 * 20 = 40
```

### Space Optimization ($O(n) \to O(1)$ Auxiliary Space):
1. **Pass 1 (Left to Right):** Fill `result[i]` with the running prefix product of elements to the left.
2. **Pass 2 (Right to Left):** Maintain a running scalar variable `right_prod = 1`. Multiply `result[i]` by `right_prod`, then update `right_prod *= nums[i]`.
This eliminates separate auxiliary arrays and achieves **$O(1)$ extra space** (excluding output).

### Python Template:
```python
def product_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    result = [1] * n

    # Step 1: Compute prefix products directly in result
    left_prod = 1
    for i in range(n):
        result[i] = left_prod
        left_prod *= nums[i]

    # Step 2: Multiply by suffix products using a running variable
    right_prod = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right_prod
        right_prod *= nums[i]

    return result
```

---

## 7. Master Comparison Table for Folder Problems

| File | Problem | LeetCode | Technique | Time | Space |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **[01_range_sum_query.py](./01_range_sum_query.py)** | Range Sum Query - Immutable | 303 (Easy) | 1-indexed Prefix Array | Build: $O(n)$<br>Query: $O(1)$ | $O(n)$ |
| **[02_subarray_sum_equals_k.py](./02_subarray_sum_equals_k.py)** | Subarray Sum Equals K | 560 (Medium) | Running Prefix Sum + Hash Map | $O(n)$ | $O(n)$ |
| **[03_product_except_self.py](./03_product_except_self.py)** | Product of Array Except Self | 238 (Medium) | Bi-directional Prefix & Suffix | $O(n)$ | $O(1)^*$ |

$^*$ *Excluding the output array.*

---

## 8. Summary & Key Takeaways

1. **Static Intervals $\implies$ Prefix Array:** When an array is immutable and will be queried repeatedly for range sums, precompute prefix sums in $O(n)$ to answer each query in $O(1)$.
2. **Subarrays with Sum $K$ with Negatives $\implies$ Hash Map:** Never use sliding window when elements can be negative. Store prefix sum frequencies and query `current_prefix - k`.
3. **Always seed the hash map with `{0: 1}`:** Represents the empty prefix before the array begins, ensuring subarrays starting at index `0` are counted.
4. **Prefer 1-indexed prefix arrays:** Sizing the prefix array to $n + 1$ with `prefix[0] = 0` eliminates out-of-bounds checks for range queries.
