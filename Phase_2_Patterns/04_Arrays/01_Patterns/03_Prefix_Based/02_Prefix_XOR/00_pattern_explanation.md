# Prefix XOR Pattern — Complete Guide ⭐⭐⭐

A definitive, comprehensive guide to mastering the **Prefix XOR** pattern in arrays and bit manipulation. Learn the algebraic properties of the bitwise XOR operator, range queries, hash-map-assisted subarray counting, and global cancellation techniques.

---

## 1. What is Prefix XOR?

**Prefix XOR** is the bitwise analogue of Prefix Sum. Instead of accumulating arithmetic sums ($+$), we accumulate bitwise XOR operations ($\oplus$) from the beginning of the array.

Given an array `arr` of length $n$:
$$\text{prefix\_xor}[i] = \text{arr}[0] \oplus \text{arr}[1] \oplus \dots \oplus \text{arr}[i-1]$$

```text
Original Array:
Index:          0       1       2       3       4
Binary:       [ 100₂   010₂    010₂    110₂    100₂ ]
Decimal (arr):[  4,     2,      2,      6,      4   ]

Prefix XOR Array (1-indexed, size n + 1):
Index:          0       1       2       3       4       5
Prefix XOR:   [  0,     4,      6,      4,      2,      6   ]
                ▲       ▲       ▲       ▲       ▲       ▲
              base    4^0     4^2     6^2     4^6     2^4
```

### The Big O Advantage:
- **Brute Force Range XOR:** Evaluating the XOR of all elements from $L$ to $R$ takes **$O(R - L + 1) = O(n)$** time.
- **Prefix XOR Range Query:** With an $O(n)$ precomputation pass, any range XOR query takes **$O(1)$ constant time**.

---

## 2. Fundamental Algebraic Properties of XOR ($\oplus$)

Prefix XOR algorithms rely entirely on 4 mathematical properties of bitwise XOR:

```text
1. Identity:            x ^ 0 = x
2. Self-Inverse:        x ^ x = 0        (Any number XORed with itself cancels to 0)
3. Commutativity:       a ^ b = b ^ a    (Order does not matter)
4. Associativity:       (a ^ b) ^ c = a ^ (b ^ c) (Grouping does not matter)
```

### The Rearrangement / Inversion Theorem ⭐
In arithmetic algebra:
$$A - B = C \iff A = B + C$$

In XOR algebra, **XOR is its own inverse operation**:
$$\mathbf{A \oplus B = C \iff A \oplus C = B \iff B \oplus C = A}$$

#### Mathematical Proof:
$$A \oplus B = C$$
XOR both sides with $B$:
$$(A \oplus B) \oplus B = C \oplus B$$
Using associativity and self-inverse ($B \oplus B = 0$):
$$A \oplus (B \oplus B) = C \oplus B$$
$$A \oplus 0 = C \oplus B \implies \mathbf{A = C \oplus B}$$

This algebraic symmetry is what makes Prefix XOR with a Hash Map virtually identical to Prefix Sum with a Hash Map!

---

## 3. Why Range XOR Cancels Automatically

To find the XOR sum of elements from index $L$ to index $R$:

$$\text{XOR}(L \dots R) = \text{prefix\_xor}[R + 1] \oplus \text{prefix\_xor}[L]$$

```text
Let prefix_xor[R+1] = (a[0] ^ a[1] ^ ... ^ a[L-1]) ^ (a[L] ^ ... ^ a[R])
Let prefix_xor[L]   = (a[0] ^ a[1] ^ ... ^ a[L-1])

When we XOR them together:
  prefix_xor[R+1] ^ prefix_xor[L]
= [ (a[0] ^ ... ^ a[L-1]) ^ (a[L] ^ ... ^ a[R]) ] ^ [ a[0] ^ ... ^ a[L-1] ]
= [ (a[0] ^ ... ^ a[L-1]) ^ (a[0] ^ ... ^ a[L-1]) ] ^ (a[L] ^ ... ^ a[R])
= 0 ^ (a[L] ^ ... ^ a[R])
= a[L] ^ ... ^ a[R]   ✅
```

Because every element before index $L$ appears **twice**, it completely cancels out to $0$!

---

## 4. The 2 Core Patterns in This Directory

```text
                           Prefix XOR Patterns
                                     │
         ┌───────────────────────────┴───────────────────────────┐
         ▼                                                       ▼
  1. Subarray XOR = K (HashMap)                           2. Parity Cancellation
  (Prefix XOR + Frequency Map)                           (Global XOR Accumulator)
  • Find subarrays where XOR equals K                     • Every number appears twice except one
  • Look up (curr_xor ^ K)                                • O(1) space cancellation
  • Interview Classic / GFG                               • LeetCode 136 (Single Number)
```

---

## 5. Pattern 1: Count Subarrays with XOR Equal to $K$

### Problem Objective
Given an array of integers `arr` and an integer `k`, count the total number of contiguous subarrays having bitwise XOR equal to `k`.

### The Derivation
Let $P[j]$ be the prefix XOR up to index $j$. A subarray from index $i$ to $j$ has XOR:
$$P[j] \oplus P[i - 1] = K$$

By the Inversion Theorem, XOR both sides with $K$:
$$(P[j] \oplus P[i - 1]) \oplus K = K \oplus K$$
$$P[j] \oplus K \oplus P[i - 1] = 0$$
$$\mathbf{P[i - 1] = P[j] \oplus K}$$

**Interpretation:**
At current index $j$ with cumulative prefix XOR $P[j]$:
> *"How many times in the past has a prefix XOR equal to `P[j] ^ k` occurred?"*

### Why We Initialize `seen = {0: 1}`
An empty prefix has an XOR sum of `0` before any elements are processed.
If a subarray starting at index `0` has XOR equal to $K$, then:
$$\text{needed} = P[j] \oplus K = K \oplus K = 0$$
Without `{0: 1}` stored upfront, any valid subarray starting at index `0` would be omitted!

### Step-by-Step Execution Walkthrough:
Let `arr = [4, 2, 2, 6, 4]`, `k = 6`
Initialize: `xor_val = 0`, `count = 0`, `seen = {0: 1}`

| Index ($j$) | `val` | `xor_val` (Binary) | `needed = xor ^ k` | `seen.get(needed)` | `count` Updated | `seen` Map After Step | Subarrays Found |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Start** | — | $0$ (`000₂`) | — | — | 0 | `{0: 1}` | — |
| **0** | `4` | $4$ (`100₂`) | $4 \oplus 6 = 2$ | 0 | 0 | `{0: 1, 4: 1}` | — |
| **1** | `2` | $6$ (`110₂`) | $6 \oplus 6 = \mathbf{0}$ | **1** | **1** | `{0: 1, 4: 1, 6: 1}` | `arr[0..1] = [4, 2]` |
| **2** | `2` | $4$ (`100₂`) | $4 \oplus 6 = 2$ | 0 | 1 | `{0: 1, 4: 2, 6: 1}` | — |
| **3** | `6` | $2$ (`010₂`) | $2 \oplus 6 = \mathbf{4}$ | **2** | **3** | `{0: 1, 4: 2, 6: 1, 2: 1}` | `arr[1..3] = [2, 2, 6]`, `arr[3..3] = [6]` |
| **4** | `4` | $6$ (`110₂`) | $6 \oplus 6 = \mathbf{0}$ | **1** | **4** | `{0: 1, 4: 2, 6: 2, 2: 1}` | `arr[0..4] = [4, 2, 2, 6, 4]` |

Total subarrays with XOR = 6 $\implies \mathbf{4}$.

### Python Template:
```python
def count_subarrays_xor(arr: list[int], k: int) -> int:
    count = 0
    curr_xor = 0
    seen = {0: 1}  # prefix_xor -> frequency

    for num in arr:
        curr_xor ^= num
        needed = curr_xor ^ k
        count += seen.get(needed, 0)
        seen[curr_xor] = seen.get(curr_xor, 0) + 1

    return count
```

### Complexity:
- **Time Complexity:** $O(n)$ — Single linear pass with $O(1)$ hash map operations.
- **Space Complexity:** $O(n)$ — Auxiliary hash map storing at most $n + 1$ unique prefix XOR values.

---

## 6. Pattern 2: Global XOR Cancellation (Single Number)

### Problem Objective (LeetCode 136)
Given a non-empty array of integers `nums`, every element appears twice except for one. Find that single unique one in $O(n)$ time and **$O(1)$ extra space**.

### The Insight
Instead of allocating a frequency map ($O(n)$ space) or sorting the array ($O(n \log n)$ time), accumulate XOR across the entire array:

$$\text{Total XOR} = \text{nums}[0] \oplus \text{nums}[1] \oplus \dots \oplus \text{nums}[n-1]$$

Because XOR is commutative and associative, we can group all duplicate pairs together:
$$\text{Total XOR} = (\underbrace{a \oplus a}_{0}) \oplus (\underbrace{b \oplus b}_{0}) \oplus \dots \oplus \text{unique}$$
$$\text{Total XOR} = 0 \oplus 0 \oplus \dots \oplus \text{unique} = \mathbf{\text{unique}}$$

### Step-by-Step Walkthrough:
Let `nums = [4, 1, 2, 1, 2]`
```text
Accumulation:
Start:  result = 0
Step 1: result = 0 ^ 4 = 4
Step 2: result = 4 ^ 1 = 5
Step 3: result = 5 ^ 2 = 7
Step 4: result = 7 ^ 1 = 6  (1 cancels out with previous 1!)
Step 5: result = 6 ^ 2 = 4  (2 cancels out with previous 2!)

Final Result = 4
```

### Python Template:
```python
def single_number(nums: list[int]) -> int:
    unique = 0
    for num in nums:
        unique ^= num
    return unique
```

### Complexity:
- **Time Complexity:** $O(n)$ — Single traversal.
- **Space Complexity:** $O(1)$ — Only a single integer variable.

---

## 7. Master Comparison Table for Folder Problems

| File | Problem | Platform | Core Technique | Time | Space |
| :--- | :--- | :---: | :--- | :---: | :---: |
| **[01_count_subarrays_xor_k.py](./01_count_subarrays_xor_k.py)** | Count Subarrays with XOR Equal to K | GFG / LeetCode | Prefix XOR + Hash Map (`xor ^ k`) | $O(n)$ | $O(n)$ |
| **[02_single_number.py](./02_single_number.py)** | Single Number | LeetCode 136 (Easy) | Global XOR Parity Cancellation | $O(n)$ | $O(1)$ |

---

## 8. Common Traps & Pitfalls in XOR

1. **Python Operator Precedence Trap:**
   In Python, bitwise `^` has **lower precedence** than comparison operators (`==`, `!=`) and arithmetic operators (`+`, `-`):
   ```python
   # ❌ BUG: Evaluates as: curr_xor ^ (k == 0)
   if curr_xor ^ k == 0: ...

   # ✅ CORRECT: Wrap in parentheses
   if (curr_xor ^ k) == 0: ...
   ```
2. **Missing `{0: 1}` Base Case:**
   Always remember that the empty prefix before index 0 has an XOR value of `0`.
3. **Misapplying to "Appears Three Times":**
   Simple XOR cancellation only works for **even parity** ($2k$ occurrences cancel out, leaving the odd $1$). For elements appearing 3 times (e.g. LeetCode 137), simple XOR fails because $a \oplus a \oplus a = a$; that requires bit-counting per bit position.
