# ============================================================
# Counting Bits  (LeetCode 338 - Easy)
# ============================================================
# Return ans[0..n] where ans[i] = number of 1 bits in i.
#
# DP trick (O(n) time and space):
#   ans[i] = ans[i >> 1] + (i & 1)
#
# Why? i >> 1 is i with the last bit removed (i // 2).
#   We already computed ans[i>>1].
#   If i is odd, it has one more 1 bit than i//2.
#   If i is even, same count as i//2.
#
# [0,1,2,3,4,5]:
#   ans[0] = 0
#   ans[1] = ans[0] + 1 = 1
#   ans[2] = ans[1] + 0 = 1  (2 = 10b, 1>>1=0 -> ans[0]=0, last bit=0)
#   ans[3] = ans[1] + 1 = 2
#   ans[4] = ans[2] + 0 = 1
#   ans[5] = ans[2] + 1 = 2
#   -> [0,1,1,2,1,2] [OK]
#
# Time: O(n)  Space: O(n)
# ============================================================

from typing import List


def count_bits(n: int) -> List[int]:
    """
    >>> count_bits(2)
    [0, 1, 1]
    >>> count_bits(5)
    [0, 1, 1, 2, 1, 2]
    """
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp


if __name__ == "__main__":
    cases = [(2,[0,1,1]), (5,[0,1,1,2,1,2]), (0,[0])]
    for n, exp in cases:
        r = count_bits(n)
        print(f"  n={n} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n  Bit counts 0..16:")
    r = count_bits(16)
    for i, bits in enumerate(r):
        print(f"    {i:3d} = {i:05b} -> {bits} bits")
