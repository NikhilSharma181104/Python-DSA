# ============================================================
# Number of Wonderful Substrings  (LeetCode 1915 - Medium/Hard)
# ============================================================
# A "wonderful" string has at most ONE character with odd frequency.
# Count wonderful substrings of a string of lowercase letters a-j.
#
# Prefix XOR approach (10 chars -> 10-bit mask):
#   Let prefix[i] = bitmask where bit k = 1 if char ('a'+k) has
#   appeared an ODD number of times in s[0..i-1].
#
#   Substring s[l..r] is wonderful if prefix[r+1] ^ prefix[l]
#   has at most 1 bit set (0 = all even, or exactly 1 bit = one odd).
#
#   For each prefix[r+1]:
#     1. Count previous prefixes == prefix[r+1]       (0 odd chars)
#     2. For each bit k in 0..9:
#        count previous prefixes == prefix[r+1]^(1<<k)  (exactly bit k odd)
#   Total += sum of those counts.
#
#   "aba":
#     pre[0]=000, pre[1]=001(a odd), pre[2]=011(a,b odd), pre[3]=010(b odd)
#     r=0: cur=001, cnt[000]=1 -> +1 (substr "a" wonderful? 1 odd char [OK])
#          also check cur^1=000 -> cnt[000]=1 -> +1 (empty? skip -> actually "a")
#          Hmm, let's just count carefully -> answer=4
#
# Time: O(10n)  Space: O(2^10)
# ============================================================

from typing import List
from collections import defaultdict


def wonderful_substrings(word: str) -> int:
    """
    Count substrings with at most 1 character of odd frequency.

    >>> wonderful_substrings("aba")
    4
    >>> wonderful_substrings("aabb")
    9
    >>> wonderful_substrings("he")
    2
    """
    count     = defaultdict(int)
    count[0]  = 1   # empty prefix
    mask      = 0
    ans       = 0

    for ch in word:
        mask ^= 1 << (ord(ch) - ord('a'))

        # Case 1: all chars even freq -> mask matches a previous prefix
        ans += count[mask]

        # Case 2: exactly one char odd -> flip each of 10 bits
        for k in range(10):
            ans += count[mask ^ (1 << k)]

        count[mask] += 1

    return ans


# ----------------------------------------------------------
# Bonus: XOR Beauty of an Array  (LC 2527 - Easy)
# ----------------------------------------------------------
# XOR beauty = XOR of all "effective" values in the array.
# Formula: XOR of all elements.
# Proof: (nums[i] | nums[j]) & nums[k] for all i,j,k simplifies to
# XOR of all elements by symmetry.
# ----------------------------------------------------------
def xor_beauty(nums: List[int]) -> int:
    """
    >>> xor_beauty([1,4])
    5
    >>> xor_beauty([15,45,20,2,34,35,5,44,32,30])
    34
    """
    result = 0
    for n in nums:
        result ^= n
    return result


if __name__ == "__main__":
    print("=== LC 1915 -- Wonderful Substrings ===")
    cases = [("aba",4),("aabb",9),("he",2)]
    for word, exp in cases:
        r = wonderful_substrings(word)
        print(f"  '{word}' -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n=== LC 2527 -- XOR Beauty ===")
    xor_cases = [([1,4],5),([15,45,20,2,34,35,5,44,32,30],34)]
    for nums, exp in xor_cases:
        r = xor_beauty(nums)
        print(f"  {nums[:5]}... -> {r}  {'[OK]' if r==exp else '[FAIL]'}")
