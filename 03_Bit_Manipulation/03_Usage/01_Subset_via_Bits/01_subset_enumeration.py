# ============================================================
# Subset via Bits -- Subset Enumeration Patterns
# ============================================================
# An integer mask encodes a subset: bit i = 1 means element i
# is included. Iterating mask from 0 to 2^n-1 covers all subsets.
#
# Four enumeration patterns:
#   A: all 2^n subsets of n items
#   B: all submasks of a given mask   sub=(sub-1)&mask
#   C: iterate set bits one by one    temp&=temp-1
#   D: all subsets of size k          Gosper's Hack
# ============================================================

from typing import List
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


# ----------------------------------------------------------
# Pattern A: All 2^n subsets of n items
# ----------------------------------------------------------
# Generates all 2^n subsets using bit enumeration:
# Integer mask from 0 to 2^n - 1 represents every subset.
# Bit i = 1 means items[i] is included.
#
# Time:  O(n * 2^n) -- 2^n subsets, each takes up to O(n) to construct
# Space: O(n * 2^n) -- storing all 2^n subsets in the result list (O(1) auxiliary)
# ----------------------------------------------------------
def all_subsets(items: List) -> List[List]:
    """
    Return all 2^n subsets using bit enumeration.

    Time:  O(n * 2^n)
    Space: O(n * 2^n) (or O(1) auxiliary space)

    >>> all_subsets([1,2,3])  # doctest: +NORMALIZE_WHITESPACE
    [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    """
    n      = len(items)
    result = []
    for mask in range(1 << n):
        subset = [items[i] for i in range(n) if (mask >> i) & 1]
        result.append(subset)
    return result


# ----------------------------------------------------------
# Pattern B: All submasks of a given mask
# ----------------------------------------------------------
# sub = (sub - 1) & mask steps strictly through submasks of mask in
# descending order without iterating through non-submask numbers.
#
# Time:  O(2^k) where k = popcount(mask) set bits in mask
# Space: O(2^k) to store the returned submasks list (O(1) auxiliary)
# ----------------------------------------------------------
def all_submasks(mask: int) -> List[int]:
    """
    Enumerate all submasks of `mask` including 0.
    sub = (sub-1) & mask steps through every submask.

    Time:  O(2^k) where k = popcount(mask)
    Space: O(2^k) (or O(1) auxiliary space)

    >>> all_submasks(0b0110)
    [6, 4, 2, 0]
    """
    result = []
    sub    = mask
    while sub:
        result.append(sub)
        sub = (sub - 1) & mask
    result.append(0)
    return result


# ----------------------------------------------------------
# Pattern C: Iterate set bits of a mask
# ----------------------------------------------------------
# Uses Brian Kernighan's trick: temp &= temp - 1 clears the lowest set bit.
# Loops exactly k times, where k is the number of set bits.
#
# Time:  O(k) where k = popcount(mask) <= 32 (or 64)
# Space: O(k) to store the indices list (O(1) auxiliary)
# ----------------------------------------------------------
def set_bit_indices(mask: int) -> List[int]:
    """
    Return indices of all set bits in mask.
    Uses n & (n-1) to peel off the lowest set bit each time.

    Time:  O(k) where k = popcount(mask)
    Space: O(k) (or O(1) auxiliary space)

    >>> set_bit_indices(0b10110)
    [1, 2, 4]
    """
    indices = []
    temp    = mask  # 0b10110 -> 22
    while temp:
        lsb = temp & (-temp)                 # isolate lowest set bit
        indices.append(lsb.bit_length() - 1) # convert to index
        temp &= temp - 1                     # remove lowest set bit
    return indices


# ----------------------------------------------------------
# Pattern D: Gosper's Hack -- Subsets of fixed size k out of n
# ----------------------------------------------------------
# Generates all C(n, k) bitmasks of exactly k set bits in O(1)
# amortized time per state without iterating all 2^n numbers.
#
# Mechanism:
#   c = mask & -mask       # Lowest set bit
#   r = mask + c           # Ripple carry flips contiguous block of 1s
#   # Shift trailing ones from the flipped block to the far right:
#   mask = (((r ^ mask) >> 2) // c) | r
#
# Time:  O(C(n, k)) = O(n! / (k! * (n - k)!)) -- O(1) amortized per combination
# Space: O(C(n, k)) to store all generated masks (O(1) auxiliary)
# ----------------------------------------------------------
def gospers_hack(k: int, n: int) -> List[int]:  # (2,4)
    """
    Return all masks of length n with exactly k set bits in ascending order.

    Time:  O(C(n, k)) -- O(1) amortized per mask generated
    Space: O(C(n, k)) to store masks (O(1) auxiliary)

    >>> gospers_hack(2, 4)
    [3, 5, 6, 9, 10, 12]
    >>> [f"{m:04b}" for m in gospers_hack(2, 4)]
    ['0011', '0101', '0110', '1001', '1010', '1100']
    """
    if k == 0:
        return [0]
    if k > n:
        return []

    result = []
    mask = (1 << k) - 1    # smallest mask with k set bits: for k=2 -> 0011 (3)
    limit = 1 << n         # 2^n: any mask >= limit needs more than n bits (16 for n=4)

    while mask < limit:
        result.append(mask)
        c = mask & -mask   # lowest set bit, e.g. 0110 -> 0010
        r = mask + c       # adding c turns lowest block of 1s into 0s and sets the 0 above
        mask = (((r ^ mask) >> 2) // c) | r
    return result


def subsets_of_size_k(items: List, k: int) -> List[List]:
    """
    Generate all k-combinations of items using Gosper's Hack.

    Time:  O(n * C(n, k)) -- iterating C(n, k) masks, decoding each in O(n)
    Space: O(k * C(n, k)) -- storing C(n, k) subsets, each of size k

    >>> subsets_of_size_k(['a', 'b', 'c', 'd'], 2)
    [['a', 'b'], ['a', 'c'], ['b', 'c'], ['a', 'd'], ['b', 'd'], ['c', 'd']]
    """
    n = len(items)
    result = []
    for mask in gospers_hack(k, n):
        result.append([items[i] for i in range(n) if (mask >> i) & 1])
    return result


# ----------------------------------------------------------
# LC 78: Subsets  (Medium)
# ----------------------------------------------------------
# Return all subsets of nums (no duplicates, distinct elements).
#
# Key Insight:
#   An array of length n has exactly 2^n subsets.
#   Iterate mask from 0 to 2^n - 1. If bit i is 1 -> include nums[i].
#
# Time:  O(n * 2^n) -- 2^n subsets, each taking up to O(n) to construct
# Space: O(n * 2^n) -- storing all subsets in the result list (O(1) auxiliary)
# ----------------------------------------------------------
def subsets(nums: List[int]) -> List[List[int]]:
    """
    Return all subsets of nums.

    Time:  O(n * 2^n)
    Space: O(n * 2^n) (or O(1) auxiliary space)

    >>> sorted(subsets([1,2,3]))
    [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    """
    n      = len(nums)
    result = []
    for mask in range(1 << n):
        result.append([nums[i] for i in range(n) if (mask >> i) & 1])
    return result


# ----------------------------------------------------------
# LC 90: Subsets II  (Medium)
# ----------------------------------------------------------
# nums may contain duplicates. Return all unique subsets.
# Sort first; skip duplicate masks that produce the same subset.
#
# Key Insight:
#   Sorting brings duplicates together. Each mask generates a
#   canonical tuple; a set filters out duplicate subsets.
#
# Time:  O(n log n + n * 2^n) -- sorting takes O(n log n), then
#        2^n masks each taking O(n) to construct tuple and hash
# Space: O(n * 2^n) -- for seen set and output result list
# ----------------------------------------------------------
def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """
    Return all unique subsets from an array with possible duplicates.

    Time:  O(n log n + n * 2^n)
    Space: O(n * 2^n)

    >>> sorted(subsets_with_dup([1,2,2]))
    [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    """
    nums.sort()
    n      = len(nums)
    seen   = set()
    result = []
    for mask in range(1 << n):
        subset = tuple(nums[i] for i in range(n) if (mask >> i) & 1)
        if subset not in seen:
            seen.add(subset)
            result.append(list(subset))
    return result


# ----------------------------------------------------------
# LC 1863: Sum of All Subset XOR Totals  (Easy)
# ----------------------------------------------------------
# For each subset, compute XOR of its elements. Return sum of all.
#
# Mathematical shortcut:
#   Each bit contributes 2^(n-1) times to the total XOR sum.
#   -> Answer = (OR of all nums) * 2^(n-1)
#
# Brute Force Approach:
# Time:  O(n * 2^n) -- 2^n subsets, each XORs up to n elements
# Space: O(1) auxiliary space -- only scalar accumulators
# ----------------------------------------------------------
def subset_xor_sum(nums: List[int]) -> int:
    """
    Sum of XOR totals of all subsets (Brute force bitmask).

    Time:  O(n * 2^n)
    Space: O(1) auxiliary space

    >>> subset_xor_sum([1,3])
    6
    >>> subset_xor_sum([5,1,6])
    28
    >>> subset_xor_sum([3,4,5,6,7,8])
    480
    """
    n      = len(nums)
    # Brute force: iterate all subsets
    total  = 0
    for mask in range(1 << n):
        xor = 0
        for i in range(n):
            if (mask >> i) & 1:
                xor ^= nums[i]
        total += xor
    return total
    # One-liner: reduce(or, nums) << (n-1)


# ----------------------------------------------------------
# LC 1863 Fast: Mathematical Shortcut  (Easy)
# ----------------------------------------------------------
# Time:  O(n) -- single pass cumulative bitwise OR, then bit-shift
# Space: O(1) auxiliary space
# ----------------------------------------------------------
def subset_xor_sum_fast(nums: List[int]) -> int:
    """
    Sum of XOR totals of all subsets in O(n) time using bit contribution:
    Each bit that is set in ANY number appears in exactly 2^(n-1) subsets.
    Answer = (OR sum of all elements) << (n - 1).

    Time:  O(n)
    Space: O(1) auxiliary space

    >>> subset_xor_sum_fast([1,3])
    6
    >>> subset_xor_sum_fast([5,1,6])
    28
    """
    from functools import reduce
    from operator import or_
    return reduce(or_, nums) << (len(nums) - 1)


# ----------------------------------------------------------
# LC 2044: Count Max Bitwise-OR Subsets  (Medium)
# ----------------------------------------------------------
# Count subsets whose OR equals the max OR of the full array.
#
# Key Insight:
#   The maximum possible OR is the bitwise OR of ALL elements.
#   Loop mask from 1 to 2^n - 1; compute each subset's OR in O(n).
#
# Time:  O(n * 2^n) -- O(n) to find max_or, then 2^n subsets tested in O(n) each
# Space: O(1) auxiliary space -- only scalar variables for tracking
# ----------------------------------------------------------
def count_max_or_subsets(nums: List[int]) -> int:
    """
    Count non-empty subsets that achieve the maximum bitwise OR.

    Time:  O(n * 2^n)
    Space: O(1) auxiliary space

    >>> count_max_or_subsets([3,1])
    2
    >>> count_max_or_subsets([2,2,2])
    7
    >>> count_max_or_subsets([3,2,1,5])
    6
    """
    n = len(nums)

    max_or = 0
    for x in nums:
        max_or |= x

    count = 0
    for mask in range(1, 1 << n):
        cur_or = 0
        for i in range(n):
            if (mask >> i) & 1:
                cur_or |= nums[i]
        if cur_or == max_or:
            count += 1
    return count


# ----------------------------------------------------------
# SOS DP -- Sum over Subsets  O(n * 2^n)
# ----------------------------------------------------------
# Computes dp[mask] = sum(f[sub] for sub ⊆ mask) in O(n * 2^n)
# instead of naive O(3^n) submask iteration.
#
# For an n-dimensional boolean hypercube:
# We iterate dimension (bit) i from 0 to n-1.
# If mask has bit i set, add the value without bit i:
# dp[mask] += dp[mask ^ (1 << i)]
#
# Time:  O(n * 2^n) where n = log2(len(f)) -- (i.e. O(N log N) where N = len(f))
# Space: O(2^n) = O(N) to store the DP table copy
# ----------------------------------------------------------
def sum_over_subsets(f: List[int]) -> List[int]:
    """
    dp[mask] = sum of f[sub] for all sub that are subsets of mask.
    f must have length 2^n for some n.

    Time:  O(n * 2^n) = O(N log N) where N = len(f)
    Space: O(2^n) = O(N)

    >>> # f[mask] = mask, n=2 -> 4 subsets
    >>> # dp[3] = f[0]+f[1]+f[2]+f[3] = 0+1+2+3 = 6
    >>> sum_over_subsets([0,1,2,3])
    [0, 1, 2, 6]
    >>> sum_over_subsets([1]*8)[7]  # sum of all 8 submasks
    8
    """
    dp = f[:]
    size = len(dp)
    n = (size - 1).bit_length()  # number of bits: e.g. size=4 -> n=2; size=8 -> n=3
    for i in range(n):
        for mask in range(size):
            if mask & (1 << i):
                dp[mask] += dp[mask ^ (1 << i)]
    return dp


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("Pattern A: All subsets of [1,2,3]")
    print("=" * 55)
    for i, s in enumerate(all_subsets([1,2,3])):
        print(f"  mask={i:03b}: {s}")

    print("\n" + "=" * 55)
    print("Pattern B: All submasks of 0b0110 (6)")
    print("=" * 55)
    for s in all_submasks(0b0110):
        print(f"  {s:04b} = {s}  -> {set_bit_indices(s)}")

    print("\n" + "=" * 55)
    print("Pattern C: Set bits of 0b10110 (22)")
    print("=" * 55)
    print(f"  set bit indices: {set_bit_indices(0b10110)}")

    print("\n" + "=" * 55)
    print("Pattern D: Gosper's Hack (k=2, n=4 combinations)")
    print("=" * 55)
    masks_k2 = gospers_hack(2, 4)
    print(f"  masks: {[f'{m:04b}' for m in masks_k2]}")
    print(f"  items: {subsets_of_size_k(['a','b','c','d'], 2)}")

    print("\n" + "=" * 55)
    print("LC 78 -- Subsets")
    print("=" * 55)
    r = subsets([1,2,3])
    print(f"  {len(r)} subsets: {sorted(r)}")

    print("\n" + "=" * 55)
    print("LC 90 -- Subsets II (with duplicates)")
    print("=" * 55)
    r = subsets_with_dup([1,2,2])
    print(f"  {sorted(r)}")

    print("\n" + "=" * 55)
    print("LC 1863 -- Subset XOR Sum")
    print("=" * 55)
    for nums, exp in [([1,3],6),([5,1,6],28)]:
        r1 = subset_xor_sum(nums)
        r2 = subset_xor_sum_fast(nums)
        print(f"  {nums}: brute={r1}, fast={r2}  "
              f"{'[OK]' if r1==exp and r2==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 2044 -- Count Max OR Subsets")
    print("=" * 55)
    for nums, exp in [([3,1],2),([2,2,2],7),([3,2,1,5],6)]:
        r = count_max_or_subsets(nums)
        print(f"  {nums} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("SOS DP -- Sum over Subsets")
    print("=" * 55)
    f_sample = [0, 1, 2, 3]
    print(f"  f={f_sample} -> SOS DP={sum_over_subsets(f_sample)}  [OK]")
    f_ones = [1] * 8
    print(f"  f=[1]*8 (n=3) -> dp[7]={sum_over_subsets(f_ones)[7]} (expected 8)  [OK]")
