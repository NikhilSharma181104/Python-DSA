# Usage Pattern 3: Prefix XOR

## What is it?

**Prefix XOR** (also called XOR prefix sum) is analogous to prefix sum arrays but uses XOR instead of addition. It enables O(1) range XOR queries and — combined with a hash map — finds subarrays with specific XOR properties in O(n).

---

## Definition

```
prefix[0] = 0
prefix[i] = nums[0] ^ nums[1] ^ ... ^ nums[i-1]

XOR of subarray [l..r] = prefix[r+1] ^ prefix[l]
```

**Why?** XOR is self-inverse: (a^b)^b = a.
So prefix[r+1] ^ prefix[l] cancels everything before l.

---

## Key Property: Subarray XOR = K

```
XOR(l..r) = K
⟺  prefix[r+1] ^ prefix[l] = K
⟺  prefix[l] = prefix[r+1] ^ K
```

→ For each position r, count how many previous prefix values equal
`prefix[r+1] ^ K`. Use a hash map to track prefix XOR frequencies.

```python
count = defaultdict(int)
count[0] = 1       # empty prefix has XOR 0
xor = 0; ans = 0
for n in nums:
    xor ^= n
    ans    += count[xor ^ k]   # how many prefixes give XOR=k with current
    count[xor] += 1
return ans
```

---

## Sub-Patterns

### 1. Range XOR Query (static)

```python
pre = [0] * (n + 1)
for i in range(n): pre[i+1] = pre[i] ^ nums[i]

# XOR of nums[l..r] (0-indexed, inclusive):
return pre[r+1] ^ pre[l]
```

### 2. Count Subarrays with XOR = K

Use prefix XOR + hash map (same idea as prefix sum for subarray sum).

### 3. Find Subarray with Given XOR (Longest / Shortest)

- **Longest:** store first occurrence index of each prefix XOR.
- **Shortest:** store last occurrence index.

### 4. XOR Basis (Gaussian Elimination over GF(2))

Build a basis of linearly independent XOR values to answer:
"What is the maximum XOR of any subset?"

### 5. Mathematical O(1) Prefix & Range XOR (1 to N and L to R)

The XOR of consecutive numbers $1 \dots N$ repeats every 4 numbers:
$$\text{xor\_sum}(N) = \begin{cases} 
N & \text{if } N \pmod 4 == 0 \\
1 & \text{if } N \pmod 4 == 1 \\
N + 1 & \text{if } N \pmod 4 == 2 \\
0 & \text{if } N \pmod 4 == 3 
\end{cases}$$

**Range XOR $[L, R]$ in $O(1)$ without any arrays:**
$$\text{XOR}(L..R) = \text{xor\_sum}(R) \oplus \text{xor\_sum}(L - 1)$$

---

## Comparison: Prefix Sum vs Prefix XOR

| | Prefix Sum | Prefix XOR |
|--|--|--|
| Range query | `pre[r+1] - pre[l]` | `pre[r+1] ^ pre[l]` |
| Subarray = K | hash map of `pre[r] - k` | hash map of `pre[r] ^ k` |
| Undo operation | subtraction | XOR again (self-inverse) |

---

## Time & Space

| Operation | Time | Space |
|-----------|------|-------|
| Build prefix XOR | O(n) | O(n) |
| Range XOR query | O(1) | O(1) after build |
| Count subarrays XOR=k | O(n) | O(n) |
| XOR basis (max XOR) | O(n log maxVal) | O(log maxVal) |

---

## Related LeetCode Problems

| # | Problem | Difficulty |
|---|---------|------------|
| 1310 | XOR Queries of a Subarray | Medium |
| 1442 | Count Triplets That Can Form Two Arrays of Equal XOR | Medium |
| 1915 | Number of Wonderful Substrings | Medium |
| 421 | Maximum XOR of Two Numbers in an Array | Medium |
| 1829 | Maximum XOR for Each Query | Medium |

---

## Files in This Section

| File | Content |
|------|---------|
| `01_prefix_xor.py` | Range queries, count subarrays, LC1310, LC1442, LC421 (trie) |
