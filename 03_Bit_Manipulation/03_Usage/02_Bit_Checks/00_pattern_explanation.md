# Usage Pattern 2: Bit Checks

## What is it?

Using single bit operations to **test properties** of a number or
to perform mathematical operations without branching. The key idea:
each bit independently stores a boolean fact, and bit operators
can query or modify those facts in O(1).

---

## Core Bit Check Operations

```python
# Is bit i set?
(n >> i) & 1

# How many bits are set? (popcount)
bin(n).count('1')         # Pythonic
n.bit_count()             # Python 3.10+

# Brian Kernighan: count set bits in O(k) where k = popcount
count = 0
while n:
    n &= n - 1    # clear lowest set bit
    count += 1

# Is n a power of 2?
n > 0 and (n & (n-1)) == 0

# Is n a power of 4?
n > 0 and (n & (n-1)) == 0 and (n & 0xAAAAAAAA) == 0
# Powers of 4: 1,4,16,64... only have the bit set at even positions.
# 0xAAAAAAAA = 10101010...10 (all odd positions) → must be 0.

# What is the highest bit position?
n.bit_length() - 1        # floor(log2(n))

# Round down to nearest power of 2
1 << (n.bit_length() - 1)

# Round up to nearest power of 2
1 << n.bit_length() if n & (n-1) else n
```

---

## Arithmetic via Bits

```
n << k   = n * 2^k           (multiply)
n >> k   = n // 2^k          (integer divide)
n & 1    = n % 2              (parity / last bit)
-n       = ~n + 1             (negate via two's complement)
abs(n)   = (n ^ (n>>31)) - (n>>31)   (branchless abs, 32-bit)
```

---

## Bit Tricks for Numbers

| Trick | Code | Example |
|-------|------|---------|
| Is even | `n & 1 == 0` | `4 & 1 == 0` → True |
| Is divisible by 2^k | `n & ((1<<k)-1) == 0` | `8 & 3 == 0` → True |
| Toggle last k bits | `n ^ ((1<<k)-1)` | |
| Get floor log2 | `n.bit_length()-1` | |
| Reverse bits (32) | loop and shift | |
| Count trailing zeros | `(n&-n).bit_length()-1` | `12=1100 → 2` |
| Count leading zeros | `32 - n.bit_length()` | |

---

## Sub-Pattern: Check Divisibility

```
n & 1 == 0    → divisible by 2
n & 3 == 0    → divisible by 4
n & 7 == 0    → divisible by 8
n & (k-1) == 0  → divisible by k  (when k is a power of 2)
```

---

## Sub-Pattern: Detect Specific Bit Patterns

```
All bits same (all 0 or all 1 in range):
  only_one_bit_set: n & (n-1) == 0 and n > 0

Alternate bits (101010...):
  n & (n>>1) == 0  AND  (n | (n>>1)) == all_ones
  Simpler: numbers like 0b10101... follow a pattern.
```

---

## Time & Space

All bit check operations are O(1) or O(bit_length) — effectively O(1)
for fixed-width integers, O(log n) for arbitrary precision.

---

## Related LeetCode Problems

| # | Problem | Difficulty |
|---|---------|------------|
| 191 | Number of 1 Bits | Easy |
| 231 | Power of Two | Easy |
| 342 | Power of Four | Easy |
| 190 | Reverse Bits | Easy |
| 338 | Counting Bits | Easy |
| 693 | Binary Number with Alternating Bits | Easy |

---

## Files in This Section

| File | Content |
|------|---------|
| `01_bit_checks.py` | All checks above + LC191/231/342/190/338/693 |
