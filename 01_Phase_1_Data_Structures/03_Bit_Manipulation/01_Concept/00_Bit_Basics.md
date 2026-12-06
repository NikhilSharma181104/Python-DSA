# Bit Manipulation - Fundamentals

## Bit Manipulation Kya Hai?

Integers ki binary representation par directly **bitwise operators** se kaam karna hi bit manipulation hai. Yeh bahut fast hota hai (single CPU instruction), memory-efficient hai, aur sets, flags, ya mathematical tricks wale problems ke liye kaafi expressive hota hai.

---

## Binary Representation

```
Decimal  Binary (8-bit)
  0      0000 0000
  1      0000 0001
  5      0000 0101
 13      0000 1101
255      1111 1111
 -1      1111 1111  (two's complement, saare bits set hain)
```

**Two's complement** (negative numbers kaise store hote hain):
```
-n = ~n + 1   (saare bits flip karo, aur 1 add karo)
-5 = ~5 + 1 = 1111...1010 + 1 = 1111...1011
```

### Machine Positive aur Negative Mein Fark Kaise Karti Hai

1. **Most Significant Bit (MSB) / Sign Bit:**
   - Kisi fixed-width integer (jaise 8-bit, 32-bit, 64-bit) mein **sabse left wala bit (MSB)** sign batata hai:
     - `0` → **Positive ya zero** (`>= 0`)
     - `1` → **Negative** (`< 0`)

2. **Context Matter Karta Hai (Signed vs Unsigned):**
   - Memory aur registers sirf raw bits store karte hain—hardware unpar positive ya negative ka koi tag nahi lagata.
   - Computer **data type / CPU instruction** (jaise signed vs unsigned comparison/arithmetic) par depend karta hai ki un bits ko kaise samajhna hai:
     - **Unsigned** (`uint8`) ke roop mein: `1111 1111` = `255`
     - **Signed** (`int8`) ke roop mein: `1111 1111` = `-1`

3. **Negative Numbers Ko Decode Karna (Jab MSB `1` Ho):**
   - **Method 1 (Reverse Two's Complement):**
     Magnitude nikalne ke liye saare bits invert karo aur 1 add karo (`~x + 1`), phir minus sign laga do:
     - Diya gaya 8-bit: `1111 1011`
     - Invert: `0000 0100`
     - Add 1: `0000 0101` (`5`)
     - Result: **`-5`**
   - **Method 2 (MSB ka Negative Weight):**
     Ek $n$-bit signed number mein MSB ka weight negative ($-2^{n-1}$) hota hai, jabki baaki saare bits ka weight positive hota hai:
     - 8-bit `1111 1011` = $(-1 \times 2^7) + 64 + 32 + 16 + 8 + 2 + 1 = -128 + 123 = \mathbf{-5}$

#### Deep Dive: CPU `1111 1111` (255 vs -1) Mein Fark Kaise Samajhta Hai?

Silicon mein `1111 1111` bas 8 high-voltage switches hain. Memory mein **koi tag nahi** hota jo bataye ki value signed hai ya unsigned. Yeh fark poori tarah is baat par depend karta hai ki compiler **kaunse CPU instructions** choose karta hai:

| Operation | Unsigned (`uint8` = `255`) | Signed (`int8` = `-1`) | CPU Kaise Decide Karta Hai |
|:---|:---|:---|:---|
| **Comparison (`x < 10`)** | `JB` *(Jump if Below)*<br>**False** return karta hai (`255 < 10`) | `JL` *(Jump if Less)*<br>**True** return karta hai (`-1 < 10`) | Unsigned **Carry Flag (CF)** check karta hai;<br>Signed **Sign (SF)** aur **Overflow (OF)** flags check karta hai. |
| **Widening (8-bit $\rightarrow$ 32-bit)** | **Zero-Extension** (`MOVZX`):<br>`0000...11111111` (= 255) | **Sign-Extension** (`MOVSX`):<br>`1111...11111111` (= -1) | Unsigned aage ke bits ko `0` se bhar deta hai;<br>Signed MSB (`1`) ko copy karta hai. |
| **Division (`x / 2`)** | `DIV` instruction:<br>`255 / 2 = 127` | `IDIV` instruction:<br>`-1 / 2 = 0` | Signed aur unsigned division ke liye alag CPU opcodes hote hain. |
| **Addition (`x + 1`)** | `ADD` instruction:<br>`255 + 1 = 0` *(overflow ho jata hai)* | `ADD` instruction:<br>`-1 + 1 = 0` | **Same circuit!** Two's complement ki wajah se dono ke liye ek hi adder hardware kaam kar jata hai. |



---

## Bitwise Operators

| Operator | Symbol | Description | Example |
|----------|--------|-------------|---------|
| AND | `&` | Sirf tabhi 1 jab DONO bits 1 hon | `5 & 3 = 1` |
| OR  | `\|` | 1 agar KOI BHI ek bit 1 ho | `5 \| 3 = 7` |
| XOR | `^` | 1 agar dono bits ALAG hon | `5 ^ 3 = 6` |
| NOT | `~` | Saare bits ko flip (ulta) kar deta hai | `~5 = -6` |
| Left Shift  | `<<` | 2ⁿ se multiply karta hai | `5 << 1 = 10` |
| Right Shift | `>>` | 2ⁿ se divide karta hai (floor) | `5 >> 1 = 2` |

```
  5 = 0101
  3 = 0011
  --------
5&3 = 0001 = 1
5|3 = 0111 = 7
5^3 = 0110 = 6
 ~5 = ...11111010 = -6  (two's complement)
```

### `~5 = -6` Kyun Hota Hai (`-5` Kyun Nahi)?

1. **Step-by-Step Bit Trace (8-bit):**
   - 5 ko binary mein likho: `0000 0101`
   - Saare bits invert karo (`~5`): `1111 1010`
   - Sabse left wala bit `1` hai (negative). Iska magnitude nikalne ke liye reverse Two's Complement karo:
     - Bits flip karo: `0000 0101`
     - 1 add karo: `0000 0110` (decimal mein `6`)
   - Sign ke saath jodo: **`-6`**

2. **Algebraic Formula:**
   - Two's Complement ki definition: $-n = \sim n + 1$
   - $\sim n$ ke liye rearrange karo: $\mathbf{\sim n = -(n + 1)}$
   - $5$ put karo: $\sim 5 = -(5 + 1) = \mathbf{-6}$

3. **Intuition (Zero Offset):**
   - Kyunki `0` ek non-negative binary slot le leta hai (`~0 = -1`), isliye saare inverted positive numbers negatives mein 1 se shift ho jaate hain:
     - `~0 = -1`
     - `~1 = -2`
     - `~2 = -3`
     - `...`
     - `~5 = -6`

---

## Zaroori Bit Tricks

**Variable Legend:**
- `n`: Target integer number.
- `i`: Bit ka 0-based index (right se left, jahan sabse right bit ka index 0 hota hai).
- `k`: Positions ya bits ki ginti (count).
- `a`, `b`: Swap karne ke liye variables.

| Operation | Code | Notes | Step-by-Step Example |
|---|---|---|---|
| Check karo bit i set hai ya nahi | `(n >> i) & 1` | 0 ya 1 return karta hai | `n=5 (101₂), i=2`: `(5 >> 2) & 1` → `001₂ & 001₂` → **`1`** (Set) |
| Bit i ko set karo | `n \| (1 << i)` | Bit i ko zabardasti 1 banao | `n=5 (101₂), i=1`: `5 \| (1 << 1)` → `101₂ \| 010₂` → `111₂` → **`7`** |
| Bit i ko clear karo | `n & ~(1 << i)` | Bit i ko zabardasti 0 banao | `n=5 (101₂), i=2`: `5 & ~(1 << 2)` → `101₂ & ~100₂` → `101₂ & 011₂` → `001₂` → **`1`** |
| Bit i ko toggle karo | `n ^ (1 << i)` | Bit i ko flip karo (0↔1) | `n=5 (101₂), i=1`: `5 ^ (1 << 1)` → `101₂ ^ 010₂` → `111₂` → **`7`** |
| Even/odd check karo | `n & 1` | 0=even, 1=odd | `n=5`: `5 & 1` → `101₂ & 001₂` → **`1` (Odd)** *(agar 4 ho: `100₂ & 001₂` → `0` Even)* |
| Power of 2 check karo | `n > 0 and (n & (n-1)) == 0` | Power of 2 mein sirf 1 hi bit set hota hai | `n=4`: `4 & (4 - 1)` → `4 & 3` → `100₂ & 011₂` → `000₂` → **`0` (True)** |
| Lowest set bit (LSB) | `n & (-n)` | Sabse right wale 1 bit ko alag (isolate) karta hai | `n=6`: `6 & (-6)` → `0110₂ & 1010₂` → `0010₂` → **`2`** |
| Lowest set bit clear karo | `n & (n-1)` | Sabse right wale 1 bit ko hata deta hai | `n=6`: `6 & (6 - 1)` → `6 & 5` → `0110₂ & 0101₂` → `0100₂` → **`4`** |
| Rightmost unset bit set karo | `n \| (n + 1)` | Sabse right wale 0 bit ko 1 mein badalta hai | `n=5 (101₂)`: `5 \| 6` → `101₂ \| 110₂` → `111₂` → **`7`** |
| Set bits count karo | `bin(n).count('1')` | Ya Brian Kernighan ka algo | `n=5 (101₂)`: Kernighan: `5 & 4 = 4 (100₂)` → `4 & 3 = 0` → **`2 bits`** |
| 2ᵏ se multiply karo | `n << k` | k positions left shift karo | `n=5, k=2`: `5 << 2` → `000101₂ << 2` → `010100₂` → **`20`** ($5 \times 2^2$) |
| 2ᵏ se divide karo (floor) | `n >> k` | k positions right shift karo | `n=20, k=2`: `20 >> 2` → `010100₂ >> 2` → `000101₂` → **`5`** ($\lfloor 20 / 2^2 \rfloor$) |
| Bina temp ke swap | `a^=b; b^=a; a^=b` | XOR swap | `a=5 (101₂), b=3 (011₂)`: `a=5^3=6 (110₂)` → `b=6^3=5 (101₂)` → `a=6^5=3 (011₂)` → **`a=3, b=5`** |

---

## XOR Properties (Interviews ke Liye Bahut Zaroori)

```
n ^ 0  = n          (0 ke saath XOR: identity, wahi number milta hai)
n ^ n  = 0          (khud ke saath XOR: zero)
n ^ ~0 = ~n         (saare 1s ke saath XOR: saare bits flip ho jaate hain)
XOR commutative hai: a ^ b = b ^ a
XOR associative hai: (a^b)^c = a^(b^c)
```

**Nateeja (Consequence):** Agar kisi list mein har number do baar aa raha hai aur sirf ek number ek baar aa raha hai, toh sabka XOR lene par sirf wahi single number bachta hai.

---

## Pata Hone Chahiye Aise Bit Patterns

| Pattern | Formula | Description | Step-by-Step Example |
|---|---|---|---|
| **$k$ bits mein saare 1s** | `(1 << k) - 1` | $k$ lagatar ones ka mask | `k=4`: `1 << 4 = 16 (10000₂)` → `16 - 1` → **`15 (0b1111)`** |
| **$n$ ke aakhri $k$ bits nikalo** | `n & ((1 << k) - 1)` | $n$ ke aakhri $k$ bits ko isolate karta hai (baaki higher bits ko 0 kar deta hai) | `n=29 (11101₂), k=3`: Mask = `(1<<3)-1 = 7 (00111₂)` → `29 & 7` → **`5 (00101₂)`** |
| **$i$-th bit mask** | `1 << i` | Sirf index $i$ wala bit 1 hota hai | `i=3`: `1 << 3` → **`8 (1000₂)`** *(Bit 3 ko test, set, ya toggle karne ke kaam aata hai)* |
| **$n$ ka Highest bit (MSB)** | `1 << (n.bit_length() - 1)` | Sabse bada power of $2 \le n$ ($n > 0$ ke liye) | `n=13 (1101₂)`: `len = 4` → `1 << (4-1) = 1 << 3` → **`8 (1000₂)`** |

---

## Python-Specific Notes

- Python integers mein **arbitrary precision** hoti hai - 32-bit overflow nahi hota.
- Python mein `~n` = `-(n+1)` (two's complement behaviour).
- 32-bit unsigned arithmetic simulate karne ke liye `n & 0xFFFFFFFF` use karo.
- Negative numbers ke liye `bin(n)` `'-0b...'` return karta hai! 32-bit two's complement dekhne ke liye `bin(n & 0xFFFFFFFF)` use karo:
  ```python
  n = -5
  bin(n)               # '-0b101' (sirf minus sign aur magnitude dikhata hai)
  bin(n & 0xFFFFFFFF)  # '0b11111111111111111111111111111011' (32-bit two's complement)
  ```
- `int('1010', 2)` binary string ko integer mein convert karta hai.

---

## Is Section Ki Files

| File | Content |
|------|---------|
| `01_base_conversions.py` | Binary, Octal, Hex representations aur conversions |
| `02_bitwise_operators.py` | Saare 6 operators visual traces ke saath |
| `03_bit_tricks.py` | Proofs ke saath zaroori single-line tricks |
