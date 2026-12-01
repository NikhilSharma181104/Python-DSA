# Core Pattern 1: XOR Pattern

## What is it?

XOR (`^`) is the most powerful bitwise operator for problem-solving.
Its unique properties allow elegant O(n) / O(1) solutions to problems
that otherwise need sorting, hash maps, or extra space.

---

## XOR Properties (memorise these)

```
n ^ 0  = n          identity:   XOR with 0 leaves n unchanged
n ^ n  = 0          self-inverse: XOR with itself → 0
n ^ ~0 = ~n         complement:  XOR with all-1s flips all bits
a ^ b  = b ^ a      commutative
(a^b)^c = a^(b^c)   associative
```

**The killer combination:**
```
n ^ 0 = n   +   n ^ n = 0
→ XOR all elements: duplicates cancel, unique element survives
```

---

## Sub-Patterns

### 1. Find the Single Number (duplicates cancel)

```
nums = [4, 1, 2, 1, 2]
XOR: 4^1^2^1^2 = 4^(1^1)^(2^2) = 4^0^0 = 4
```

Works because every number XORed with itself = 0,
and order doesn't matter (commutative + associative).

### 2. Find Two Missing / Single Numbers

When two unique numbers exist (`a` and `b`):
```
xor_all = a ^ b          (all duplicates cancel)
diff_bit = xor_all & (-xor_all)   (lowest differing bit)
Use diff_bit to split numbers into two groups.
XOR each group separately → one gives a, other gives b.
```

### 3. Swap Without Temp Variable

```python
a ^= b    # a = a^b
b ^= a    # b = b^(a^b) = a
a ^= b    # a = (a^b)^a = b
```

### 4. Detect Flip Between Two Numbers

```
a = 0101
b = 0110
a^b = 0011  →  bits 0 and 1 differ
```

`(a^b).bit_count()` = number of bit flips needed to convert a→b.

### 5. Missing Number in Range [0..n]

```
XOR all indices 0..n with all array elements.
Duplicates cancel; the missing number survives.
```

---

## Template

```python
# Single unique number
def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result

# Two unique numbers
def two_unique(nums):
    xor = 0
    for n in nums: xor ^= n          # xor = a^b
    diff = xor & (-xor)               # lowest differing bit
    a = b = 0
    for n in nums:
        if n & diff: a ^= n
        else:        b ^= n
    return a, b
```

---

## Time & Space

| Problem | Time | Space |
|---------|------|-------|
| Single number | O(n) | O(1) |
| Two unique numbers | O(n) | O(1) |
| Missing number | O(n) | O(1) |
| Bit flip count | O(1) | O(1) |

---

## Related LeetCode Problems

| # | Problem | Difficulty |
|---|---------|------------|
| 136 | Single Number | Easy |
| 137 | Single Number II | Medium |
| 260 | Single Number III | Medium |
| 268 | Missing Number | Easy |
| 461 | Hamming Distance | Easy |
| 477 | Total Hamming Distance | Medium |

---

## Files in This Section

| File | Content |
|------|---------|
| `01_xor_pattern.py` | All XOR sub-patterns with LC problems |
