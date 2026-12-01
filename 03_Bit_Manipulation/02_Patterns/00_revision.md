# ⚡ Bit Manipulation Fundamentals — Quick Revision Cheatsheet

> **Next-Day Prep**: Designed for rapid 5-minute active recall before diving into Core Patterns (`XOR Pattern`, `Bit Masking`). Covers fundamentals from `01_Concept`: [`00_Bit_Basics.md`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/01_Concept/01_Basics/00_Bit_Basics.md).

---

## 🚀 1. The 60-Second Flashcard Table

*Master these 15 one-liners — they form the foundation of all bit manipulation problems.*

| Goal | Operation | Python Formula | Step-by-Step Example |
|---|---|---|---|
| **Check bit $i$** | Shift right & test | `(n >> i) & 1` | `5 >> 2 & 1` $\rightarrow$ `101₂ >> 2 = 1 & 1 = 1` |
| **Set bit $i$** | OR with mask | `n \| (1 << i)` | `5 \| (1 << 1)` $\rightarrow$ `101₂ \| 010₂ = 111₂` (`7`) |
| **Clear bit $i$** | AND with inverted mask | `n & ~(1 << i)` | `7 & ~(1 << 1)` $\rightarrow$ `111₂ & ...1101₂ = 101₂` (`5`) |
| **Toggle bit $i$** | XOR with mask | `n ^ (1 << i)` | `5 ^ (1 << 1)` $\rightarrow$ `101₂ ^ 010₂ = 111₂` (`7`) |
| **Even or Odd** | Test LSB | `(n & 1) == 0` *(Even)* | `6 & 1 = 0` (Even), `7 & 1 = 1` (Odd) |
| **Power of 2 Check** | Clear only set bit | `n > 0 and (n & (n - 1)) == 0` | `8 & 7` $\rightarrow$ `1000₂ & 0111₂ = 0` (True) |
| **Isolate Lowest Set Bit** | Two's complement AND | `n & (-n)` | `12 & -12` $\rightarrow$ `1100₂ & ...0100₂ = 0100₂` (`4`) |
| **Clear Lowest Set Bit** | Subtract 1 AND | `n & (n - 1)` | `12 & 11` $\rightarrow$ `1100₂ & 1011₂ = 1000₂` (`8`) |
| **Set Rightmost Unset Bit** | Add 1 OR | `n \| (n + 1)` | `5 \| 6` $\rightarrow$ `101₂ \| 110₂ = 111₂` (`7`) |
| **Count Set Bits** | Kernighan / Built-in | `n.bit_count()` | `13.bit_count()` $\rightarrow$ `1101₂ = 3` |
| **Multiply by $2^k$** | Shift Left | `n << k` | `5 << 2 = 5 * 4 = 20` |
| **Divide by $2^k$ (floor)**| Shift Right | `n >> k` | `23 >> 2 = 23 // 4 = 5` |
| **Extract lower $k$ bits** | AND with all 1s mask | `n & ((1 << k) - 1)` | `29 & ((1 << 3) - 1)` $\rightarrow$ `29 & 7 = 5` |
| **Swap without temp** | XOR swap | `a ^= b; b ^= a; a ^= b` | Swaps $a$ and $b$ in-place |
| **Floor $\log_2(n)$** | Bit length minus 1 | `n.bit_length() - 1` | For $13 \implies 4 - 1 = 3$ |

---

## 🧠 2. The Mental Rules & "Why It Works"

### A. Why `n & (n - 1)` clears the rightmost `1`
Subtracting `1` from $n$ borrows from the lowest set bit:
- The lowest `1` flips to `0`.
- All trailing `0`s to its right flip to `1`s.
- All bits to its left remain completely untouched.
```
  n     =  1 1 0 1 0 0 0
  n - 1 =  1 1 0 0 1 1 1
-------------------------
n & (n-1)= 1 1 0 0 0 0 0   <-- Lowest 1 bit wiped clean!
```
> **Key Applications:**
> 1. **Power of 2 check:** A power of 2 has exactly one set bit. Clearing it leaves `0`.
> 2. **Brian Kernighan's Algorithm:** `while n: n &= (n - 1); count += 1` runs in $O(\text{set bits})$ instead of $O(32)$.

---

### B. Why `n & (-n)` isolates the rightmost `1`
In Two's Complement arithmetic, `-n = ~n + 1`:
- Inverting `~n` flips all bits.
- Adding `+1` causes a cascade of carries from the LSB until it hits the inverted lowest set bit (which flips back to `1`).
- All bits to the left remain inverted; all bits to the right remain `0`.
```
   n   =  1 1 0 1 0 0 0
  ~n   =  0 0 1 0 1 1 1
  -n   =  0 0 1 1 0 0 0   (~n + 1)
-------------------------
n & -n =  0 0 0 1 0 0 0   <-- Exactly the lowest set bit isolated!
```
> **Key Application:** Splitting numbers into two buckets in **Single Number III** (LC 260).

---

### C. Why `~n = -(n + 1)` (NOT Operator)
1. **Definition of Two's Complement:** $-x = \sim x + 1 \implies \sim x = -(x + 1)$.
2. **Intuition (The Zero Offset):** Binary registers represent $0$ as a non-negative number (`00000000`). When flipped (`11111111`), it maps to `-1`. Therefore, every positive inversion is shifted by 1 into negative territory:
   - `~0 = -1`
   - `~1 = -2`
   - `~5 = -6`

---

### D. Why `n | (n + 1)` sets the rightmost unset (0) bit
Adding `1` to $n$ carries into the rightmost `0`, turning it into a `1`, while clearing any trailing `1`s to `0`:
```
  n     =  1 0 1 0 0 1 1 1
  n + 1 =  1 0 1 0 1 0 0 0   (carries flip lowest 0 to 1)
---------------------------
n | (n+1)= 1 0 1 0 1 1 1 1   <-- Rightmost 0 bit is now 1!
```

---

## ⚡ 3. The 6 Operators & Truth Table

```
   A   B  |  A & B  |  A | B  |  A ^ B  |  ~A (1-bit)
  --------|---------|---------|---------|-------------
   0   0  |    0    |    0    |    0    |      1
   0   1  |    0    |    1    |    1    |      1
   1   0  |    0    |    1    |    1    |      0
   1   1  |    1    |    1    |    0    |      0
```

- `&` (AND) $\rightarrow$ **Filter/Mask**: 1 only if **both** are 1.
- `|` (OR) $\rightarrow$ **Accumulator/Setter**: 1 if **either** is 1.
- `^` (XOR) $\rightarrow$ **Difference/Toggle**: 1 if bits are **different**.
- `~` (NOT) $\rightarrow$ **Inversion**: Flips every bit (`-(n + 1)`).
- `<<` (Left Shift) $\rightarrow$ **Multiply**: `n << k` $= n \times 2^k$.
- `>>` (Right Shift) $\rightarrow$ **Floor Divide**: `n >> k` $= \lfloor n / 2^k \rfloor$.

---

## 🐍 4. Python-Specific Quirks & Cheats

### 1. Integer Bases & Conversion
```python
# Literals
0b101010  # Binary (42)
0o52      # Octal (42)
0x2A      # Hexadecimal (42)

# Convert integer to string
bin(42)   # '0b101010'
oct(42)   # '0o52'
hex(42)   # '0x2a'

# Formatting without prefix
f"{42:b}"     # '101010'
f"{42:08b}"   # '00101010' (zero-padded to 8 bits)

# String to decimal integer
int("101010", 2)  # 42
int("2A", 16)     # 42
```

### 2. The Negative Number Trap
> [!WARNING]
> Python has **arbitrary-precision integers** (infinite sign extension) and `bin(-5)` returns `'-0b101'` instead of Two's Complement!

To simulate 32-bit unsigned representation:
```python
val_32bit = n & 0xFFFFFFFF
print(f"{val_32bit:032b}")  # 32-bit binary representation
```

### 3. Built-in Bit Methods (Python 3.10+)
- `n.bit_count()`: Number of set bits (popcount). Much faster than `bin(n).count('1')`.
- `n.bit_length()`: Number of bits needed to represent $n$ in binary (excluding sign and leading zeros). e.g., `(5).bit_length() == 3`.

### 4. ASCII Case Manipulation
- Lowercase and uppercase ASCII characters differ by exactly **bit 5** (`32` or `' '`):
  - `'A'` = `65` = `01000001₂`
  - `'a'` = `97` = `01100001₂`
- **Uppercase to Lowercase:** `chr(ord(c) | 32)`
- **Lowercase to Uppercase:** `chr(ord(c) & ~32)`
- **Toggle Case:** `chr(ord(c) ^ 32)`

---

## ⚡ 5. Quick Active Recall Quiz (Test Yourself!)

*Before starting Core Pattern 1 (XOR) or Pattern 2 (Masking), answer these mental questions:*

1. **What is `x & (x - 1)` when `x = 16`?**
   <details><summary>Reveal Answer</summary><code>0</code> (Since 16 is a power of 2, clearing its only set bit leaves 0).</details>

2. **What does `1 << 5` evaluate to?**
   <details><summary>Reveal Answer</summary><code>32</code> ($2^5$).</details>

3. **How do you generate a bitmask of five 1s (`11111₂ = 31`)?**
   <details><summary>Reveal Answer</summary><code>(1 << 5) - 1</code></details>

4. **If `a ^ b = c`, what is `a ^ c`?**
   <details><summary>Reveal Answer</summary><code>b</code> (XOR cancellation property: <code>(a ^ b) ^ a = b</code>).</details>

5. **Why does `~(-1)` equal `0`?**
   <details><summary>Reveal Answer</summary><code>~n = -(n + 1)</code>. Here, <code>-(-1 + 1) = -0 = 0</code>.</details>

6. **How do you isolate the lowest set bit of `n = 20` (`10100₂`)?**
   <details><summary>Reveal Answer</summary><code>n & (-n) = 20 & -20 = 4</code> (<code>00100₂</code>).</details>

