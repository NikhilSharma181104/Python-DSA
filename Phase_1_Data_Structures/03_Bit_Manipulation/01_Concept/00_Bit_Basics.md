# Bit Manipulation - Fundamentals

## What is Bit Manipulation?

Operating directly on the binary representation of integers using
**bitwise operators**. Bit manipulation is fast (single CPU instruction),
memory-efficient, and expressive for problems involving sets, flags,
or mathematical tricks.

---

## Binary Representation

```
Decimal  Binary (8-bit)
  0      0000 0000
  1      0000 0001
  5      0000 0101
 13      0000 1101
255      1111 1111
 -1      1111 1111  (two's complement, all bits set)
```

**Two's complement** (how negative numbers are stored):
```
-n = ~n + 1   (flip all bits, add 1)
-5 = ~5 + 1 = 1111...1010 + 1 = 1111...1011
```

### How the Machine Distinguishes Positive vs Negative

1. **The Most Significant Bit (MSB) / Sign Bit:**
   - In a fixed-width integer (e.g., 8-bit, 32-bit, 64-bit), the **leftmost bit (MSB)** indicates the sign:
     - `0` → **Positive or zero** (`>= 0`)
     - `1` → **Negative** (`< 0`)

2. **Context Matters (Signed vs Unsigned):**
   - Memory and registers only store raw bits-the hardware doesn't tag them as positive or negative.
   - The computer relies on the **data type / CPU instruction** (e.g., signed vs unsigned comparison/arithmetic) to interpret the bits:
     - As **unsigned** (`uint8`): `1111 1111` = `255`
     - As **signed** (`int8`): `1111 1111` = `-1`

3. **Decoding Negative Numbers (When MSB is `1`):**
   - **Method 1 (Reverse Two's Complement):**
     Invert all bits and add 1 (`~x + 1`) to find the magnitude, then attach the negative sign:
     - Given 8-bit: `1111 1011`
     - Invert: `0000 0100`
     - Add 1: `0000 0101` (`5`)
     - Result: **`-5`**
   - **Method 2 (Negative Weight of MSB):**
     In an $n$-bit signed number, the MSB has a negative weight ($-2^{n-1}$), while all other bits have positive weights:
     - 8-bit `1111 1011` = $(-1 \times 2^7) + 64 + 32 + 16 + 8 + 2 + 1 = -128 + 123 = \mathbf{-5}$

#### Deep Dive: How Does the CPU Distinguish `1111 1111` (255 vs -1)?

In silicon, `1111 1111` is just 8 high-voltage switches. Memory holds **no tags** stating whether a value is signed or unsigned. The distinction is made entirely by **which CPU instructions** the compiler chooses:

| Operation | Unsigned (`uint8` = `255`) | Signed (`int8` = `-1`) | How CPU Decides |
|:---|:---|:---|:---|
| **Comparison (`x < 10`)** | `JB` *(Jump if Below)*<br>Evaluates to **False** (`255 < 10`) | `JL` *(Jump if Less)*<br>Evaluates to **True** (`-1 < 10`) | Unsigned checks **Carry Flag (CF)**;<br>Signed checks **Sign (SF)** & **Overflow (OF)** flags. |
| **Widening (8-bit $\rightarrow$ 32-bit)** | **Zero-Extension** (`MOVZX`):<br>`0000...11111111` (= 255) | **Sign-Extension** (`MOVSX`):<br>`1111...11111111` (= -1) | Unsigned pads higher bits with `0`s;<br>Signed replicates the MSB (`1`). |
| **Division (`x / 2`)** | `DIV` instruction:<br>`255 / 2 = 127` | `IDIV` instruction:<br>`-1 / 2 = 0` | Different CPU opcodes for signed vs unsigned division. |
| **Addition (`x + 1`)** | `ADD` instruction:<br>`255 + 1 = 0` *(overflows)* | `ADD` instruction:<br>`-1 + 1 = 0` | **Same circuit!** Two's complement allows one single adder hardware for both. |



---

## Bitwise Operators

| Operator | Symbol | Description | Example |
|----------|--------|-------------|---------|
| AND | `&` | 1 only if BOTH bits are 1 | `5 & 3 = 1` |
| OR  | `\|` | 1 if EITHER bit is 1 | `5 \| 3 = 7` |
| XOR | `^` | 1 if bits are DIFFERENT | `5 ^ 3 = 6` |
| NOT | `~` | Flip all bits | `~5 = -6` |
| Left Shift  | `<<` | Multiply by 2ⁿ | `5 << 1 = 10` |
| Right Shift | `>>` | Divide by 2ⁿ (floor) | `5 >> 1 = 2` |

```
  5 = 0101
  3 = 0011
  --------
5&3 = 0001 = 1
5|3 = 0111 = 7
5^3 = 0110 = 6
 ~5 = ...11111010 = -6  (two's complement)
```

### Why is `~5 = -6` (and not `-5`)?

1. **Step-by-Step Bit Trace (8-bit):**
   - Write 5 in binary: `0000 0101`
   - Invert all bits (`~5`): `1111 1010`
   - Leftmost bit is `1` (negative). To find its magnitude, reverse Two's Complement:
     - Flip bits: `0000 0101`
     - Add 1: `0000 0110` (`6` in decimal)
   - Combine with sign: **`-6`**

2. **The Algebraic Formula:**
   - Definition of Two's Complement: $-n = \sim n + 1$
   - Rearrange for $\sim n$: $\mathbf{\sim n = -(n + 1)}$
   - Plug in $5$: $\sim 5 = -(5 + 1) = \mathbf{-6}$

3. **Intuition (The Zero Offset):**
   - Since `0` occupies a non-negative binary slot (`~0 = -1`), all inverted positive numbers are shifted by 1 in the negatives:
     - `~0 = -1`
     - `~1 = -2`
     - `~2 = -3`
     - `...`
     - `~5 = -6`

---

## Essential Bit Tricks

**Variable Legend:**
- `n`: The target integer number.
- `i`: The 0-based index of the bit (from right to left, where the rightmost bit is index 0).
- `k`: The number of positions or bits.
- `a`, `b`: Variables to swap.

| Operation | Code | Notes | Step-by-Step Example |
|---|---|---|---|
| Check if bit i is set | `(n >> i) & 1` | Returns 0 or 1 | `n=5 (101₂), i=2`: `(5 >> 2) & 1` → `001₂ & 001₂` → **`1`** (Set) |
| Set bit i | `n \| (1 << i)` | Force bit i to 1 | `n=5 (101₂), i=1`: `5 \| (1 << 1)` → `101₂ \| 010₂` → `111₂` → **`7`** |
| Clear bit i | `n & ~(1 << i)` | Force bit i to 0 | `n=5 (101₂), i=2`: `5 & ~(1 << 2)` → `101₂ & ~100₂` → `101₂ & 011₂` → `001₂` → **`1`** |
| Toggle bit i | `n ^ (1 << i)` | Flip bit i | `n=5 (101₂), i=1`: `5 ^ (1 << 1)` → `101₂ ^ 010₂` → `111₂` → **`7`** |
| Check even/odd | `n & 1` | 0=even, 1=odd | `n=5`: `5 & 1` → `101₂ & 001₂` → **`1` (Odd)** *(if 4: `100₂ & 001₂` → `0` Even)* |
| Check power of 2 | `n > 0 and (n & (n-1)) == 0` | Power of 2 has exactly 1 bit set | `n=4`: `4 & (4 - 1)` → `4 & 3` → `100₂ & 011₂` → `000₂` → **`0` (True)** |
| Lowest set bit (LSB) | `n & (-n)` | Isolates the rightmost 1 bit | `n=6`: `6 & (-6)` → `0110₂ & 1010₂` → `0010₂` → **`2`** |
| Clear lowest set bit | `n & (n-1)` | Removes the rightmost 1 bit | `n=6`: `6 & (6 - 1)` → `6 & 5` → `0110₂ & 0101₂` → `0100₂` → **`4`** |
| Set rightmost unset bit | `n \| (n + 1)` | Turn lowest 0 bit into 1 | `n=5 (101₂)`: `5 \| 6` → `101₂ \| 110₂` → `111₂` → **`7`** |
| Count set bits | `bin(n).count('1')` | Or Brian Kernighan's algo | `n=5 (101₂)`: Kernighan: `5 & 4 = 4 (100₂)` → `4 & 3 = 0` → **`2 bits`** |
| Multiply by 2ᵏ | `n << k` | Shift left k positions | `n=5, k=2`: `5 << 2` → `000101₂ << 2` → `010100₂` → **`20`** ($5 \times 2^2$) |
| Divide by 2ᵏ (floor) | `n >> k` | Shift right k positions | `n=20, k=2`: `20 >> 2` → `010100₂ >> 2` → `000101₂` → **`5`** ($\lfloor 20 / 2^2 \rfloor$) |
| Swap without temp | `a^=b; b^=a; a^=b` | XOR swap | `a=5 (101₂), b=3 (011₂)`: `a=5^3=6 (110₂)` → `b=6^3=5 (101₂)` → `a=6^5=3 (011₂)` → **`a=3, b=5`** |

---

## XOR Properties (Critical for Interviews)

```
n ^ 0  = n          (XOR with 0: identity)
n ^ n  = 0          (XOR with itself: zero)
n ^ ~0 = ~n         (XOR with all 1s: flip all bits)
XOR is commutative: a ^ b = b ^ a
XOR is associative: (a^b)^c = a^(b^c)
```

**Consequence:** XORing all numbers in a list where every number appears twice
leaves only the number that appears once.

---

## Bit Patterns to Know

| Pattern | Formula | Description | Step-by-Step Example |
|---|---|---|---|
| **All 1s in $k$ bits** | `(1 << k) - 1` | Mask of $k$ consecutive ones | `k=4`: `1 << 4 = 16 (10000₂)` → `16 - 1` → **`15 (0b1111)`** |
| **Extract lower $k$ bits of $n$** | `n & ((1 << k) - 1)` | Isolates last $k$ bits of $n$ (zeros higher bits) | `n=29 (11101₂), k=3`: Mask = `(1<<3)-1 = 7 (00111₂)` → `29 & 7` → **`5 (00101₂)`** |
| **$i$-th bit mask** | `1 << i` | Only the bit at index $i$ is 1 | `i=3`: `1 << 3` → **`8 (1000₂)`** *(Used to test, set, or toggle bit 3)* |
| **Highest bit (MSB) of $n$** | `1 << (n.bit_length() - 1)` | Largest power of $2 \le n$ (for $n > 0$) | `n=13 (1101₂)`: `len = 4` → `1 << (4-1) = 1 << 3` → **`8 (1000₂)`** |

---

## Python-Specific Notes

- Python integers have **arbitrary precision** - no 32-bit overflow.
- `~n` in Python = `-(n+1)` (two's complement behaviour).
- Use `n & 0xFFFFFFFF` to simulate 32-bit unsigned arithmetic.
- `bin(n)` returns `'-0b...'` for negative numbers! For 32-bit two's complement, use `bin(n & 0xFFFFFFFF)`.
- `int('1010', 2)` converts binary string to integer.

---

## Files in This Section

| File | Content |
|------|---------|
| `01_base_conversions.py` | Binary, Octal, Hex representations and conversions |
| `02_bitwise_operators.py` | All 6 operators with visual traces |
| `03_bit_tricks.py` | Essential single-line tricks with proofs |
