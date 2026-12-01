# Core Pattern 2: Bit Masking

## What is it?

A **bitmask** uses the individual bits of an integer as a row of boolean flags (switches).
Instead of storing elements in a heavy Python `set` or list of booleans:
- **Bit $i = 1$**: Element $i$ is included / present / True.
- **Bit $i = 0$**: Element $i$ is excluded / absent / False.

Since a standard integer has 32 (or 64) bits, **one single integer can represent any subset of up to 32 items**.
All set operations (union, intersection, difference, membership check) turn into **$O(1)$ single-cycle CPU bitwise instructions** (`|`, `&`, `^`, `~`, `>>`).

---

## The Core Concept: Bits as Checkboxes

Think of an integer as a lightweight checklist:

```
Items Universe:  [Apple (0), Banana (1), Cherry (2), Date (3)]
My Cart:         Apple and Cherry

Item:            Date (3)   Cherry (2)   Banana (1)   Apple (0)
In Cart?            NO         YES           NO         YES
Bit Value:           0          1             0          1
-------------------------------------------------------------
Binary:          0b0101  =  Decimal 5
```

The integer `5` completely represents the set `{'Apple', 'Cherry'}`.

---

## Essential Bitmask Operations (Memorise These)

| Goal | Operation | Python Formula | Step-by-Step Example |
|---|---|---|---|
| **Empty set** | All switches OFF | `0` | `0b0000` = `{}` |
| **All $n$ items present** | All $n$ switches ON | `(1 << n) - 1` | $n=3 \implies 2^3 - 1 = 7$ (`0b111` = `{0, 1, 2}`) |
| **Check if item $i$ is in set** | Shift right & test | `(mask >> i) & 1` | `mask=5 (101₂), i=2`: `(5 >> 2) & 1 = 1` (Present) |
| **Add item $i$** | Turn ON bit $i$ | `mask \| (1 << i)` | `mask=5 (101₂), i=1`: `5 \| (1<<1) = 7 (111₂)` |
| **Remove item $i$** | Turn OFF bit $i$ | `mask & ~(1 << i)` | `mask=7 (111₂), i=1`: `7 & ~(1<<1) = 5 (101₂)` |
| **Toggle item $i$** | Flip bit $i$ | `mask ^ (1 << i)` | `mask=5 (101₂), i=1`: `5 ^ (1<<1) = 7 (111₂)` |
| **Count elements in set** | Count set bits | `mask.bit_count()` | `mask=5 (101₂)` $\implies$ `2` elements |
| **Combine sets (Union)** | Bitwise OR | `mask1 \| mask2` | `101₂ \| 010₂ = 111₂` (`{0,2} ∪ {1} = {0,1,2}`) |
| **Common items (Intersection)** | Bitwise AND | `mask1 & mask2` | `110₂ & 011₂ = 010₂` (`{1,2} ∩ {0,1} = {1}`) |
| **Set Difference ($A \setminus B$)** | In $A$ but NOT in $B$ | `mask1 & ~mask2` | $A=\{1,2\}$ (`0110₂`), $B=\{2,3\}$ (`1100₂`):<br>`0110₂ & ~1100₂ = 0010₂` $\rightarrow$ `{1}` |
| **Symmetric Diff ($A \mathbin{\Delta} B$)** | In $A$ or $B$, but NOT both | `mask1 ^ mask2` | $A=\{1,2\}$ (`0110₂`), $B=\{2,3\}$ (`1100₂`):<br>`0110₂ ^ 1100₂ = 1010₂` $\rightarrow$ `{1, 3}` |
| **Check if sets share no items** | Disjoint check | `(mask1 & mask2) == 0` | `100₂ & 011₂ == 0` (True, no common elements) |
| **Check if A is subset of B** | Subset check | `(mask1 & mask2) == mask1` | `010₂ & 110₂ == 010₂` (True, `{1} ⊆ {1,2}`) |
| **Set Complement ($\overline{S}$)** | Invert all $n$ items in universe | `mask ^ ((1 << n) - 1)` | $U=\{0..3\}$ (`1111₂`), $S=\{1,3\}$ (`1010₂`):<br>`1111₂ ^ 1010₂ = 0101₂` $\rightarrow$ `{0, 2}` |
| **Smallest Element in Set** | Index of lowest set bit | `(mask & -mask).bit_length() - 1` | $S=\{2,3\}$ (`1100₂` = 12):<br>`12 & -12 = 4 (0100₂)` $\rightarrow$ index **`2`** |
| **Remove Smallest Element** | Clear lowest set bit | `mask & (mask - 1)` | $S=\{2,3\}$ (`1100₂` = 12):<br>`12 & 11 = 1000₂` $\rightarrow$ `{3}` (removes 2) |
| **Largest Element in Set** | Index of highest set bit | `mask.bit_length() - 1` | $S=\{2,3\}$ (`1100₂` = 12):<br>`12.bit_length() - 1 = 4 - 1` $\rightarrow$ index **`3`** |

---

## Sub-Patterns

### 1. Generate All $2^n$ Subsets (Power Set)

An array of $n$ elements has exactly $2^n$ subsets.
Iterating an integer `mask` from `0` to `2^n - 1` naturally produces every possible subset:

```
nums = ['A', 'B', 'C']   (n = 3, masks 0 to 7)

mask  binary   subset
 0     000      []
 1     001      ['A']
 2     010      ['B']
 3     011      ['A', 'B']
 4     100      ['C']
 5     101      ['A', 'C']
 6     110      ['B', 'C']
 7     111      ['A', 'B', 'C']
```

For each `mask`, check each bit $i$ from $0$ to $n-1$:
If `(mask >> i) & 1 == 1`, include `nums[i]`.

---

### 2. Fast Character Disjoint Check (Alphabet Mask)

English lowercase letters `a`-`z` (26 letters) fit cleanly into a 26-bit integer:
- `'a'` maps to bit 0: `1 << 0`
- `'b'` maps to bit 1: `1 << 1`
- `'z'` maps to bit 25: `1 << 25`

**Formula for character `c`:** `1 << (ord(c) - ord('a'))`

#### Checking if two words share ANY common letter:
- Without bitmasks: $O(L_1 \times L_2)$ comparisons or set lookups.
- With bitmasks: **`mask1 & mask2 == 0`** checks letter overlap in **$O(1)$ single CPU cycle**!

---

### 3. Odd/Even Frequency Parity (Palindrome Permutation)

A string can be rearranged into a palindrome if and only if **at most one character has an odd count**.

Using a bitmask:
- Toggle bit on each character: `mask ^= (1 << (ord(c) - ord('a')))`
- Even frequency characters cancel out to `0` (`x ^ x = 0`).
- Odd frequency characters leave a `1` bit.
- Valid palindrome $\iff$ **`mask.bit_count() <= 1`** (or `mask & (mask - 1) == 0`).

---

### 4. Enumerate All Subsets of a Given Mask

If you have a specific mask (e.g. `0b0110` = elements `{1, 2}`), you can loop through all of its submasks without checking every number:

```python
sub = mask
while sub:
    # process `sub` — guaranteed to be a submask of `mask`
    sub = (sub - 1) & mask
# sub == 0 is the empty set
```

- `sub - 1` borrows from the lowest set bit.
- `& mask` filters out any bits outside the original mask.

---

## Template

```python
# 1. Enumerate all 2^n subsets (LeetCode 78)
def get_all_subsets(nums: list[int]) -> list[list[int]]:
    n = len(nums)
    result = []
    for mask in range(1 << n):
        subset = [nums[i] for i in range(n) if (mask >> i) & 1]
        result.append(subset)
    return result


# 2. Maximum product of word lengths (LeetCode 318)
def max_product_word_lengths(words: list[str]) -> int:
    masks = [0] * len(words)
    for i, word in enumerate(words):
        for ch in word:
            masks[i] |= 1 << (ord(ch) - ord('a'))

    best = 0
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            if masks[i] & masks[j] == 0:  # No shared characters!
                best = max(best, len(words[i]) * len(words[j]))
    return best


# 3. Check if characters can form a palindrome (LeetCode 266)
def can_permute_palindrome(s: str) -> bool:
    mask = 0
    for ch in s:
        mask ^= 1 << (ord(ch) - ord('a'))
    return mask.bit_count() <= 1
```

---

## Time & Space

| Technique / Problem | Time | Space | Notes |
|---|---|---|---|
| **Check / Set / Clear / Toggle bit** | $O(1)$ | $O(1)$ | Single hardware instruction |
| **All $2^n$ Subsets (LC 78)** | $O(n \cdot 2^n)$ | $O(n \cdot 2^n)$ | $2^n$ subsets, each of size up to $n$ |
| **Word Disjoint Check (LC 318)** | $O(N \cdot L + N^2)$ | $O(N)$ | $N$ words, length $L$, $O(1)$ pair comparisons |
| **Palindrome Parity Check (LC 266)**| $O(L)$ | $O(1)$ | Single pass over string of length $L$ |
| **Subsets of a Mask** | $O(2^k)$ | $O(1)$ extra | $k = \text{number of set bits in mask}$ |

---

## Related LeetCode Problems

| # | Problem | Difficulty | Key Concept | Local Solution File |
|---|---|---|---|---|
| 78 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | Full $2^n$ power set enumeration | [`03_subsets.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/03_subsets.py) |
| 266 | [Palindrome Permutation](https://leetcode.com/problems/palindrome-permutation/) | Easy | Frequency parity toggle & `mask.bit_count() <= 1` | - |
| 318 | [Maximum Product of Word Lengths](https://leetcode.com/problems/maximum-product-of-word-lengths/) | Medium | 26-bit letter masks & `(m1 & m2) == 0` | [`08_maximum_product_word_lengths.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/04_Problems/02_Medium/08_maximum_product_word_lengths.py) |
| 1461 | [Check If a String Contains All Binary Codes of Size K](https://leetcode.com/problems/check-if-a-string-contains-all-binary-codes-of-size-k/) | Medium | Rolling bitmask tracking $2^k$ seen codes | - |

---

## Future Advanced Topics (For Later in Your DSA Journey)

As you advance further down your DSA Roadmap, you will see bitmasking return in two advanced areas:
- **Topic 15 (Graphs)**: In **Multi-State BFS** (e.g. [LC 847](https://leetcode.com/problems/shortest-path-visiting-all-nodes/)), where graph states include visited nodes stored in a bitmask.
- **Topic 17 (Dynamic Programming)**: In **Bitmask DP** (e.g. Traveling Salesperson Problem), where subsets of processed items serve as DP table indices `dp[mask]`.

You do **not** need to worry about those right now. Master the core operations above first!

