# ============================================================
# Maximum XOR of Two Numbers in an Array  (LeetCode 421 - Medium)
# ============================================================
# Find max(nums[i] ^ nums[j]) for all valid i, j.
#
# Trie approach:
#   Build a binary trie of all numbers (31 bits, MSB first).
#   For each number, traverse the trie and greedily take the
#   OPPOSITE bit at each level to maximise XOR.
#   If opposite bit exists -> set that XOR bit to 1.
#   Else -> must take same bit (XOR bit = 0).
#
# Greedy XOR basis (GF2):
#   Build a basis of linearly independent values.
#   Greedily XOR result with each basis element if it increases result.
#
# [3,10,5,25,2,8]:
#   Trie query for 25=11001:
#   bit4: 1, opposite=0 -> go 0 -> XOR bit=1
#   bit3: 1, opposite=0 -> go 0 -> XOR bit=1
#   ... -> max = 28 (25^5 or 5^27 etc)
#   Answer: 28 [OK]
#
# Time: O(n * 31) = O(n)  Space: O(n * 31)
# ============================================================

from typing import List


# ----------------------------------------------------------
# Approach 1: Trie (bit-by-bit, greedy)
# ----------------------------------------------------------
def find_maximum_xor_trie(nums: List[int]) -> int:
    """
    >>> find_maximum_xor_trie([3,10,5,25,2,8])
    28
    >>> find_maximum_xor_trie([0])
    0
    """
    # Trie stored as list of dicts for clarity
    root = {}
    for n in nums:
        node = root
        for i in range(30, -1, -1):
            bit = (n >> i) & 1
            if bit not in node:
                node[bit] = {}
            node = node[bit]

    max_xor = 0
    for n in nums:
        node    = root
        cur_xor = 0
        for i in range(30, -1, -1):
            bit      = (n >> i) & 1
            opposite = 1 - bit
            if opposite in node:
                cur_xor |= (1 << i)
                node     = node[opposite]
            else:
                node = node[bit]
        max_xor = max(max_xor, cur_xor)

    return max_xor


# ----------------------------------------------------------
# Approach 2: XOR Basis over GF(2)  O(n log max)
# ----------------------------------------------------------
def find_maximum_xor_basis(nums: List[int]) -> int:
    """
    Build a GF(2) linear basis; then greedily maximise XOR over all subsets.

    >>> find_maximum_xor_basis([3,10,5,25,2,8])  # 25 ^ 2 ^ 8 = 31
    31
    """
    basis = []
    for n in nums:
        cur = n
        for b in basis:
            cur = min(cur, cur ^ b)
        if cur:
            basis.append(cur)
            basis.sort(reverse=True)

    result = 0
    for b in basis:
        result = max(result, result ^ b)
    return result


if __name__ == "__main__":
    cases = [
        ([3,10,5,25,2,8], 28),
        ([14,70,53,83,49,91,36,80,92,51,66,70], 127),
        ([0], 0),
    ]
    for nums, exp in cases:
        r1 = find_maximum_xor_trie(nums)
        r2 = find_maximum_xor_basis(nums)
        ok = r1 == exp and r2 == exp
        print(f"  {nums[:5]}{'...' if len(nums)>5 else ''}")
        print(f"    trie={r1}  basis={r2}  expected={exp}  {'[OK]' if ok else '[FAIL]'}")
