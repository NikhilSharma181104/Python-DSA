# Infosys Interview: Binary Power Set Target Matching

> **Role**: Infosys Specialist Programmer (SP) / Digital Specialist Engineer (DSE) Interview Question  
> **Topic**: Bit Manipulation + String Conversion + Power Set

---

## 1. Problem Statement

Given a positive integer `num` (e.g. `11`):
1. Convert `num` to its binary string representation (e.g. `11` $\rightarrow$ `"1011"`).
2. Generate the **power set** of all subsets of the binary digits:
   $$\{ \emptyset, \{1\}, \{0\}, \{1\}, \{1\}, \{1, 0\}, \{0, 1\}, \dots, \{1, 0, 1, 1\} \}$$
3. Each subset of digits is concatenated to form a new binary number (e.g., subset `{'1', '0', '1'}` forms `"101"` which equals decimal `5`).
4. Given a `target` integer, return the **count of subsets** whose decimal value satisfies the condition (`decimal_value == target`).

---

## 2. Step-by-Step Solution Breakdown

### Step 1: Base Conversion (Integer $\rightarrow$ Binary String)
Use Python's built-in `bin()` and strip the `'0b'` prefix:
```python
bit_str = bin(num)[2:]  # 11 -> '1011'
L = len(bit_str)        # 4
```

### Step 2: Generate the Power Set Using Bitmasking
Since the binary string has $L$ characters, there are exactly $2^L$ subsets.
We loop `mask` from `0` to `2^L - 1`:
```python
for mask in range(1 << L):
    # If bit i of mask is 1, pick bit_str[i]
    subset_chars = [bit_str[i] for i in range(L) if (mask >> i) & 1]
```

### Step 3: Base Conversion (Binary String $\rightarrow$ Decimal)
Convert the picked characters back to a decimal number using `int(s, 2)`:
```python
if not subset_chars:
    val = 0
else:
    val = int("".join(subset_chars), 2)
```

### Step 4: Compare Against Target
```python
if val == target:
    count += 1
```

---

## 3. Detailed Trace Table (`num = 11`, `target = 5`)

For `num = 11`, binary string is `'1011'` ($L = 4$). There are $2^4 = 16$ subsets:

| Mask (Binary) | Chosen Indices | Chosen Bits | Binary String | Decimal Value | Matches Target (5)? |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `0000` | `[]` | `[]` | `"0"` | `0` | ❌ |
| `0001` | `[0]` | `['1']` | `"1"` | `1` | ❌ |
| `0010` | `[1]` | `['0']` | `"0"` | `0` | ❌ |
| `0011` | `[0, 1]` | `['1', '0']` | `"10"` | `2` | ❌ |
| `0100` | `[2]` | `['1']` | `"1"` | `1` | ❌ |
| `0101` | `[0, 2]` | `['1', '1']` | `"11"` | `3` | ❌ |
| `0110` | `[1, 2]` | `['0', '1']` | `"01"` | `1` | ❌ |
| **`0111`** | **`[0, 1, 2]`** | **`['1', '0', '1']`** | **`"101"`** | **`5`** | ✅ **MATCH!** |
| `1000` | `[3]` | `['1']` | `"1"` | `1` | ❌ |
| `1001` | `[0, 3]` | `['1', '1']` | `"11"` | `3` | ❌ |
| `1010` | `[1, 3]` | `['0', '1']` | `"01"` | `1` | ❌ |
| **`1011`** | **`[0, 1, 3]`** | **`['1', '0', '1']`** | **`"101"`** | **`5`** | ✅ **MATCH!** |
| `1100` | `[2, 3]` | `['1', '1']` | `"11"` | `3` | ❌ |
| `1101` | `[0, 2, 3]` | `['1', '1', '1']` | `"111"` | `7` | ❌ |
| `1110` | `[1, 2, 3]` | `['0', '1', '1']` | `"011"` | `3` | ❌ |
| `1111` | `[0, 1, 2, 3]` | `['1', '0', '1', '1']` | `"1011"` | `11` | ❌ |

**Result**: Exactly **`2`** subsets evaluate to decimal **`5`** (`"101"` from indices `[0, 1, 2]` and `"101"` from indices `[0, 1, 3]`).

---

## 4. Complexity Analysis

- **Time Complexity**: $O(L \cdot 2^L)$ where $L = \text{number of bits}$.
  - For standard integers up to $10^9$, $L \le 30$.
  - For typical interview inputs ($L \le 16$), $2^{16} \approx 65,536$ operations, which finishes in **$< 0.01$ seconds**.
- **Space Complexity**: $O(L)$ to hold the characters of each subset.

---

## 5. Follow-ups to Discuss with Interviewer

1. **Empty Set**:
   - Does the empty set count as `0` or should it be ignored? (If ignored, start loop at `range(1, 1 << L)`).
2. **Duplicate Subsets**:
   - Do we count every combination of indices (giving count = 2 for target 5), or only unique subset values?
3. **Comparison Variants**:
   - Change `val == target` to `val <= target` or `val >= target` depending on the exact wording.

---

## 6. Code Implementation

| File | Content |
|---|---|
| [`01_binary_powerset_target.py`](file:///d:/Nikhil/Learning/03_Python%20+%20Backend/20_DSA/03_Bit_Manipulation/05_interview/01_binary_powerset_target.py) | Full solution with doctests and interactive trace table |

