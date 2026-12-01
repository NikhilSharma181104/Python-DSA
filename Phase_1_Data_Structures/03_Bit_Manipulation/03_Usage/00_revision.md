# ⚡ Core Patterns Revision — XOR & Bit Masking Cheatsheet

> **Next-Day Prep**: Designed for rapid 5-minute active recall before diving into Applied Usage (`03_Usage`). Covers the core problem-solving patterns from `02_Patterns`: [`01_XOR_Pattern`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/02_Patterns/01_XOR_Pattern/00_pattern_explanation.md) and [`02_Bit_Masking`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/02_Patterns/02_Bit_Masking/00_pattern_explanation.md).

---

## 🚀 1. The 60-Second Core Patterns Flashcard Table

| Problem / Goal | Core Technique | Python Formula / Code | Step-by-Step Example |
|---|---|---|---|
| **Single Number** (pairs cancel) | XOR all | `xor = 0; for x in nums: xor ^= x` | `[4,1,2,1,2]` $\rightarrow$ `4^(1^1)^(2^2) = 4^0^0 = 4` |
| **Two Unique Numbers** (LC 260) | Diff bit partition | `diff = (a^b) & -(a^b)` | `xor=3^5=6 (0110₂)`, `diff=2 (0010₂)`; split by bit 1 |
| **Single Number II** (triples) | Bit count modulo 3 | `sum((x>>i)&1 for x in nums) % 3` | For 32 bits: remainder mod 3 reconstructs the unique |
| **Missing Number in $[0..n]$** | XOR indices & values | `for i, x in enumerate(nums): res ^= i ^ x` | Every present number cancels out; missing one survives |
| **Hamming Distance** (bit flips) | XOR & popcount | `(x ^ y).bit_count()` | `1 ^ 4 = 001₂ ^ 100₂ = 101₂` $\rightarrow$ `2` flips |
| **Total Hamming Distance** | Bit-by-bit product | `total += ones * zeros` | At each bit: differing pairs = `ones * (n - ones)` |
| **Check item $i$ in set** | Shift right & test | `(mask >> i) & 1` | `5 >> 2 & 1` $\rightarrow$ `101₂ >> 2 = 1 & 1 = 1` (Present) |
| **Add item $i$ to set** | OR with mask | `mask \| (1 << i)` | `5 \| (1<<1)` $\rightarrow$ `101₂ \| 010₂ = 111₂` (`7`) |
| **Remove item $i$ from set** | AND with inverted | `mask & ~(1 << i)` | `7 & ~(1<<1)` $\rightarrow$ `111₂ & ...1101₂ = 101₂` (`5`) |
| **Toggle item $i$** | XOR with mask | `mask ^ (1 << i)` | `5 ^ (1<<1)` $\rightarrow$ `101₂ ^ 010₂ = 111₂` (`7`) |
| **Enumerate $2^n$ Subsets** | Range loop | `for mask in range(1 << n):` | `n=3` $\implies$ masks `0..7` generate all 8 subsets |
| **26-bit Character Mask** | Alphabet shift | `mask \|= 1 << (ord(c) - ord('a'))` | `'c'` $\rightarrow$ bit 2 (`1 << 2 = 0b0100`) |
| **Disjoint Sets / Words** | Bitwise AND zero | `(mask1 & mask2) == 0` | `0b1000 & 0b0011 == 0` (True, share no elements) |
| **Palindrome Permutation** | Parity popcount | `mask.bit_count() <= 1` | Toggling bit per char leaves at most one odd bit |
| **Submasks of a Mask** | Decrement AND | `sub = (sub - 1) & mask` | `0110₂` $\rightarrow$ steps through `0110₂`, `0100₂`, `0010₂`, `0000₂` |

---

## 🧠 2. The Mental Blueprints & "Why It Works"

### A. The XOR Cancellation Law
Because $x \oplus x = 0$ and $x \oplus 0 = x$, and because XOR is commutative and associative:
$$a \oplus b \oplus c \oplus a \oplus b = (a \oplus a) \oplus (b \oplus b) \oplus c = 0 \oplus 0 \oplus c = c$$
Any pair of identical numbers eliminates itself, no matter what order they appear in the array!

---

### B. Finding Two Unique Numbers (`a` and `b`)
When all numbers appear twice except $a$ and $b$:
1. XORing all elements gives `xor_all = a ^ b`.
2. Because $a \neq b$, `xor_all != 0`, meaning **at least one bit is 1**.
3. A `1` bit means: *In this bit position, $a$ and $b$ have DIFFERENT bits* (one has `1`, the other has `0`).
4. Isolate this bit using **`diff = xor_all & (-xor_all)`**.
5. Divide all numbers into two buckets:
   - Bucket 1: numbers with `num & diff != 0` (contains $a$ and pairs where this bit is 1).
   - Bucket 2: numbers with `num & diff == 0` (contains $b$ and pairs where this bit is 0).
6. XORing each bucket separately cancels all pairs, leaving $a$ in Bucket 1 and $b$ in Bucket 2!

---

### C. The Switchboard Metaphor: Bits as a Set
An integer is a row of 32 binary switches:
- `Switch 0 = 1` $\iff$ Item 0 is in the set
- `Switch 1 = 0` $\iff$ Item 1 is NOT in the set
- `Switch 2 = 1` $\iff$ Item 2 is in the set

```
Items:        [Date (3), Cherry (2), Banana (1), Apple (0)]
Your Cart:    {Apple, Cherry}
Binary:       0b0101  =  5 (in decimal)
```

**Every set operation becomes a 1-clock-cycle CPU instruction:**
- Union ($A \cup B$): `mask_a | mask_b`
- Intersection ($A \cap B$): `mask_a & mask_b`
- Set Difference ($A \setminus B$): `mask_a & ~mask_b`
- Symmetric Diff ($A \mathbin{\Delta} B$): `mask_a ^ mask_b`
- Set Complement ($\overline{S}$): `mask ^ ((1 << n) - 1)`
- Disjoint ($A \cap B = \emptyset$): `(mask_a & mask_b) == 0`
- Subset ($A \subseteq B$): `(mask_a & mask_b) == mask_a`
- Smallest Element: `(mask & -mask).bit_length() - 1`
- Remove Smallest Element: `mask & (mask - 1)`
- Largest Element: `mask.bit_length() - 1`

---

### D. Submask Descent: `sub = (sub - 1) & mask`
Why does this formula visit every submask of `mask` in descending order without wasting time on invalid numbers?
1. `sub - 1` borrows from the lowest set bit, flipping it to `0` and turning all lower bits to `1`.
2. `& mask` immediately strips off any `1` bits that were not part of the original `mask`.
3. It steps directly to the next smaller valid subset in $O(1)$!

---

## 🎯 3. Pattern Decision Tree: "Which Pattern Do I Choose?"

```
                         What does the problem ask?
                                     │
       ┌─────────────────────────────┼─────────────────────────────┐
       ▼                             ▼                             ▼
Find the odd-one-out?         Generate all subsets?        Check shared characters?
(Pairs cancel / singles)       (Power Set / Flags)          (Letters a-z overlap)
       │                             │                             │
       ▼                             ▼                             ▼
  XOR Pattern                   Bit Masking                   Alphabet Mask
  • 1 unique: XOR all           • Loop mask in 0..2ⁿ-1        • mask |= 1 << (ch-'a')
  • 2 uniques: diff bit         • (mask >> i) & 1             • (m1 & m2) == 0
  • 1 unique (triples): mod 3   (LC 78: Subsets)              (LC 318: Word Lengths)
  (LC 136, 260, 137)
```

---

## 🛠️ 4. Quick Implementation Templates

### 1. Find Single Number (LC 136)
```python
def single_number(nums: list[int]) -> int:
    xor = 0
    for x in nums:
        xor ^= x
    return xor
```

### 2. Find Two Unique Numbers (LC 260)
```python
def single_number_iii(nums: list[int]) -> list[int]:
    xor_all = 0
    for x in nums:
        xor_all ^= x

    diff = xor_all & (-xor_all)  # Lowest differing bit
    a = b = 0
    for x in nums:
        if x & diff:
            a ^= x
        else:
            b ^= x
    return [a, b]
```

### 3. Generate All Subsets (LC 78)
```python
def get_subsets(nums: list[int]) -> list[list[int]]:
    n = len(nums)
    return [[nums[i] for i in range(n) if (mask >> i) & 1] for mask in range(1 << n)]
```

### 4. Character Disjoint Check (LC 318)
```python
def share_no_letters(w1: str, w2: str) -> bool:
    m1 = sum(1 << (ord(c) - ord('a')) for c in set(w1))
    m2 = sum(1 << (ord(c) - ord('a')) for c in set(w2))
    return (m1 & m2) == 0
```

---

## ⚠️ 5. Top 3 Traps to Avoid

1. **Operator Precedence Trap**:
   `==`, `!=`, `<`, `>` have **higher precedence** than `&`, `|`, `^`.
   ```python
   if mask & (1 << i) != 0:   # BUG! Evaluates as mask & ((1 << i) != 0)
   if (mask >> i) & 1:        # CORRECT! Shift first, test with 1
   ```
2. **Negative Integer Sign Trap**:
   Python integers have arbitrary precision. `~x` is `-(x + 1)`, not a 32-bit inverted mask!
   To invert a subset within $n$ items, always use `mask ^ ((1 << n) - 1)`.
3. **Power Set Size Limit**:
   $2^{20} \approx 10^6$ (fast, $<0.1$s).
   $2^{30} \approx 10^9$ (**TLE / Memory Limit Exceeded**). Never generate subsets if $n > 22$!

---

## ⚡ 6. Quick Active Recall Quiz (Test Yourself!)

*Before opening `03_Usage`, answer these 5 quick questions:*

1. **What is `x ^ x ^ y ^ z ^ y`?**
   <details><summary>Reveal Answer</summary><code>z</code> (All identical pairs <code>x^x = 0</code> and <code>y^y = 0</code> cancel out, leaving only <code>z</code>).</details>

2. **If `a ^ b = 6` (`0110₂`), what is the lowest differing bit?**
   <details><summary>Reveal Answer</summary><code>6 & -6 = 2</code> (<code>0010₂</code>, which is bit 1).</details>

3. **How do you generate an empty set mask vs a full set mask of 4 items?**
   <details><summary>Reveal Answer</summary>Empty: <code>0</code>. Full: <code>(1 << 4) - 1 = 15</code> (<code>0b1111</code>).</details>

4. **Two words have masks `0b1001` and `0b0110`. Do they share any characters?**
   <details><summary>Reveal Answer</summary>No! <code>0b1001 & 0b0110 = 0b0000 == 0</code>, so they are completely disjoint.</details>

5. **A string has bitmask `0b0100`. Can it be rearranged into a palindrome?**
   <details><summary>Reveal Answer</summary>Yes! <code>0b0100.bit_count() = 1</code>. A palindrome can have at most one odd-frequency character.</details>

