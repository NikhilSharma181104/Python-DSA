# ============================================================
# Number of 1 Bits  (LeetCode 191 - Easy)
# ============================================================
# Return the number of set bits (popcount / Hamming weight) of n.
#
# Brian Kernighan's algorithm:
#   n & (n-1) clears the LOWEST set bit each iteration.
#   Loop runs exactly k times where k = number of set bits.
#
# n=11=1011:
#   11 & 10 = 1010  count=1
#   10 &  9 = 1000  count=2
#    8 &  7 = 0000  count=3
#   -> 3 bits [OK]
#
# Time: O(k) where k = set bit count  Space: O(1)
# ============================================================


def hamming_weight(n: int) -> int:
    """
    >>> hamming_weight(11)
    3
    >>> hamming_weight(128)
    1
    >>> hamming_weight(0)
    0
    >>> hamming_weight(255)
    8
    """
    count = 0
    while n:
        n     &= n - 1   # clear lowest set bit
        count += 1
    return count


if __name__ == "__main__":
    cases = [(11,3),(128,1),(0,0),(255,8),(4294967293,31)]
    for n, exp in cases:
        r = hamming_weight(n)
        print(f"  {n} (bin={bin(n)}) -> {r} bits  {'[OK]' if r==exp else '[FAIL]'}")
