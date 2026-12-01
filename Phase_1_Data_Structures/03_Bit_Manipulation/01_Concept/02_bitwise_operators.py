# ============================================================
# Bitwise Operators — All Six with Visual Traces
# ============================================================
# Python's bitwise operators work on the binary representation
# of integers. Understanding them is the foundation of all
# bit manipulation patterns.
#
# Operators: & (AND)  | (OR)  ^ (XOR)  ~ (NOT)
#            << (left shift)  >> (right shift)
# ============================================================


def show_binary(n: int, bits: int = 8) -> str:
    """Return zero-padded binary string of n."""
    if n >= 0:
        return format(n, f'0{bits}b')
    # Two's complement display for negatives
    return format(n & ((1 << bits) - 1), f'0{bits}b')


a, b = 0b0101, 0b0011   # 5 and 3

print("=" * 55)
print(f"  a = {show_binary(a)} = {a}")
print(f"  b = {show_binary(b)} = {b}")
print("=" * 55)

# ----------------------------------------------------------
# AND: 1 only when BOTH bits are 1
# Use: clear bits, check bits, mask
# ----------------------------------------------------------
result = a & b
print(f"\n  AND  (a & b)")
print(f"    {show_binary(a)}  ({a})")
print(f"  & {show_binary(b)}  ({b})")
print(f"  = {show_binary(result)}  ({result})")
print("  Rule: 1 only if BOTH bits are 1")

# ----------------------------------------------------------
# OR: 1 when EITHER bit is 1
# Use: set bits, combine flags
# ----------------------------------------------------------
result = a | b
print(f"\n  OR   (a | b)")
print(f"    {show_binary(a)}  ({a})")
print(f"  | {show_binary(b)}  ({b})")
print(f"  = {show_binary(result)}  ({result})")
print("  Rule: 1 if EITHER bit is 1")

# ----------------------------------------------------------
# XOR: 1 when bits are DIFFERENT
# Use: toggle, find unique, swap, difference detection
# ----------------------------------------------------------
result = a ^ b
print(f"\n  XOR  (a ^ b)")
print(f"    {show_binary(a)}  ({a})")
print(f"  ^ {show_binary(b)}  ({b})")
print(f"  = {show_binary(result)}  ({result})")
print("  Rule: 1 if bits are DIFFERENT")
print("  Key properties:")
print(f"    {a} ^ {a} = {a^a}  (same XOR same = 0)")
print(f"    {a} ^ 0  = {a^0}  (XOR 0 = identity)")

# ----------------------------------------------------------
# NOT: flip all bits (two's complement)
# ~n = -(n+1) in Python
# ----------------------------------------------------------
result = ~a
print(f"\n  NOT  (~a)")
print(f"  ~{show_binary(a)}  ({a})")
print(f"  = {show_binary(result)}  ({result})")
print(f"  Rule: ~n = -(n+1)  [two's complement]")
print(f"  Python: ~{a} = {~a}")

# ----------------------------------------------------------
# LEFT SHIFT: multiply by 2^k
# n << k = n * 2^k
# ----------------------------------------------------------
print(f"\n  LEFT SHIFT (<<)")
for k in range(4):
    print(f"    {a} << {k} = {a << k:3d}  "
          f"({show_binary(a)} → {show_binary(a << k, 12)})"
          f"  = {a} × 2^{k}")

# ----------------------------------------------------------
# RIGHT SHIFT: floor divide by 2^k
# n >> k = n // 2^k
# ----------------------------------------------------------
n = 40
print(f"\n  RIGHT SHIFT (>>) on {n}={show_binary(n)}")
for k in range(4):
    print(f"    {n} >> {k} = {n >> k:3d}  "
          f"= {n} // 2^{k} = {n // (2**k)}")


# ----------------------------------------------------------
# Operator truth tables
# ----------------------------------------------------------
print("\n" + "=" * 55)
print("Truth Tables")
print("=" * 55)
print("  A  B | A&B  A|B  A^B  ~A")
print("  -----|----------------------")
for a in [0, 1]:
    for b in [0, 1]:
        print(f"  {a}  {b} |  {a&b}    {a|b}    {a^b}   {(~a)&1}")


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("Quick Reference")
print("=" * 55)
for n in [0, 1, 5, 12, 255]:
    print(f"  {n:3d} = {show_binary(n, 8)}  "
          f"bit_length={n.bit_length()}")
