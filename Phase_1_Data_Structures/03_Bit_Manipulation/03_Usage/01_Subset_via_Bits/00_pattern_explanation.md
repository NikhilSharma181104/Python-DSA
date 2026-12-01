# Usage Pattern 1: Subset via Bits

## What is it?

Using a single integer as a **compact representation of a subset**.
Each bit position $i$ corresponds to whether element $i$ is included.
This enables iterating over all $2^n$ subsets without building intermediate trees or recursion stacks.

---

## The Core Idea

```
items = ['a', 'b', 'c']    n = 3

mask  binary   subset
 0    000       {}
 1    001       {a}
 2    010       {b}
 3    011       {a, b}
 4    100       {c}
 5    101       {a, c}
 6    110       {b, c}
 7    111       {a, b, c}
```

A mask from `0` to `2^n - 1` covers every possible subset exactly once.

---

## Subset Enumeration Patterns

### Pattern A: All 2ⁿ subsets of n items

```python
for mask in range(1 << n):
    subset = [items[i] for i in range(n) if (mask >> i) & 1]
```

### Pattern B: All non-empty subsets of a given mask

```python
sub = mask
while sub:
    # process `sub` — it is a subset of `mask`
    sub = (sub - 1) & mask    # ← key step
```

**Why it works:** `(sub - 1) & mask` flips the lowest set bit of `sub`
and clears all bits below it, then AND with mask removes any bits outside
the original mask. This enumerates all $2^k$ submasks where $k = \text{popcount}(mask)$.

### Pattern C: Iterate set bits in a mask

```python
temp = mask
while temp:
    i = (temp & -temp).bit_length() - 1   # index of lowest set bit
    # process element i
    temp &= temp - 1                       # remove lowest set bit
```

### Pattern D: Subsets of fixed size k (Gosper's Hack)

Generates all $\binom{n}{k}$ subsets of size $k$ in $O(1)$ amortized time per subset without checking all $2^n$ combinations.

```python
mask = (1 << k) - 1
limit = 1 << n
while mask < limit:
    # process `mask` — has exactly k set bits
    c = mask & -mask                      # lowest set bit
    r = mask + c                          # ripple carry flips block of 1s
    mask = (((r ^ mask) >> 2) // c) | r   # re-insert remaining bits at LSB
```

---

## Common Applications

| Use Case | Technique |
|----------|-----------|
| Generate all subsets (LC 78) | Pattern A over `range(1 << n)` |
| Filter duplicates (LC 90) | Sort items, canonical tuple hashing |
| Subset XOR Sum (LC 1863) | Math shortcut: `reduce(or_, nums) << (n - 1)` |
| Maximum OR subsets (LC 2044) | Pattern A matching `max_or` |
| Sum over all subsets (SOS DP) | Iterate mask, inner loop bits |
| k-element subsets (Optimal) | Pattern D: Gosper's Hack $O\left(\binom{n}{k}\right)$ |
| All subsets of a given set | Pattern B: `(sub - 1) & mask` |
| Power set operations | mask OR/AND/XOR directly |

---

## SOS DP (Sum over Subsets)

For problems like "for each mask, sum $f[\text{sub}]$ for all $\text{sub} \subseteq \text{mask}$":

```python
# Naive O(3^n): for each mask, iterate all its subsets
# SOS DP O(n · 2^n):
dp = f[:]                     # copy original values
n = (len(dp) - 1).bit_length()
for i in range(n):
    for mask in range(len(dp)):
        if mask & (1 << i):
            dp[mask] += dp[mask ^ (1 << i)]  # add contribution without bit i
```

---

## Time & Space Complexity

| Operation / Problem | Time Complexity | Auxiliary Space | Output Space | Notes |
|---|---|---|---|---|
| **Pattern A: All $2^n$ subsets** | $O(n \cdot 2^n)$ | $O(1)$ | $O(n \cdot 2^n)$ | $2^n$ masks, each checks $n$ bits |
| **Pattern B: Submasks of mask** | $O(2^k)$ | $O(1)$ | $O(2^k)$ | $k = \text{popcount}(mask)$ |
| **Pattern C: Set bit indices** | $O(k)$ | $O(1)$ | $O(k)$ | $k = \text{popcount}(mask) \le 32$ |
| **Pattern D: Gosper's Hack** | $O\left(\binom{n}{k}\right)$ | $O(1)$ | $O\left(\binom{n}{k}\right)$ | $O(1)$ amortized per state |
| **Subsets of size $k$** | $O\left(n \cdot \binom{n}{k}\right)$ | $O(1)$ | $O\left(k \cdot \binom{n}{k}\right)$ | Decode $k$ elements per mask |
| **LC 78: Subsets** | $O(n \cdot 2^n)$ | $O(1)$ | $O(n \cdot 2^n)$ | Power set enumeration |
| **LC 90: Subsets II** | $O(n \log n + n \cdot 2^n)$ | $O(n \cdot 2^n)$ | $O(n \cdot 2^n)$ | Sorting + tuple deduplication |
| **LC 1863: Subset XOR Sum (Brute)** | $O(n \cdot 2^n)$ | $O(1)$ | $O(1)$ | Iterates all subsets |
| **LC 1863: Subset XOR Sum (Fast)** | $O(n)$ | $O(1)$ | $O(1)$ | Bit contribution formula |
| **LC 2044: Max OR Subsets** | $O(n \cdot 2^n)$ | $O(1)$ | $O(1)$ | Precomputes max OR in $O(n)$ |
| **SOS DP** | $O(n \cdot 2^n) = O(N \log N)$ | $O(2^n) = O(N)$ | $O(2^n) = O(N)$ | $N = \text{len}(f) = 2^n$ |

---

## Related LeetCode Problems

| # | Problem | Difficulty | Key Concept | Local Solution File |
|---|---|---|---|---|
| 78 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | Power set enumeration | [`03_subsets.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/03_subsets.py) |
| 90 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | Sorting & tuple deduplication | [`01_subset_enumeration.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/01_Subset_via_Bits/01_subset_enumeration.py#L158-L178) |
| 1863 | [Sum of All Subset XOR Totals](https://leetcode.com/problems/sum-of-all-subset-xor-totals/) | Easy | Bit contribution shortcut | [`01_subset_enumeration.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/01_Subset_via_Bits/01_subset_enumeration.py#L180-L216) |
| 2044 | [Count Number of Maximum Bitwise-OR Subsets](https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/) | Medium | Array OR maximum matching | [`01_subset_enumeration.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/01_Subset_via_Bits/01_subset_enumeration.py#L218-L246) |

---

## Files in This Section

| File | Content |
|---|---|
| [`01_subset_enumeration.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/01_Subset_via_Bits/01_subset_enumeration.py) | 4 core patterns, Gosper's Hack, LC 78, LC 90, LC 1863 (brute + fast), LC 2044, SOS DP |
