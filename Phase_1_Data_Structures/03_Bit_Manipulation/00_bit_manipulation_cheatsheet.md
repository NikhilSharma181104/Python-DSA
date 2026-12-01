# ⚡ The Ultimate Bit Manipulation Cheatsheet: Zero to Mastery

> **How to use this cheatsheet**: This document consolidates every concept, hardware intuition, operator trick, algorithm, and problem pattern across the entire Bit Manipulation curriculum into a **single, continuous progression** — from absolute machine foundations to competitive-level dynamic programming and interview patterns.

---

## 🧭 Road to Mastery: The Conceptual Spectrum

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│ LEVEL 1: Hardware Foundations & Representation (Two's Complement, Sign Bits, Python Quirks)      │
│                                    ▼                                                             │
│ LEVEL 2: The 15 Atomic Bit Tricks (Set, Clear, Toggle, LSB, Powers of 2/4, Parity)               │
│                                    ▼                                                             │
│ LEVEL 3: Core Problem Patterns (XOR Cancellation, Bucketing, Full 17-Op Set Bitmasks)            │
│                                    ▼                                                             │
│ LEVEL 4: Applied Mechanics & Range Techniques (Prefix XOR, Math Mod-4, Bitwise Add/Divide/Pow)   │
│                                    ▼                                                             │
│ LEVEL 5: Advanced Competitive Algorithms (Binary Tries, Gosper's Hack, SOS DP, Bitmask DP)       │
│                                    ▼                                                             │
│ LEVEL 6: Interview Diagnostic Decision Tree, Common Pitfalls & Master Reference Table            │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 1. Machine Foundations & The Mental Model

Every piece of data in modern computing reduces to a sequence of high-voltage (`1`) and low-voltage (`0`) states.

### Binary Positional Weight
In base 10, each digit is a power of 10 ($10^0, 10^1, 10^2$). In base 2, each digit is a power of 2:
$$\text{Value} = \sum_{i=0}^{k-1} b_i \cdot 2^i = (b_3 \cdot 8) + (b_2 \cdot 4) + (b_1 \cdot 2) + (b_0 \cdot 1)$$

```
Bit Index (i):    7    6    5    4    3    2    1    0
Power of 2:     128   64   32   16    8    4    2    1
------------------------------------------------------
Binary 13:        0    0    0    0    1    1    0    1  -> 8 + 4 + 1 = 13
```

---

### Two's Complement: How Negative Numbers Live in Silicon

To avoid having separate hardware circuits for addition and subtraction, computers represent negative numbers using **Two's Complement**:
$$\mathbf{-n = \sim n + 1} \quad \iff \quad \mathbf{\sim n = -(n + 1)}$$

```
Step 1: Write positive 5 (8-bit)        ->  0000 0101
Step 2: Invert all bits (~5)            ->  1111 1010
Step 3: Add 1                           ->  1111 1011  (= -5 in decimal)
```

#### Why is `~5 == -6` and not `-5`?
- Since `0` takes up the non-negative slot `0000 0000` (whose bitwise inversion is `1111 1111` = `-1`), every inverted positive number is offset by 1 into the negatives:
  $$\sim 0 = -1, \quad \sim 1 = -2, \quad \sim 5 = -(5 + 1) = \mathbf{-6}$$

#### How the CPU Knows Signed vs Unsigned (No Tags in Silicon!)
In memory, `1111 1111` is just 8 physical switches. The CPU does not store "signed" or "unsigned" tags in RAM:
- As **unsigned** (`uint8`): `1111 1111` = $128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = \mathbf{255}$.
- As **signed** (`int8`): Leftmost bit has negative weight ($-2^7 = -128$): $-128 + 127 = \mathbf{-1}$.
- **Hardware magic**: The identical silicon circuit (`ADD`) computes $255 + 1 = 0$ (overflow) and $-1 + 1 = 0$! Only conditional comparisons use different CPU instructions (`JB` for unsigned vs `JL` for signed).

---

### Python-Specific Quirks (Crucial for Interviews)

Unlike C++ or Java where `int` is fixed at 32 or 64 bits, **Python integers have arbitrary precision** (infinite virtual sign bits):
1. **Simulating 32-bit integers**:
   ```python
   # Mask with 32 ones to simulate 32-bit unsigned overflow:
   MASK_32 = 0xFFFFFFFF
   val_32 = n & MASK_32

   # Convert back to Python signed 32-bit integer:
   if val_32 > 0x7FFFFFFF:
       val_32 = ~(val_32 ^ MASK_32)
   ```
2. **Negative string formatting**:
   `bin(-5)` returns `'-0b101'`. To inspect real two's complement bits, mask first:
   ```python
   bin(-5 & 0xFF)  # '0b11111011' (8-bit view)
   ```
3. **String $\leftrightarrow$ Binary Conversions**:
   ```python
   s = bin(13)[2:]       # Integer to clean binary string: '1101'
   n = int("1101", 2)    # Binary string to integer: 13
   fmt = f"{13:08b}"     # Padded 8-bit string: '00001101'
   ```

---

### The 6 Bitwise Operators at a Glance

| Operator | Syntax | Truth Condition | Example ($5 = 0101_2, 3 = 0011_2$) |
|---|---|---|---|
| **AND** | `a & b` | $1$ only if **both** bits are $1$ | `5 & 3 = 0001₂` ($1$) |
| **OR** | `a \| b` | $1$ if **at least one** bit is $1$ | `5 \| 3 = 0111₂` ($7$) |
| **XOR** | `a ^ b` | $1$ if bits are **different** (addition mod 2) | `5 ^ 3 = 0110₂` ($6$) |
| **NOT** | `~a` | Inverts all bits ($= -(a + 1)$) | `~5 = -6` |
| **Left Shift** | `a << k` | Shift bits left by $k$ (multiply by $2^k$) | `5 << 1 = 1010₂` ($10$) |
| **Right Shift** | `a >> k` | Shift bits right by $k$ (floor divide by $2^k$) | `5 >> 1 = 0010₂` ($2$) |

> [!WARNING]
> **Operator Precedence Trap**: Bitwise operators have **lower precedence** than comparison operators (`==`, `!=`, `<`, `>`).
> Always parenthesize your bit checks:
> ```python
> if (mask >> i) & 1 == 1:   # CORRECT
> if mask >> i & 1 == 1:     # DANGEROUS / BUG-PRONE
> ```

---

## 2. The 15 Atomic Bit Tricks (The Micro-Formulas)

These 15 micro-operations run in a single CPU cycle ($O(1)$) and form the foundation of all advanced bit manipulation algorithms.

| # | Goal | Python Formula | Step-by-Step Numerical Example |
|---|---|---|---|
| **1** | **Check if bit $i$ is set** | `(n >> i) & 1` | `n=5 (101₂), i=2`: `(5 >> 2) & 1 = 1 & 1` $\rightarrow$ **1** (Set) |
| **2** | **Set bit $i$ (turn ON)** | `n \| (1 << i)` | `n=5 (101₂), i=1`: `5 \| (1 << 1) = 101₂ \| 010₂` $\rightarrow$ **7** (`111₂`) |
| **3** | **Clear bit $i$ (turn OFF)** | `n & ~(1 << i)` | `n=7 (111₂), i=1`: `7 & ~(1 << 1) = 111₂ & ~010₂` $\rightarrow$ **5** (`101₂`) |
| **4** | **Toggle bit $i$ (flip)** | `n ^ (1 << i)` | `n=5 (101₂), i=1`: `5 ^ (1 << 1) = 101₂ ^ 010₂` $\rightarrow$ **7** (`111₂`) |
| **5** | **Check Even / Odd** | `(n & 1) == 1` | `5 & 1 = 1` (**Odd**); `12 & 1 = 0` (**Even**) |
| **6** | **Check Power of 2** | `n > 0 and (n & (n - 1)) == 0` | `n=8 (1000₂)`: `8 & 7 = 1000₂ & 0111₂` $\rightarrow$ **0** (True) |
| **7** | **Check Power of 4** | `n > 0 and (n & (n - 1)) == 0 and (n & 0xAAAAAAAA) == 0` | Set bit only at even indices: `16 (10000₂)` (True), `8 (1000₂)` (False) |
| **8** | **Isolate Lowest Set Bit (LSB)** | `n & (-n)` | `n=12 (1100₂)`: `12 & (-12) = 1100₂ & 0100₂` $\rightarrow$ **4** (`0100₂`) |
| **9** | **Clear Lowest Set Bit** | `n & (n - 1)` | `n=12 (1100₂)`: `12 & 11 = 1100₂ & 1011₂` $\rightarrow$ **8** (`1000₂`) |
| **10** | **Set Rightmost Unset Bit** | `n \| (n + 1)` | `n=5 (101₂)`: `5 \| 6 = 101₂ \| 110₂` $\rightarrow$ **7** (`111₂`) |
| **11** | **Count Set Bits (Brian Kernighan)** | Loop `n &= n - 1` or `n.bit_count()` | Loops exactly $k$ times where $k = \text{popcount}(n)$ |
| **12** | **Check Alternating Bits** | `x = n ^ (n >> 1); (x & (x + 1)) == 0` | `n=10 (1010₂)`: `10 ^ 5 = 1111₂`; `15 & 16` $\rightarrow$ **0** (True) |
| **13** | **Swap Without Temp Variable** | `a ^= b; b ^= a; a ^= b` | Self-canceling XOR algebra swaps $a$ and $b$ in-place |
| **14** | **Multiply / Floor-Divide by $2^k$** | `n << k` / `n >> k` | `5 << 2 = 20`; `20 >> 2 = 5` |
| **15** | **Generate Mask of $k$ Ones** | `(1 << k) - 1` | `k=3`: `(1 << 3) - 1 = 8 - 1` $\rightarrow$ **7** (`0b111`) |

---

## 3. Core Problem-Solving Patterns

### Pattern A: The XOR Cancellation Principle
Because XOR is commutative, associative, and satisfies $x \oplus x = 0$ and $x \oplus 0 = x$:
$$(a \oplus b \oplus c \oplus a \oplus b) = (a \oplus a) \oplus (b \oplus b) \oplus c = 0 \oplus 0 \oplus c = \mathbf{c}$$

#### 1. Single Number I ([LC 136](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/01_Easy/01_single_number.py))
Every element appears twice except one. XOR all items:
```python
def single_number(nums: list[int]) -> int:
    res = 0
    for x in nums:
        res ^= x
    return res  # O(n) time, O(1) space
```

#### 2. Two Unique Numbers via Diff-Bit Partition ([LC 260](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/02_single_number_iii.py))
All numbers appear twice except $a$ and $b$.
1. `xor_all = a ^ b`. Since $a \neq b$, `xor_all != 0`.
2. Find any differing bit using LSB: `diff = xor_all & (-xor_all)`.
3. Partition the array into two buckets: numbers with `num & diff != 0` and numbers with `num & diff == 0`.
4. XORing each bucket separately cancels pairs, leaving $a$ and $b$!
```python
def single_number_iii(nums: list[int]) -> list[int]:
    xor_all = 0
    for x in nums:
        xor_all ^= x
    diff = xor_all & (-xor_all)  # lowest differing bit
    a = b = 0
    for x in nums:
        if x & diff:
            a ^= x
        else:
            b ^= x
    return [a, b]  # O(n) time, O(1) space
```

#### 3. Single Number II: Triples via Bit-Counting Modulo 3 ([LC 137](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/01_single_number_ii.py))
Every element appears 3 times except one.
- Sum up bit $i$ across all numbers.
- Any bit contributed by triplets sums to a multiple of 3.
- $\text{sum}_i \pmod 3$ recovers bit $i$ of the unique number!

#### 4. Total Hamming Distance ([LC 477](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/03_Hard/02_total_hamming_distance.py))
Instead of comparing all $O(n^2)$ pairs, compute **column-by-column**:
- At bit $i$, suppose $k$ numbers have a `1` bit, and $(n - k)$ numbers have a `0` bit.
- Every pair of `(1, 0)` contributes $1$ to the total Hamming distance.
- Total distance contributed by bit $i = k \times (n - k)$. Sum across all 32 bits in $O(32n) = O(n)$ time!

---

### Pattern B: The Bitmask as an Algebraic Set

A standard integer is a collection of boolean switches. Bit $i = 1$ means element $i$ is in the set; bit $i = 0$ means it is absent.

```
Universe:  [Apple (0), Banana (1), Cherry (2), Date (3)]
Cart:      {Apple, Cherry}  ->  Bit 0=1, Bit 1=0, Bit 2=1, Bit 3=0
Binary:    0b0101  =  Decimal 5
```

#### Complete 17-Operation Master Set Table

| Set Operation | Mathematical Symbol | Bitwise Formula | Explanation |
|---|---|---|---|
| **Empty Set** | $\emptyset$ | `0` | All switches OFF |
| **Universal Set ($n$ items)**| $U$ | `(1 << n) - 1` | All $n$ switches ON |
| **Membership Check** | $i \in S$ | `(mask >> i) & 1` | Shift bit $i$ to position 0 and test |
| **Add Element** | $S \cup \{i\}$ | `mask \| (1 << i)` | Turn switch $i$ ON |
| **Remove Element** | $S \setminus \{i\}$ | `mask & ~(1 << i)` | Turn switch $i$ OFF |
| **Toggle Element** | $S \oplus \{i\}$ | `mask ^ (1 << i)` | Flip switch $i$ |
| **Cardinality (Size)** | $\|S\|$ | `mask.bit_count()` | Count total set bits ($1$s) |
| **Union** | $A \cup B$ | `mask1 \| mask2` | Items in $A$ or $B$ |
| **Intersection** | $A \cap B$ | `mask1 & mask2` | Items in both $A$ and $B$ |
| **Set Difference** | $A \setminus B$ | `mask1 & ~mask2` | In $A$ but NOT in $B$ |
| **Symmetric Difference** | $A \Delta B$ | `mask1 ^ mask2` | In $A$ or $B$, but not both |
| **Disjoint Check** | $A \cap B = \emptyset$ | `(mask1 & mask2) == 0` | True if they share NO elements |
| **Subset Check** | $A \subseteq B$ | `(mask1 & mask2) == mask1` | All elements of $A$ are in $B$ |
| **Set Complement** | $\overline{S} = U \setminus S$ | `mask ^ ((1 << n) - 1)` | Flip all elements within universe |
| **Smallest Element Index** | $\min(S)$ | `(mask & -mask).bit_length() - 1` | Index of lowest set bit |
| **Remove Smallest Element** | $S \setminus \{\min(S)\}$ | `mask & (mask - 1)` | Clears lowest set bit |
| **Largest Element Index** | $\max(S)$ | `mask.bit_length() - 1` | Index of highest set bit |

#### Real-World Applications of Bitmasks:
1. **Power Set Enumeration ([LC 78](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/03_subsets.py))**:
   Iterate `mask` from $0$ to $2^n - 1$. If `(mask >> i) & 1`, include element $i$.
2. **Alphabet Mask for Disjoint Strings ([LC 318](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/08_maximum_product_word_lengths.py))**:
   Represent letters `'a'-'z'` in a 26-bit integer: `mask |= 1 << (ord(c) - ord('a'))`.
   Check if two words share any letter in $O(1)$ single CPU cycle: `(mask1 & mask2) == 0`.
3. **Palindrome Permutation Parity ([LC 266](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/02_Patterns/02_Bit_Masking/00_pattern_explanation.md#3-oddeven-frequency-parity-palindrome-permutation))**:
   Toggle char bit: `mask ^= 1 << (ord(c) - ord('a'))`. Valid palindrome $\iff$ `mask.bit_count() <= 1`.

---

### Pattern C: Submask Descent (`sub = (sub - 1) & mask`)

To loop over **all subsets of a specific mask** without checking every number from $0$ to $2^n$:

```python
sub = mask
while sub:
    # process sub (guaranteed to be a valid submask)
    sub = (sub - 1) & mask
# sub == 0 is the empty subset
```
**Why this works**: `sub - 1` borrows from the lowest set bit, turning it to $0$ and all lower bits to $1$. Then `& mask` instantly strips away any bits that were not in the original mask!
- Enumerates all $2^k$ submasks in strictly descending order.
- Total time to enumerate all submasks for all masks of size $n$: $\sum_{k=0}^n \binom{n}{k} 2^k = \mathbf{3^n}$ (crucial for DP).

---

## 4. Applied Range Techniques & Bitwise Arithmetic

### The Modulo-4 Range XOR Engine
Consecutive integers $1$ to $N$ follow a strict 4-cycle XOR pattern:
$$\bigoplus_{i=1}^N i = \begin{cases} N & \text{if } N \pmod 4 == 0 \\ 1 & \text{if } N \pmod 4 == 1 \\ N + 1 & \text{if } N \pmod 4 == 2 \\ 0 & \text{if } N \pmod 4 == 3 \end{cases}$$

#### $O(1)$ Range XOR Query $[L, R]$:
Because $x \oplus x = 0$, the range XOR of any interval $[L, R]$ is computed in $O(1)$ time and $O(1)$ space without loops or arrays:
$$\text{XOR}(L \dots R) = \text{XOR}(1 \dots R) \oplus \text{XOR}(1 \dots L - 1)$$

---

### Prefix XOR: Subarrays & Ranges

Prefix XOR is the bitwise twin of Prefix Sums:
$$\text{prefix}[i] = \text{nums}[0] \oplus \text{nums}[1] \dots \oplus \text{nums}[i - 1], \quad \text{prefix}[0] = 0$$
$$\mathbf{\text{XOR}(\text{nums}[l \dots r]) = \text{prefix}[r + 1] \oplus \text{prefix}[l]}$$

1. **Subarray XOR Queries ([LC 1310](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/03_Prefix_XOR/01_prefix_xor.py#L114-L125))**:
   Answer any range query $[l, r]$ in $O(1)$ after $O(n)$ prefix preprocessing.
2. **Subarrays with XOR equal to $k$**:
   Condition $\text{prefix}[r + 1] \oplus \text{prefix}[l] = k \iff \text{prefix}[l] = \text{prefix}[r + 1] \oplus k$.
   Maintain a frequency hash map of prefix XORs; lookup `count[current_xor ^ k]` in $O(1)$.
3. **Equal XOR Halves / Triplets ([LC 1442](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/03_Prefix_XOR/01_prefix_xor.py#L167-L194))**:
   $a == b \iff a \oplus b = 0$. Finding triplets where two halves have equal XOR simplifies to finding subarrays whose total XOR is $0$. Any such subarray $[i \dots k]$ gives $k - i$ valid split points!

---

### Bitwise Arithmetic Without Standard Operators

#### 1. Sum of Two Integers ([LC 371](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/04_sum_of_two_integers.py))
Simulate digital half-adders with full 32-bit two's complement masking:
```python
def get_sum(a: int, b: int) -> int:
    MASK = 0xFFFFFFFF   # 32-bit mask to simulate overflow
    MAX  = 0x7FFFFFFF   # max positive 32-bit signed

    while b & MASK:
        carry = ((a & b) << 1) & MASK
        a     = (a ^ b) & MASK
        b     = carry

    # If a > MAX, restore negative sign in 32-bit two's complement
    return a if a <= MAX else ~(a ^ MASK)
```

#### 2. Divide Two Integers Without `/`, `*`, or `%` ([LC 29](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/10_divide_two_integers.py))
Exponential bit-shift subtraction:
```python
def divide(dividend: int, divisor: int) -> int:
    INT_MAX, INT_MIN = 2**31 - 1, -2**31
    if dividend == INT_MIN and divisor == -1:
        return INT_MAX

    negative = (dividend < 0) ^ (divisor < 0)
    a, b = abs(dividend), abs(divisor)
    quotient = 0

    for k in range(31, -1, -1):
        if (b << k) <= a:
            a -= (b << k)
            quotient += (1 << k)

    result = -quotient if negative else quotient
    return min(INT_MAX, max(INT_MIN, result))
```

#### 3. Binary Exponentiation: Fast Power $x^n$ ([LC 50](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/11_pow_x_n_binary_exponentiation.py))
Every power $n$ can be decomposed into sum of powers of 2 (its binary set bits):
$$x^{13} = x^{1101_2} = x^8 \cdot x^4 \cdot x^1$$
```python
def my_pow(x: float, n: int) -> float:
    if n < 0: x, n = 1 / x, -n
    ans = 1.0
    while n:
        if n & 1: ans *= x  # if current bit is 1, multiply into answer
        x *= x              # square the base
        n >>= 1             # shift to next bit
    return ans              # O(log n) time, O(1) space
```

#### 4. Bitwise AND of Numbers Range $[m, n]$ ([LC 201](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/07_bitwise_and_range.py))
Any bit that flips between $m$ and $n$ becomes `0` in the AND product.
The answer is simply the **common binary prefix** of $m$ and $n$:
```python
def range_bitwise_and(m: int, n: int) -> int:
    while n > m:
        n &= n - 1  # clear lowest set bit until within range of m
    return n
```

---

## 5. Advanced Competitive Algorithms

### 1. Gosper's Hack: Combinations of Size $k$
Generates all $\binom{n}{k}$ masks of exactly $k$ set bits in **$O(1)$ amortized time per state**, completely skipping the other $2^n - \binom{n}{k}$ non-matching numbers:
```python
def gospers_hack(k: int, n: int):
    mask = (1 << k) - 1
    limit = 1 << n
    while mask < limit:
        yield mask
        c = mask & -mask                      # isolate lowest set bit
        r = mask + c                          # ripple carry flips block of 1s
        mask = (((r ^ mask) >> 2) // c) | r   # re-insert leftover 1s at LSB
```

---

### 2. Binary Trie for Maximum XOR ([LC 421](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/06_maximum_xor_two_numbers.py) & [LC 1707](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/03_Hard/01_reverse_bits_hard.py))
Given numbers, find $\max(x \oplus y)$:
- Build a binary Trie storing the 30-bit binary representations of all numbers.
- For any query $x$: at each bit $b$ (from MSB down to LSB), greedily try to traverse the branch with bit $1 - b$ (the opposite bit).
- If the opposite bit branch exists, take it and append a `1` to the XOR result; otherwise, take the matching branch.
- **Time Complexity**: $O(30 \cdot N) = O(N)$ time instead of naive $O(N^2)$!
- **Offline Queries (LC 1707)**: When queries have upper bounds $m_i$, sort both `nums` and queries by $m_i$, dynamically inserting elements into the Trie before querying.

---

### 3. SOS DP (Sum Over Subsets)
Given an array $f$ of size $2^n$, compute for every mask:
$$\text{dp}[\text{mask}] = \sum_{\text{sub} \subseteq \text{mask}} f[\text{sub}]$$
- **Naive Submask Loop**: $O(3^n)$ — too slow for $n \ge 18$.
- **SOS DP (Hypercube DP)**: Computes all sums in **$O(n \cdot 2^n) = O(N \log N)$**:
```python
def sum_over_subsets(f: list[int]) -> list[int]:
    dp = f[:]
    n = (len(dp) - 1).bit_length()  # dimension
    for i in range(n):
        for mask in range(len(dp)):
            if mask & (1 << i):
                dp[mask] += dp[mask ^ (1 << i)]  # add submask without bit i
    return dp
```

---

### 4. Bitmask Dynamic Programming ([LC 1879](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/03_Hard/03_minimum_xor_sum_assignment.py))
Used when assigning $n$ items where $n \le 20$:
- `dp[mask]` = minimum cost when the subset of items encoded by `mask` has been assigned to the first $\text{popcount}(\text{mask})$ elements.
- **Transition**:
  $$i = \text{mask.bit\_count}() - 1$$
  $$\text{dp}[\text{mask}] = \min_{\text{bit } j \text{ in mask}} \Big(\text{dp}[\text{mask} \oplus (1 \ll j)] + (\text{nums1}[i] \oplus \text{nums2}[j])\Big)$$
- Time Complexity: $O(n \cdot 2^n)$ vs $O(n!)$ brute force.

---

### 5. Interview Special: Binary Powerset Target Matching ([Infosys SP/DSE Pattern](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/05_interview/00_explanation.md))
A classic interview question combining base conversion, bit string manipulation, and powersets:
1. Given integer `num = 11`, convert to binary string: `"1011"` ($L = 4$).
2. Use an integer mask `0 .. 2^L - 1` to generate all $2^L$ character subsets.
3. Convert each generated subset string back to decimal via `int(s, 2)`.
4. Count how many subsets equal the specified `target`.
```python
def count_binary_subsets_matching_target(num: int, target: int) -> int:
    bit_str = bin(num)[2:]
    L = len(bit_str)
    count = 0
    for mask in range(1 << L):
        chars = [bit_str[i] for i in range(L) if (mask >> i) & 1]
        val = int("".join(chars), 2) if chars else 0
        if val == target:
            count += 1
    return count
```

---

## 6. Interview Decision Matrix & Master Complexity Table

### Problem Diagnostic Flowchart: "Which Bit Tool Do I Reach For?"

```mermaid
flowchart TD
    Start["What does the problem ask?"] --> Q1["Pairs / Parity / Duplicates"]
    Start --> Q2["Subsets & Combinations"]
    Start --> Q3["Intervals & Ranges"]
    Start --> Q4["Bitwise Arithmetic"]
    Start --> Q5["Optimization / Maximum XOR"]

    Q1 --> A1["Single Number (Pairs): XOR all elements"]
    Q1 --> A2["Two Uniques: Partition by diff bit (xor_all & -xor_all)"]
    Q1 --> A3["Triples: Count bits modulo 3"]

    Q2 --> B1["All 2ⁿ Subsets: Loop mask in range(1 << n)"]
    Q2 --> B2["Subsets of a Mask: sub = (sub - 1) & mask"]
    Q2 --> B3["Subsets of Size k: Gosper's Hack"]

    Q3 --> C1["Subarray XOR: Prefix XOR (prefix[r+1] ^ prefix[l])"]
    Q3 --> C2["Range XOR 1 to N: Modulo 4 pattern"]
    Q3 --> C3["Subarrays XOR = k: Prefix XOR Hash Map"]

    Q4 --> D1["Addition: Half-adder loop (a ^ b, (a & b) << 1)"]
    Q4 --> D2["Division: Exponential shift (divisor << k)"]
    Q4 --> D3["Power: Binary Exponentiation (n & 1, x *= x)"]

    Q5 --> E1["Pairwise Max XOR: 30-bit Binary Trie"]
    Q5 --> E2["Bounded Max XOR: Offline Query Sorting + Trie"]
    Q5 --> E3["Assignment DP: Bitmask DP dp[mask]"]
```

---

### Master Complexity & Local Solution Index

| Problem | LeetCode # | Time Complexity | Space Complexity | Core Technique | Local Solution File |
|---|---|---|---|---|---|
| **Single Number** | [LC 136](https://leetcode.com/problems/single-number/) | $O(n)$ | $O(1)$ | `res ^= x` (Pairs cancel) | [`01_single_number.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/01_Easy/01_single_number.py) |
| **Number of 1 Bits** | [LC 191](https://leetcode.com/problems/number-of-1-bits/) | $O(k)$ | $O(1)$ | `n &= n - 1` (Brian Kernighan) | [`02_number_of_1_bits.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/01_Easy/02_number_of_1_bits.py) |
| **Reverse Bits** | [LC 190](https://leetcode.com/problems/reverse-bits/) | $O(32) = O(1)$ | $O(1)$ | 32-cycle shift and OR | [`03_reverse_bits.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/01_Easy/03_reverse_bits.py) |
| **Power of Two** | [LC 231](https://leetcode.com/problems/power-of-two/) | $O(1)$ | $O(1)$ | `n > 0 and (n & (n - 1)) == 0` | [`04_power_of_two.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/01_Easy/04_power_of_two.py) |
| **Counting Bits** | [LC 338](https://leetcode.com/problems/counting-bits/) | $O(n)$ | $O(n)$ | `dp[i] = dp[i >> 1] + (i & 1)` | [`05_counting_bits.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/01_Easy/05_counting_bits.py) |
| **Power of Four** | [LC 342](https://leetcode.com/problems/power-of-four/) | $O(1)$ | $O(1)$ | Power of 2 & `(n & 0xAAAAAAAA) == 0` | [`01_bit_checks.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/02_Bit_Checks/01_bit_checks.py#L94-L105) |
| **Alternating Bits** | [LC 693](https://leetcode.com/problems/binary-number-with-alternating-bits/) | $O(1)$ | $O(1)$ | `x = n ^ (n >> 1); (x & (x+1)) == 0` | [`01_bit_checks.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/02_Bit_Checks/01_bit_checks.py#L142-L155) |
| **Single Number II** | [LC 137](https://leetcode.com/problems/single-number-ii/) | $O(32n) = O(n)$ | $O(1)$ | Bit counting modulo 3 | [`01_single_number_ii.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/01_single_number_ii.py) |
| **Single Number III** | [LC 260](https://leetcode.com/problems/single-number-iii/) | $O(n)$ | $O(1)$ | Diff bit bucket `(a^b) & -(a^b)` | [`02_single_number_iii.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/02_single_number_iii.py) |
| **Subsets (Power Set)**| [LC 78](https://leetcode.com/problems/subsets/) | $O(n \cdot 2^n)$ | $O(n \cdot 2^n)$ | Bitmask range `0 .. 2^n - 1` | [`03_subsets.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/03_subsets.py) |
| **Subsets II** | [LC 90](https://leetcode.com/problems/subsets-ii/) | $O(n \log n + n \cdot 2^n)$ | $O(n \cdot 2^n)$ | Sorting & canonical tuple hashing | [`01_subset_enumeration.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/01_Subset_via_Bits/01_subset_enumeration.py#L158-L178) |
| **Sum of Two Integers**| [LC 371](https://leetcode.com/problems/sum-of-two-integers/) | $O(32) = O(1)$ | $O(1)$ | Half-adder with `0xFFFFFFFF` mask | [`04_sum_of_two_integers.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/04_sum_of_two_integers.py) |
| **UTF-8 Validation** | [LC 393](https://leetcode.com/problems/utf-8-validation/) | $O(n)$ | $O(1)$ | High-bit masks (`>> 7`, `>> 5`, `>> 4`) | [`05_utf8_validation.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/05_utf8_validation.py) |
| **Bitwise AND of Range**| [LC 201](https://leetcode.com/problems/bitwise-and-of-numbers-range/) | $O(\log n)$ | $O(1)$ | Common binary prefix: `n &= n - 1` | [`07_bitwise_and_range.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/07_bitwise_and_range.py) |
| **Max Word Product** | [LC 318](https://leetcode.com/problems/maximum-product-of-word-lengths/) | $O(NL + N^2)$ | $O(N)$ | 26-bit letter masks: `(m1 & m2) == 0` | [`08_maximum_product_word_lengths.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/08_maximum_product_word_lengths.py) |
| **Gray Code** | [LC 89](https://leetcode.com/problems/gray-code/) | $O(2^n)$ | $O(2^n)$ | Gray code formula: `i ^ (i >> 1)` | [`09_gray_code.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/09_gray_code.py) |
| **Divide Two Integers**| [LC 29](https://leetcode.com/problems/divide-two-integers/) | $O(\log^2 n)$ | $O(1)$ | Exponential shift: `divisor << k` | [`10_divide_two_integers.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/10_divide_two_integers.py) |
| **Fast Power ($x^n$)** | [LC 50](https://leetcode.com/problems/powx-n/) | $O(\log n)$ | $O(1)$ | Binary exponentiation: `n & 1`, `n >>= 1` | [`11_pow_x_n_binary_exponentiation.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/11_pow_x_n_binary_exponentiation.py) |
| **Subset XOR Sum** | [LC 1863](https://leetcode.com/problems/sum-of-all-subset-xor-totals/) | $O(n)$ | $O(1)$ | Bit contribution: `reduce(or_, nums) << (n-1)` | [`01_subset_enumeration.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/01_Subset_via_Bits/01_subset_enumeration.py#L222-L235) |
| **Max OR Subsets** | [LC 2044](https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/) | $O(n \cdot 2^n)$ | $O(1)$ | Precompute array OR, filter masks | [`01_subset_enumeration.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/01_Subset_via_Bits/01_subset_enumeration.py#L237-L268) |
| **Palindrome Permutation**| [LC 266](https://leetcode.com/problems/palindrome-permutation/) | $O(L)$ | $O(1)$ | Parity bit toggle & `mask.bit_count() <= 1` | [`01_bit_masking.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/02_Patterns/02_Bit_Masking/01_bit_masking.py#L182-L198) |
| **Max XOR Two Numbers**| [LC 421](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | $O(30n) = O(n)$ | $O(30n)$ | 30-bit Binary Trie with opposite walk | [`06_maximum_xor_two_numbers.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/06_maximum_xor_two_numbers.py) |
| **Max XOR Bounded Query**| [LC 1707](https://leetcode.com/problems/maximum-xor-with-an-element-from-array/) | $O((n+q)\log M)$| $O(n \log M)$| Offline query sorting + dynamic Trie insert | [`01_reverse_bits_hard.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/03_Hard/01_reverse_bits_hard.py) |
| **Total Hamming Distance**| [LC 477](https://leetcode.com/problems/total-hamming-distance/) | $O(32n) = O(n)$ | $O(1)$ | Column-wise product: `ones * (n - ones)` | [`02_total_hamming_distance.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/03_Hard/02_total_hamming_distance.py) |
| **Subarray XOR Queries**| [LC 1310](https://leetcode.com/problems/xor-queries-of-a-subarray/) | $O(n + q)$ | $O(n)$ | Prefix XOR array: `pre[r+1] ^ pre[l]` | [`01_prefix_xor.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/03_Prefix_XOR/01_prefix_xor.py#L114-L125) |
| **Equal XOR Triplets** | [LC 1442](https://leetcode.com/problems/count-triplets-that-can-form-two-arrays-of-equal-xor/) | $O(n^2)$ | $O(n)$ | `pre[k+1] ^ pre[i] == 0` yields $k - i$ | [`01_prefix_xor.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/03_Prefix_XOR/01_prefix_xor.py#L167-L194) |
| **Wonderful Substrings**| [LC 1915](https://leetcode.com/problems/number-of-wonderful-substrings/) | $O(10n)$ | $O(2^{10})$ | 10-bit prefix parity: check `cur` & `cur^(1<<k)`| [`04_find_xor_beauty_array.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/03_Hard/04_find_xor_beauty_array.py#L33-L62) |
| **XOR Beauty of Array**| [LC 2527](https://leetcode.com/problems/find-xor-beauty-of-array/) | $O(n)$ | $O(1)$ | Symmetry reduction: simplifies to XOR all | [`04_find_xor_beauty_array.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/03_Hard/04_find_xor_beauty_array.py#L65-L83) |
| **Minimum XOR Sum DP** | [LC 1879](https://leetcode.com/problems/minimum-xor-sum-of-two-arrays/) | $O(n \cdot 2^n)$ | $O(2^n)$ | Bitmask DP assignment: `dp[mask]` | [`03_minimum_xor_sum_assignment.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/03_Hard/03_minimum_xor_sum_assignment.py) |
| **Binary Powerset Target**| Infosys SP | $O(L \cdot 2^L)$ | $O(2^L)$ | `bin()` $\to$ mask enumeration $\to$ `int(s, 2)` | [`01_binary_powerset_target.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/05_interview/01_binary_powerset_target.py) |

---

### ⚠️ Top 5 Interview Pitfalls & Traps to Avoid

1. **Missing Operator Parentheses**:
   Bitwise operators have lower priority than comparison operators. Always write `if (n & 1) == 1:` instead of `if n & 1 == 1:`.
2. **Signed 32-bit Integer Emulation in Python**:
   Python does not automatically overflow at $2^{31} - 1$. Always apply `& 0xFFFFFFFF` when emulating hardware adders or bitwise 2's complement logic (e.g., LC 371).
3. **Negative Numbers with `bin()`**:
   `bin(-1)` in Python outputs `'-0b1'`, NOT `'0b11111111'`. If you need raw two's complement bits, format with `bin(n & 0xFFFFFFFF)`.
4. **Infinite Loops in Submask Descent**:
   The formula `sub = (sub - 1) & mask` will loop infinitely if written `while sub >= 0:` because `(0 - 1) & mask` wraps right back to `mask`! Always terminate on `while sub:` and handle the empty subset `0` outside the loop.
5. **Zero Handling in Bit Tricks**:
   Tricks like Power of 2 (`(n & (n - 1)) == 0`) evaluate to `0` when $n = 0$, falsely reporting `True`. Always guard with `n > 0`.
