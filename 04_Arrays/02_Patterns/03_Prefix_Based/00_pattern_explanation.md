# Prefix-Based Patterns — Comprehensive Master Guide ⭐⭐⭐

A definitive, beginner-to-advanced guide to mastering the **Prefix-Based** technique in Data Structures & Algorithms. Learn the mathematical foundations, core variants, how to instantly spot prefix problems, and why prefix methods conquer problems where Two Pointers and Sliding Window fail.

---

## 1. What is the Prefix Technique?

The **Prefix Technique** is an algorithmic paradigm that precomputes cumulative information from the beginning of an array up to every index $i$. By front-loading computation into an $O(n)$ preprocessing pass, it answers subsequent range queries or subarray condition checks in **$O(1)$ constant time**.

$$\text{Brute Force Range Query: } O(n) \implies \text{Prefix Precomputed: } \mathbf{O(1)}$$

```text
Original Array:
Index:         0     1     2     3     4     5
nums:        [ 3,    1,    4,    1,    5,    9 ]

Cumulative Prefix Sum:
Prefix:      [ 3,    4,    8,    9,   14,   23 ]
               ▲     ▲     ▲     ▲     ▲     ▲
             nums[0] +1   +4    +1    +5    +9
```

### The Invertible Group Principle (Why It Works)

A prefix technique works whenever the underlying operation has an **inverse operation**:
- For **Addition ($+$)**, the inverse is **Subtraction ($-$)**:
  $$\text{sum}(L \dots R) = \text{PrefixSum}[R] - \text{PrefixSum}[L - 1]$$
- For **XOR ($\oplus$)**, the inverse is **itself ($\oplus$)**:
  $$\text{xor}(L \dots R) = \text{PrefixXOR}[R] \oplus \text{PrefixXOR}[L - 1]$$
- For **Multiplication ($\times$)**, the inverse is **Division ($\div$)** (with nonzero elements):
  $$\text{prod}(L \dots R) = \text{PrefixProd}[R] \div \text{PrefixProd}[L - 1]$$

> [!IMPORTANT]
> **When Prefix FAILS:** Prefix arrays **cannot** directly compute Range Minimum Query (RMQ), Range Maximum, or Range GCD in $O(1)$, because $\min(a, b)$ and $\max(a, b)$ have **no inverse operation** (you cannot "un-minimum" or "subtract out" a minimum). Those require **Segment Trees** or **Sparse Tables**.

---

## 2. High-Level Classification of Prefix Patterns

```text
                           Prefix-Based Patterns
                                     │
         ┌───────────────────────────┼───────────────────────────┐
         ▼                           ▼                           ▼
  01. Prefix Sum              02. Prefix XOR             03. Multi-Directional
  (Additive Group)           (Bitwise Inversion)           & Higher-Order
  • Range Sum Query (O(1))    • Range XOR Query (O(1))   • Prefix + Suffix Arrays
  • Subarray Sum = K (Map)    • Subarray XOR = K (Map)   • 2D Matrix Prefix Sum
  • Continuous Subarray Sum   • Single Number / Odd-Occ. • Difference Arrays
```

This directory is organized into two primary subfolders:

1. **[01_Prefix_Sum](./01_Prefix_Sum/00_pattern_explanation.md):** Arithmetic cumulative sums, hash map subarray frequency counting, and bidirectional prefix/suffix products.
2. **[02_Prefix_XOR](./02_Prefix_XOR/00_pattern_explanation.md):** Bitwise cumulative XOR, parity-based cancellation, and hash map XOR lookups.

---

## 3. Prefix Sum vs. Sliding Window vs. Two Pointers

Understanding when to choose **Prefix-Based** techniques versus **Sliding Window** or **Two Pointers** is one of the most critical decisions in array problems:

```text
                          Subarray / Range Problem
                                     │
                 Is the query a static range query [L, R]?
                                ╱         ╲
                             YES           NO
                             ╱               ╲
                   Use Prefix Array      Is it finding a subarray with sum = K?
                                                ╱         ╲
                                              YES          NO
                                              ╱              ╲
                    Does the array contain NEGATIVE numbers?   Sliding Window / Two Pointers
                                ╱         ╲
                             YES           NO
                             ╱               ╲
                   Prefix Sum + HashMap    Sliding Window (O(1) Space)
                      (O(n) Space)
```

### Detailed Comparison Matrix

| Dimension | Prefix Sum + HashMap | Sliding Window (Two Pointers) | Two Pointers (Opposite Ends) |
| :--- | :--- | :--- | :--- |
| **Data Requirements** | Any integers (**Positive, Zero, Negative**) | Monotonic state (typically **strictly non-negative**) | **Sorted** array |
| **Typical Problem** | Count subarrays where `sum == k` | Longest/Shortest subarray where `sum <= k` or `sum >= k` | Find a pair `(i, j)` where `arr[i] + arr[j] == target` |
| **Subarray Contiguity**| Must be contiguous | Must be contiguous | Pairs / Non-contiguous |
| **Time Complexity** | $O(n)$ single pass | $O(n)$ amortized | $O(n)$ single pass |
| **Auxiliary Space** | $O(n)$ for Hash Map / Prefix Array | **$O(1)$ constant space** | **$O(1)$ constant space** |
| **Why the other fails**| Takes $O(n)$ space | **Fails completely with negative numbers** (breaks monotonicity) | Cannot preserve original subarray indices |

> [!WARNING]
> **The Negative Numbers Trap:** If a problem asks for subarrays with a specific sum and the array can contain negative numbers (like LeetCode 560 or LeetCode 862), **standard two-pointer sliding window cannot be used**. Adding an element might decrease the sum, and dropping an element might increase it. You **must** use Prefix Sum + HashMap or Monotonic Deques!

---

## 4. The Universal HashMap Lookup Trick: $P[j] \ominus P[i] = K$

The most powerful application of prefix arrays is converting a quadratic $O(n^2)$ subarray search into a single-pass $O(n)$ hash map lookup.

### The Mathematical Derivation

Let $P[x]$ be the prefix accumulation from index $0$ to $x$. A subarray spanning index $i$ to $j$ ($i \le j$) has accumulated value:

$$\text{Range}(i \dots j) = P[j] - P[i - 1]$$

If we want this range to equal target $K$:

$$P[j] - P[i - 1] = K \iff \mathbf{P[i - 1] = P[j] - K}$$

```text
Index:      0     ...     i-1     i     ...     j     ...     n-1
Array:    [                     |--- Target K ---|               ]
          [<--- P[i - 1] ------>]
          [<------------------ P[j] ------------>]
          
Equation: P[j] - P[i - 1] = K   ===>   P[i - 1] = P[j] - K
```

### For Prefix XOR:
Since XOR is its own inverse ($A \oplus B = C \iff A \oplus C = B$):

$$P_{\oplus}[j] \oplus P_{\oplus}[i - 1] = K \iff \mathbf{P_{\oplus}[i - 1] = P_{\oplus}[j] \oplus K}$$

### The Universal HashMap Algorithm:
1. Maintain a running accumulator: `prefix = 0`.
2. Maintain a frequency map of previously seen prefix states: `seen = {0: 1}`.
3. For each element `x` at current index $j$:
   - `prefix = prefix ⊕ x` (where $\oplus$ is $+$ or $\text{XOR}$).
   - `needed = prefix ⊖ K`.
   - Add `seen.get(needed, 0)` to your answer count.
   - Record current prefix: `seen[prefix] = seen.get(prefix, 0) + 1`.

> [!IMPORTANT]
> **Why `seen = {0: 1}` is mandatory:**
> A prefix sum of `0` has implicitly occurred once *before* reading any elements (an empty prefix). If a subarray starting at index `0` itself sums to $K$, then `prefix - K = K - K = 0`. Without `{0: 1}` in the map, subarrays starting at index `0` would be missed!

---

## 5. Summary of Folders & Covered Problems

### 📁 [01_Prefix_Sum](./01_Prefix_Sum/00_pattern_explanation.md)
Focuses on arithmetic prefix sums and bidirectional products:
* **[01_range_sum_query.py](./01_Prefix_Sum/01_range_sum_query.py)** (*LeetCode 303 - Easy*): Immutable range sum query in $O(1)$ query time.
* **[02_subarray_sum_equals_k.py](./01_Prefix_Sum/02_subarray_sum_equals_k.py)** (*LeetCode 560 - Medium*): Count subarrays with sum equal to $K$ using HashMap.
* **[03_product_except_self.py](./01_Prefix_Sum/03_product_except_self.py)** (*LeetCode 238 - Medium*): Prefix & Suffix products without using division in $O(1)$ extra space.

### 📁 [02_Prefix_XOR](./02_Prefix_XOR/00_pattern_explanation.md)
Focuses on bitwise prefix XOR and parity cancellation:
* **[01_count_subarrays_xor_k.py](./02_Prefix_XOR/01_count_subarrays_xor_k.py)** (*Interview Classic / GFG - Medium*): Count subarrays whose bitwise XOR equals $K$.
* **[02_single_number.py](./02_Prefix_XOR/02_single_number.py)** (*LeetCode 136 - Easy*): Cancel duplicate pairs using global XOR accumulation in $O(1)$ space.

---

## 6. Mental Checklist Before Writing Code

Before solving an array problem, run through these checkpoints:
1. **Are queries static and frequent?**
   $\to$ Build an $O(n)$ prefix array to serve queries in $O(1)$.
2. **Does the problem ask for contiguous subarrays with a given sum / XOR / condition?**
   $\to$ Use running prefix variable + `seen` hash map.
3. **Does the array have negative numbers?**
   $\to$ Reject standard two-pointer sliding window; choose Prefix Sum + HashMap.
4. **Is division disallowed or zero elements present in product problems?**
   $\to$ Use Prefix Product + Suffix Product arrays.
5. **Did you initialize the hash map with `{0: 1}`?**
   $\to$ Always ensure the empty prefix is registered to capture subarrays starting at index 0.
6. **Are you using 1-indexed prefix arrays for range queries?**
   $\to$ Pre-allocating `prefix = [0] * (n + 1)` prevents index out-of-bounds checks for `l - 1`.
