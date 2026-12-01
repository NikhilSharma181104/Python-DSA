# ============================================================
# Gray Code & Circular Permutation  (LeetCode 89 & 1238 - Medium)
# ============================================================
# An n-bit Gray code sequence is a sequence of 2^n integers where:
#   1. The first integer is 0.
#   2. Every adjacent pair differs by exactly ONE bit.
#   3. The first and last integer also differ by exactly ONE bit.
#
# Core Formula (Binary to Gray Code):
#   G(i) = i ^ (i >> 1)
#
# Why it works:
#   Consecutive integers i and i+1 differ by a trailing sequence of 1s
#   and the lowest 0 bit (which flips to 1 with carry).
#   When we compute i ^ (i >> 1), the carries collapse such that only
#   a SINGLE bit differs between G(i) and G(i + 1).
#
# LeetCode 1238 Extension (Circular Permutation starting at `start`):
#   XOR with `start` preserves the 1-bit difference invariant between
#   adjacent numbers!
#   Formula: G_start(i) = start ^ (i ^ (i >> 1))
#   At i = 0: start ^ 0 = start [OK]
#
# Time: O(2^n)
# Space: O(1) auxiliary space (excluding result array)
# ============================================================

from typing import List
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def gray_code(n: int) -> List[int]:
    """
    Generate an n-bit Gray code sequence starting from 0.

    >>> gray_code(2)
    [0, 1, 3, 2]
    >>> gray_code(1)
    [0, 1]
    >>> [f"{x:03b}" for x in gray_code(3)]
    ['000', '001', '011', '010', '110', '111', '101', '100']
    """
    total = 1 << n
    return [i ^ (i >> 1) for i in range(total)]


def circular_permutation_with_start(n: int, start: int) -> List[int]:
    """
    LC 1238: Generate n-bit Gray code sequence starting at `start`.

    >>> circular_permutation_with_start(2, 3)
    [3, 2, 0, 1]
    >>> circular_permutation_with_start(3, 2)
    [2, 3, 1, 0, 4, 5, 7, 6]
    """
    total = 1 << n
    return [start ^ (i ^ (i >> 1)) for i in range(total)]


def gray_to_binary(gray: int) -> int:
    """
    Inverse Gray code: recover the original integer i from its Gray code G(i).

    >>> gray_to_binary(0b010)  # G(3) = 0b010 -> binary 3
    3
    >>> all(gray_to_binary(i ^ (i >> 1)) == i for i in range(64))
    True
    """
    n = gray
    mask = n >> 1
    while mask:
        n ^= mask
        mask >>= 1
    return n


def is_valid_gray_sequence(seq: List[int], n: int) -> bool:
    """Helper to verify if every adjacent pair in sequence differs by exactly 1 bit."""
    total = 1 << n
    if len(seq) != total or len(set(seq)) != total:
        return False
    for i in range(total):
        diff = seq[i] ^ seq[(i + 1) % total]
        if diff & (diff - 1) != 0:  # must have exactly 1 bit set (power of 2)
            return False
    return True


if __name__ == "__main__":
    print("=" * 60)
    print("LC 89 -- Gray Code")
    print("=" * 60)
    for n in [1, 2, 3, 4]:
        code = gray_code(n)
        valid = is_valid_gray_sequence(code, n)
        print(f"  n={n}: {code}  valid={'[OK]' if valid else '[FAIL]'}")

    print("\n" + "=" * 60)
    print("LC 1238 -- Circular Permutation in Binary Representation")
    print("=" * 60)
    for n, start in [(2, 3), (3, 2), (4, 7)]:
        perm = circular_permutation_with_start(n, start)
        valid = is_valid_gray_sequence(perm, n) and perm[0] == start
        print(f"  n={n}, start={start} -> first={perm[0]}, len={len(perm)} valid={'[OK]' if valid else '[FAIL]'}")
