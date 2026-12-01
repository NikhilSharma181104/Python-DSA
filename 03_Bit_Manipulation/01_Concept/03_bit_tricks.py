# ============================================================
# Essential Bit Tricks -- Standardized 8-Bit System with Proofs & Dry Runs
# ============================================================
# All examples, masks, and traces are standardized to an 8-bit system
# (0b00000000 to 0b11111111, range 0 to 255).
# Every trick is shown with: code, proof, and exact 8-bit dry runs.
# ============================================================


def show(n: int, bits: int = 8) -> str:
    """Return zero-padded 8-bit binary string with 0b prefix (handles negative numbers via two's complement)."""
    return f"0b{format(n & ((1 << bits) - 1), f'0{bits}b')}"


# ----------------------------------------------------------
# 1. Check if bit i is set
#    Formula: (n >> i) & 1
# ----------------------------------------------------------
def is_bit_set(n: int, i: int) -> bool:
    """Return True if bit i of n is 1."""
    return bool((n >> i) & 1)

# 8-Bit Dry Run:
#   n = 5 (0b00000101), i = 2:
#     5 >> 2 = 0b00000001
#     0b00000001 & 0b00000001 = 1  -> Bit 2 is SET (True)
#   n = 5 (0b00000101), i = 1:
#     5 >> 1 = 0b00000010
#     0b00000010 & 0b00000001 = 0  -> Bit 1 is NOT set (False)


# ----------------------------------------------------------
# 2. Set bit i
#    Formula: n | (1 << i)
# ----------------------------------------------------------
def set_bit(n: int, i: int) -> int:
    """Force bit i to 1."""
    return n | (1 << i)

# 8-Bit Dry Run:
#   n = 5 (0b00000101), i = 1:
#     Mask: 1 << 1 = 0b00000010
#     0b00000101 | 0b00000010 = 0b00000111 (7)
#     Bit 1 is now forced to 1.


# ----------------------------------------------------------
# 3. Clear bit i
#    Formula: n & ~(1 << i)
# ----------------------------------------------------------
def clear_bit(n: int, i: int) -> int:
    """Force bit i to 0."""
    return n & ~(1 << i)

# 8-Bit Dry Run:
#   n = 5 (0b00000101), i = 2:
#     Mask: 1 << 2 = 0b00000100
#     ~Mask (8-bit): ~0b00000100 = 0b11111011
#     0b00000101 & 0b11111011 = 0b00000001 (1)
#     Bit 2 is now cleared to 0.


# ----------------------------------------------------------
# 4. Toggle bit i
#    Formula: n ^ (1 << i)
# ----------------------------------------------------------
def toggle_bit(n: int, i: int) -> int:
    """Flip bit i (0 -> 1, 1 -> 0)."""
    return n ^ (1 << i)

# 8-Bit Dry Run:
#   n = 5 (0b00000101), i = 1:
#     Mask: 1 << 1 = 0b00000010
#     0b00000101 ^ 0b00000010 = 0b00000111 (7)
#     Bit 1 was 0, now toggled to 1.


# ----------------------------------------------------------
# 5. Check even / odd
#    Formula: n & 1  (0 = Even, 1 = Odd)
# ----------------------------------------------------------
def is_odd(n: int) -> bool:
    """Return True if n is odd, False if even."""
    return bool(n & 1)

# 8-Bit Dry Run:
#   n = 5: 5 & 1 -> 0b00000101 & 0b00000001 = 0b00000001 = 1 (Odd)
#   n = 4: 4 & 1 -> 0b00000100 & 0b00000001 = 0b00000000 = 0 (Even)


# ----------------------------------------------------------
# 6. Check power of 2
#    Formula: n > 0 and (n & (n - 1)) == 0
# ----------------------------------------------------------
def is_power_of_two(n: int) -> bool:
    """Return True if n is a power of 2 (has exactly one bit set)."""
    return n > 0 and (n & (n - 1)) == 0

# 8-Bit Dry Run:
#   n = 4:
#     n - 1 = 3
#     4 & 3 -> 0b00000100 & 0b00000011 = 0b00000000 = 0  -> True (Power of 2)
#   n = 6:
#     n - 1 = 5
#     6 & 5 -> 0b00000110 & 0b00000101 = 0b00000100 = 4 != 0 -> False


# ----------------------------------------------------------
# 7. Lowest set bit (LSB / Rightmost 1)
#    Formula: n & (-n)
# ----------------------------------------------------------
def lowest_set_bit(n: int) -> int:
    """Isolate the lowest set bit (rightmost 1)."""
    return n & (-n)

# 8-Bit Dry Run:
#   n = 6 (0b00000110):
#     -6 in 8-bit Two's Complement (~6 + 1) = 0b11111010
#     0b00000110 & 0b11111010 = 0b00000010 (2)
#     Isolates the single bit at index 1!


# ----------------------------------------------------------
# 8. Clear lowest set bit
#    Formula: n & (n - 1)
# ----------------------------------------------------------
def clear_lowest_set_bit(n: int) -> int:
    """Remove the rightmost 1 bit."""
    return n & (n - 1)

# 8-Bit Dry Run:
#   n = 6 (0b00000110):
#     n - 1 = 5 (0b00000101)
#     0b00000110 & 0b00000101 = 0b00000100 (4)
#     Rightmost 1 bit (at index 1) is cleared!


# ----------------------------------------------------------
# 9. Count set bits (Brian Kernighan's Algorithm)
#    Complexity: O(k) where k = number of set bits
# ----------------------------------------------------------
def count_bits(n: int) -> int:
    """Count the number of 1 bits using Brian Kernighan's algorithm."""
    count = 0
    while n > 0:
        n &= n - 1   # clear lowest set bit each step
        count += 1
    return count

# 8-Bit Dry Run:
#   n = 5 (0b00000101):
#     Iteration 1: n = 5 & 4 = 4 (0b00000100), count = 1
#     Iteration 2: n = 4 & 3 = 0 (0b00000000), count = 2
#     Loop terminates -> 2 set bits


# ----------------------------------------------------------
# 10. Multiply by 2^k
#     Formula: n << k
# ----------------------------------------------------------
def multiply_by_2_k(n: int, k: int) -> int:
    """Multiply n by 2^k using left shift."""
    return n << k

# 8-Bit Dry Run:
#   n = 5, k = 2:
#     5 << 2 -> 0b00000101 << 2 = 0b00010100 = 20 (5 * 2^2 = 20)


# ----------------------------------------------------------
# 11. Divide by 2^k (floor division)
#     Formula: n >> k
# ----------------------------------------------------------
def divide_by_2_k(n: int, k: int) -> int:
    """Divide n by 2^k using right shift (floor)."""
    return n >> k

# 8-Bit Dry Run:
#   n = 20, k = 2:
#     20 >> 2 -> 0b00010100 >> 2 = 0b00000101 = 5 (floor(20 / 2^2) = 5)


# ----------------------------------------------------------
# 12. Swap without temp variable (XOR Swap)
# ----------------------------------------------------------
def xor_swap(a: int, b: int) -> tuple[int, int]:
    """Swap two integers without a temporary variable using XOR."""
    a ^= b
    b ^= a
    a ^= b
    return a, b

# 8-Bit Dry Run:
#   a = 5 (0b00000101), b = 3 (0b00000011):
#     Step 1: a = 5 ^ 3 = 6 (0b00000110)
#     Step 2: b = 6 ^ 3 = 5 (0b00000101)  <- b has original a
#     Step 3: a = 6 ^ 5 = 3 (0b00000011)  <- a has original b
#     Result: a = 3, b = 5


# ----------------------------------------------------------
# 13. Extract lower k bits
#     Formula: n & ((1 << k) - 1)
# ----------------------------------------------------------
def lower_k_bits(n: int, k: int) -> int:
    """Extract the lowest k bits of n."""
    return n & ((1 << k) - 1)

# 8-Bit Dry Run:
#   n = 29 (0b00011101), k = 3:
#     Mask = (1 << 3) - 1 = 8 - 1 = 7 (0b00000111)
#     29 & 7 -> 0b00011101 & 0b00000111 = 0b00000101 = 5


# ----------------------------------------------------------
# 14. Reverse bits (8-bit system)
# ----------------------------------------------------------
def reverse_bits(n: int, bits: int = 8) -> int:
    """Reverse all 8 bits of n."""
    result = 0
    for _ in range(bits):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result

# 8-Bit Dry Run:
#   n = 43 (0b00101011):
#     Reversing all 8 bit positions -> 0b11010100 = 212


# ----------------------------------------------------------
# 15. Set rightmost unset bit (turn lowest 0 into 1)
#     Formula: n | (n + 1)
# ----------------------------------------------------------
def set_rightmost_unset_bit(n: int) -> int:
    """Turn the lowest 0 bit into a 1."""
    return n | (n + 1)

# 8-Bit Dry Run:
#   n = 5 (0b00000101):
#     n + 1 = 6 (0b00000110)
#     0b00000101 | 0b00000110 = 0b00000111 (7)
#     The lowest 0 bit (at index 1) is now set to 1!


# ============================================================
# Driver: Step-by-Step Traces in 8-Bit Representation
# ============================================================
if __name__ == "__main__":
    print("=" * 65)
    print("  Essential Bit Tricks - 8-Bit System Traces")
    print("=" * 65)

    # 1. Check if bit i is set
    n, i = 5, 2
    print(f"\n[1] Check bit i is set: (n >> i) & 1")
    print(f"    n = {n} ({show(n)}), i = {i}")
    print(f"    ({n} >> {i}) & 1 -> {show(n >> i)} & {show(1)} = {int(is_bit_set(n, i))} (Bit {i} is Set)")

    # 2. Set bit i
    n, i = 5, 1
    res = set_bit(n, i)
    print(f"\n[2] Set bit i: n | (1 << i)")
    print(f"    n = {n} ({show(n)}), i = {i}")
    print(f"    {n} | (1 << {i}) -> {show(n)} | {show(1 << i)} = {show(res)} = {res}")

    # 3. Clear bit i
    n, i = 5, 2
    res = clear_bit(n, i)
    print(f"\n[3] Clear bit i: n & ~(1 << i)")
    print(f"    n = {n} ({show(n)}), i = {i}")
    print(f"    {n} & ~(1 << {i}) -> {show(n)} & {show(~(1 << i))} = {show(res)} = {res}")

    # 4. Toggle bit i
    n, i = 5, 1
    res = toggle_bit(n, i)
    print(f"\n[4] Toggle bit i: n ^ (1 << i)")
    print(f"    n = {n} ({show(n)}), i = {i}")
    print(f"    {n} ^ (1 << {i}) -> {show(n)} ^ {show(1 << i)} = {show(res)} = {res}")

    # 5. Check even/odd
    print(f"\n[5] Check even/odd: n & 1")
    for val in [5, 4]:
        print(f"    n = {val} ({show(val)}): {val} & 1 = {val & 1} -> {'Odd' if is_odd(val) else 'Even'}")

    # 6. Check power of 2
    print(f"\n[6] Check power of 2: n > 0 and (n & (n - 1)) == 0")
    for val in [4, 6]:
        p2 = is_power_of_two(val)
        print(f"    n = {val} ({show(val)}): {val} & ({val}-1) = {show(val & (val - 1))} -> {p2}")

    # 7. Lowest set bit (LSB)
    n = 6
    lsb = lowest_set_bit(n)
    print(f"\n[7] Lowest set bit (LSB): n & (-n)")
    print(f"    n = {n} ({show(n)}), -n = -{n} ({show(-n)})")
    print(f"    {n} & (-{n}) -> {show(n)} & {show(-n)} = {show(lsb)} = {lsb}")

    # 8. Clear lowest set bit
    n = 6
    cleared = clear_lowest_set_bit(n)
    print(f"\n[8] Clear lowest set bit: n & (n - 1)")
    print(f"    n = {n} ({show(n)}), n - 1 = {n - 1} ({show(n - 1)})")
    print(f"    {n} & {n - 1} -> {show(n)} & {show(n - 1)} = {show(cleared)} = {cleared}")

    # 9. Count set bits (Brian Kernighan)
    n = 5
    print(f"\n[9] Count set bits: Kernighan's Algorithm")
    print(f"    n = {n} ({show(n)})")
    print(f"      Step 1: 5 & 4 = 4 ({show(4)})")
    print(f"      Step 2: 4 & 3 = 0 ({show(0)})")
    print(f"    Total set bits: {count_bits(n)} (built-in n.bit_count() = {n.bit_count()})")

    # 10. Multiply by 2^k
    n, k = 5, 2
    res = multiply_by_2_k(n, k)
    print(f"\n[10] Multiply by 2^k: n << k")
    print(f"    {n} << {k} -> {show(n)} << {k} = {show(res)} = {res} (5 * 2^{k} = {res})")

    # 11. Divide by 2^k
    n, k = 20, 2
    res = divide_by_2_k(n, k)
    print(f"\n[11] Divide by 2^k (floor): n >> k")
    print(f"    {n} >> {k} -> {show(n)} >> {k} = {show(res)} = {res} (floor(20 / 2^{k}) = {res})")

    # 12. XOR Swap
    a, b = 5, 3
    print(f"\n[12] Swap without temp: a^=b; b^=a; a^=b")
    print(f"    Initial: a = {a} ({show(a)}), b = {b} ({show(b)})")
    sa, sb = xor_swap(a, b)
    print(f"    Swapped: a = {sa} ({show(sa)}), b = {sb} ({show(sb)})")

    # 13. Extract lower k bits
    n, k = 29, 3
    res = lower_k_bits(n, k)
    print(f"\n[13] Extract lower k bits: n & ((1 << k) - 1)")
    print(f"    n = {n} ({show(n)}), k = {k}")
    print(f"    Mask: (1 << {k}) - 1 = {show((1 << k) - 1)}")
    print(f"    {n} & Mask = {show(res)} = {res}")

    # 14. Reverse bits (8-bit)
    val = 43
    rev = reverse_bits(val, 8)
    print(f"\n[14] Reverse bits (8-bit):")
    print(f"    Input   : {show(val)} ({val})")
    print(f"    Reversed: {show(rev)} ({rev})")
    print(f"    Expected: 212 ({show(212)}) -> {'Match [OK]' if rev == 212 else 'Mismatch [FAIL]'}")

    # 15. Set rightmost unset bit
    n = 5
    res = set_rightmost_unset_bit(n)
    print(f"\n[15] Set rightmost unset bit: n | (n + 1)")
    print(f"    n = {n} ({show(n)})")
    print(f"    {n} | ({n} + 1) -> {show(n)} | {show(n + 1)} = {show(res)} = {res}")
    print("\n" + "=" * 65)
