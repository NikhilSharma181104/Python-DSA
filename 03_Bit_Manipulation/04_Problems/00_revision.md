# ⚡ Applied Usage Revision — Subsets, Bit Checks & Prefix XOR Cheatsheet

> **Next-Day Prep**: Designed for rapid 5-minute active recall before tackling LeetCode Problems in `04_Problems` (`01_Easy`, `02_Medium`, `03_Hard`). Covers applied techniques from `03_Usage`: [`01_Subset_via_Bits`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/01_Subset_via_Bits/00_pattern_explanation.md), [`02_Bit_Checks`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/02_Bit_Checks/00_pattern_explanation.md), and [`03_Prefix_XOR`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/03_Usage/03_Prefix_XOR/00_pattern_explanation.md).

---

## 🚀 1. The 60-Second Applied Usage Flashcard Table

| Problem / Technique | Category | Python Formula / Code | Step-by-Step Example |
|---|---|---|---|
| **Brian Kernighan** (popcount) | Bit Checks | `while n: n &= n - 1; count += 1` | `n=5 (101₂)` $\rightarrow$ `4 (100₂)` $\rightarrow$ `0` (runs in 2 steps, not 32) |
| **Counting Bits DP** (LC 338) | Bit Checks | `dp[i] = dp[i >> 1] + (i & 1)` | `dp[5] = dp[2] + 1` $\rightarrow$ `1 + 1 = 2` |
| **Power of 2 Check** (LC 231) | Bit Checks | `n > 0 and (n & (n - 1)) == 0` | `8 & 7 = 1000₂ & 0111₂ = 0` (True) |
| **Power of 4 Check** (LC 342) | Bit Checks | `is_pow2 and (n & 0xAAAAAAAA) == 0` | Powers of 4 have only even bit indices (0, 2, 4...) |
| **Floor $\log_2(n)$** | Bit Checks | `n.bit_length() - 1` | `13.bit_length() - 1 = 4 - 1 = 3` ($\lfloor \log_2(13) \rfloor = 3$) |
| **Nearest Power of 2 (Floor)**| Bit Checks | `1 << (n.bit_length() - 1)` | For $13 \implies 1 \ll 3 = 8$ |
| **All $2^n$ Subsets** (LC 78) | Subsets | `for mask in range(1 << n):` | Generates all $2^n$ combinations in $O(1)$ extra space |
| **Submasks of a Mask** | Subsets | `sub = (sub - 1) & mask` | Descends through all $2^{\text{popcount}}$ submasks |
| **Iterate Set Bits Only** | Subsets | `bit = m & -m; m &= m - 1` | Extracts set bits one by one without scanning 32 bits |
| **Range XOR Query** $[L..R]$ | Prefix XOR | `prefix[R + 1] ^ prefix[L]` | $O(1)$ range XOR after $O(N)$ precomputation |
| **Subarray XOR = $K$** | Prefix XOR | `ans += count[prefix_xor ^ K]` | Hash map of prefix frequencies (same as Subarray Sum = K) |
| **XOR Sum $1 \dots N$ in $O(1)$**| Prefix XOR | `[N, 1, N + 1, 0][N % 4]` | Sequence repeats every 4 integers |
| **Range XOR $L \dots R$ in $O(1)$**| Prefix XOR | `xor_sum(R) ^ xor_sum(L - 1)` | Math $O(1)$ without any arrays or loops |
| **Divide via Bit Shifts** (LC 29)| Bit Math | `if (b << k) <= a: a -= (b << k)` | Exponential subtraction in $O(32)$ time |
| **Fast Power $x^n$** (LC 50) | Bit Math | `if n & 1: ans *= x; x *= x; n >>= 1` | Binary exponentiation in $O(\log n)$ |

---

## 🧠 2. The Mental Blueprints & "Why It Works"

### A. Why Brian Kernighan Runs in $O(\text{set bits})$
Subtracting 1 from $n$ flips the lowest set bit to `0` and turns all trailing zeros to `1`.
When you compute `n & (n - 1)`:
- The lowest `1` bit is wiped clean to `0`.
- All bits to its left remain completely untouched.
- Therefore, each loop iteration **eliminates exactly one `1` bit**. If $n$ only has two `1`s (e.g., $101_2$), it terminates in 2 steps instead of 32!

---

### B. Counting Bits DP: `dp[i] = dp[i >> 1] + (i & 1)`
- `i >> 1` is simply $i // 2$ (the number $i$ with its last bit chopped off).
- Because `i >> 1 < i`, we have **already computed its set bit count**!
- The total set bits in $i$ is just whatever `i >> 1` had, plus `1` if $i$'s last bit (`i & 1`) was set.

```
Number 5 (101₂):
  5 >> 1 = 2 (10₂)   --> dp[2] = 1 bit
  5 & 1  = 1 (odd)   --> last bit is 1
  dp[5]  = dp[2] + 1 = 1 + 1 = 2 bits!
```

---

### C. Prefix XOR Cancellation: `prefix[R + 1] ^ prefix[L]`
Just like prefix sums use subtraction to isolate a range sum:
$$\text{sum}(L..R) = \text{prefix\_sum}[R + 1] - \text{prefix\_sum}[L]$$
Prefix XOR uses **self-inversion** ($x \oplus x = 0$):
$$\text{prefix}[R + 1] \oplus \text{prefix}[L] = (\underbrace{a_0 \oplus \dots \oplus a_{L-1}}_{\text{cancels to } 0} \oplus a_L \oplus \dots \oplus a_R) \oplus (a_0 \oplus \dots \oplus a_{L-1}) = a_L \oplus \dots \oplus a_R$$
It wipes out all elements before index $L$ in a single $O(1)$ operation!

---

### D. The Magic Modulo-4 Repeat Pattern for $1 \dots N$
Let's compute the cumulative XOR of integers starting from 1:

| $N$ | Value | Cumulative XOR | Pattern |
|:---:|:---:|:---:|:---:|
| 1 | `0001₂` | **`1`** | $N \pmod 4 == 1 \implies 1$ |
| 2 | `0010₂` | `1 ^ 2 = 3` | $N \pmod 4 == 2 \implies N + 1$ |
| 3 | `0011₂` | `3 ^ 3 = 0` | $N \pmod 4 == 3 \implies 0$ |
| 4 | `0100₂` | `0 ^ 4 = 4` | $N \pmod 4 == 0 \implies N$ |
| 5 | `0101₂` | `4 ^ 5 = 1` | $N \pmod 4 == 1 \implies 1$ |
| 6 | `0110₂` | `1 ^ 6 = 7` | $N \pmod 4 == 2 \implies N + 1$ |
| 7 | `0111₂` | `7 ^ 7 = 0` | $N \pmod 4 == 3 \implies 0$ |
| 8 | `1000₂` | `0 ^ 8 = 8` | $N \pmod 4 == 0 \implies N$ |

Notice how every block of 4 consecutive numbers cancels out! You can compute the XOR of **any range $[L, R]$ in $O(1)$** without any loops!

---

## 🎯 3. Problem Matcher: "I see X $\implies$ I use technique Y"

```
Problem Description Signal                   Go-To Technique
──────────────────────────────────────────   ───────────────────────────────────────
"Count 1 bits / Hamming weight"          ──► n.bit_count() or Brian Kernighan
"Count 1 bits for all i in [0..N]"        ──► dp[i] = dp[i >> 1] + (i & 1)
"Check if power of 2"                    ──► n > 0 and (n & (n - 1)) == 0
"Check if power of 4"                    ──► Power of 2 AND (n & 0xAAAAAAAA) == 0
"Find count of subarrays with XOR = K"   ──► Prefix XOR + Frequency Hash Map
"XOR of range [L..R] with huge L, R"     ──► O(1) Math XOR Pattern (N % 4)
"Generate all subsets / power set"       ──► for mask in range(1 << n)
"Divide without *, /, %"                 ──► Subtract (divisor << k) from k=31 down
"Calculate x^n fast"                     ──► Binary exponentiation (n & 1, x *= x)
```

---

## 🛠️ 4. Ready-to-Use Code Snippets

### 1. Subarray XOR Equals K
```python
from collections import defaultdict

def count_subarrays_with_xor_k(nums: list[int], k: int) -> int:
    prefix_count = defaultdict(int)
    prefix_count[0] = 1  # Empty prefix has XOR 0
    cur_xor = 0
    ans = 0

    for x in nums:
        cur_xor ^= x
        # If cur_xor ^ target = k  <=>  target = cur_xor ^ k
        ans += prefix_count[cur_xor ^ k]
        prefix_count[cur_xor] += 1

    return ans
```

### 2. $O(1)$ Range XOR $[L, R]$ (No Loops!)
```python
def xor_1_to_n(n: int) -> int:
    """XOR sum from 1 to n in O(1)."""
    rem = n % 4
    if rem == 0: return n
    if rem == 1: return 1
    if rem == 2: return n + 1
    return 0

def range_xor(l: int, r: int) -> int:
    """XOR sum of all numbers in range [l, r] in O(1)."""
    return xor_1_to_n(r) ^ xor_1_to_n(l - 1)
```

### 3. Binary Exponentiation ($x^n$ in $O(\log n)$)
```python
def fast_pow(x: float, n: int) -> float:
    if n < 0:
        x, n = 1.0 / x, -n
    ans = 1.0
    while n > 0:
        if n & 1:
            ans *= x
        x *= x
        n >>= 1
    return ans
```

---

## ⚡ 5. Quick Active Recall Quiz (Test Yourself!)

*Before opening `04_Problems`, answer these 5 quick questions:*

1. **How many iterations does Brian Kernighan take for `n = 40` (`0b00101000`)?**
   <details><summary>Reveal Answer</summary>Exactly 2 iterations (since 40 has only two <code>1</code> bits: 32 and 8).</details>

2. **If `dp[6] = 2` (`0110₂`), what is `dp[13]` (`1101₂`) using the counting bits DP relation?**
   <details><summary>Reveal Answer</summary><code>dp[13] = dp[13 >> 1] + (13 & 1) = dp[6] + 1 = 2 + 1 = 3</code>.</details>

3. **What is `n & 0xAAAAAAAA` used for?**
   <details><summary>Reveal Answer</summary>It checks if any bits are set at ODD positions (1, 3, 5, 7...). Used to distinguish powers of 4 from powers of 2.</details>

4. **If cumulative XOR up to $R$ is `A` and cumulative XOR up to $L-1$ is `B`, what is the XOR of subarray $[L..R]$?**
   <details><summary>Reveal Answer</summary><code>A ^ B</code> (XOR self-inverses and cancels everything before index L).</details>

5. **What is the XOR sum of numbers from 1 to 100?**
   <details><summary>Reveal Answer</summary><code>100</code>! Because <code>100 % 4 == 0</code>, which returns <code>N = 100</code>.</details>

