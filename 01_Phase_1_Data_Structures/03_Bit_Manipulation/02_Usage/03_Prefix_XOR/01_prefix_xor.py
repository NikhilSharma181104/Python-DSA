# ============================================================
# Prefix XOR -- Range Queries and Subarray Counting
# ============================================================
# prefix[i] = nums[0] ^ nums[1] ^ ... ^ nums[i-1]
# prefix[0] = 0  (empty prefix)
#
# XOR of subarray [l..r] = prefix[r+1] ^ prefix[l]
#
# Key identity: a ^ a = 0, so prefix[r+1] ^ prefix[l] cancels
# all elements before index l, leaving XOR of [l..r].
#
# For "count subarrays with XOR = k":
#   prefix[r+1] ^ prefix[l] = k
#   ⟺ prefix[l] = prefix[r+1] ^ k
#   -> hash map of prefix XOR frequencies (same as prefix sum trick)
# ============================================================

from typing import List
from collections import defaultdict
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


# ----------------------------------------------------------
# Build prefix XOR array
# ----------------------------------------------------------
def build_prefix_xor(nums: List[int]) -> List[int]:
    """
    prefix[i] = XOR of nums[0..i-1].
    prefix[0] = 0 (sentinel).

    >>> build_prefix_xor([1,3,5,7])
    [0, 1, 2, 7, 0]
    """
    n   = len(nums)
    pre = [0] * (n + 1)
    for i in range(n):
        pre[i + 1] = pre[i] ^ nums[i]
    return pre


def range_xor(pre: List[int], l: int, r: int) -> int:
    """
    XOR of nums[l..r] (0-indexed, inclusive) in O(1).

    >>> pre = build_prefix_xor([1,3,5,7]) -> [0,1,2,7,0]
    >>> range_xor(pre, 0, 3)
    0
    >>> range_xor(pre, 1, 2)
    6
    """
    return pre[r + 1] ^ pre[l]


# ----------------------------------------------------------
# Mathematical O(1) Prefix XOR: Range [1..N] and [L..R]
# ----------------------------------------------------------
# The prefix XOR of consecutive integers 1 to N repeats every 4:
#   n % 4 == 0:  n
#   n % 4 == 1:  1
#   n % 4 == 2:  n + 1
#   n % 4 == 3:  0
#
# Use case:
#   Compute XOR of range [l, r] in O(1) time and O(1) space:
#   XOR(l..r) = XOR(1..r) ^ XOR(1..l-1)
# ----------------------------------------------------------
def xor_1_to_n(n: int) -> int:
    """
    Compute XOR sum of numbers from 1 to n in O(1) time and O(1) space.

    >>> [xor_1_to_n(i) for i in range(1, 9)]
    [1, 3, 0, 4, 1, 7, 0, 8]
    >>> xor_1_to_n(0)
    0
    >>> xor_1_to_n(4)
    4
    >>> xor_1_to_n(5)
    1
    """
    if n <= 0:
        return 0
    rem = n % 4
    if rem == 0:
        return n
    elif rem == 1:
        return 1
    elif rem == 2:
        return n + 1
    else:
        return 0


def range_xor_math(l: int, r: int) -> int:
    """
    Compute XOR of all integers in [l, r] in O(1) without arrays.

    >>> range_xor_math(3, 6)   # 3 ^ 4 ^ 5 ^ 6 = 4
    4
    >>> range_xor_math(1, 4)   # 1 ^ 2 ^ 3 ^ 4 = 4
    4
    >>> range_xor_math(5, 5)
    5
    """
    return xor_1_to_n(r) ^ xor_1_to_n(l - 1)


# ----------------------------------------------------------
# LC 1310: XOR Queries of a Subarray  (Medium)
# ----------------------------------------------------------
# Given arr and queries[i]=[l,r], return XOR of arr[l..r].
# ----------------------------------------------------------
def xor_queries(arr: List[int], queries: List[List[int]]) -> List[int]:
    """
    >>> xor_queries([1,3,4,8],[[0,1],[1,2],[0,3],[3,3]])
    [2, 7, 14, 8]
    """
    pre = build_prefix_xor(arr)
    return [pre[r + 1] ^ pre[l] for l, r in queries]


# ----------------------------------------------------------
# Count subarrays with XOR = k  (general)
# ----------------------------------------------------------
# For each r: count previous l where prefix[l] = prefix[r+1] ^ k.
# HashMap stores frequency of each prefix XOR seen so far.
#
# nums=[5,6,7,8,9], k=5
# pre:  [0,5,3,4,12,5]
# r=0: xor=5, need 5^5=0 -> count[0]=1 -> ans=1
# r=1: xor=3, need 3^5=6 -> count[6]=0 -> ans=1
# r=2: xor=4, need 4^5=1 -> ans=1
# r=3: xor=12,need 12^5=9 -> ans=1
# r=4: xor=5, need 5^5=0 -> count[0]=1 -> ans=2
# Answer: 2  (subarrays [5] and [5,6,7,8,9])
# ----------------------------------------------------------
def count_subarrays_xor_k(nums: List[int], k: int) -> int:
    """
    Count subarrays whose XOR equals k.

    >>> count_subarrays_xor_k([4,2,2,6,4], 6)
    4
    >>> count_subarrays_xor_k([5,6,7,8,9], 5)
    2
    >>> count_subarrays_xor_k([1,2,3], 0)
    1
    """
    count       = defaultdict(int)
    count[0]    = 1    # empty prefix
    xor_so_far  = 0
    ans         = 0

    for n in nums:
        xor_so_far ^= n
        ans += count[xor_so_far ^ k]   # prefixes that pair to give k
        count[xor_so_far] += 1

    return ans


# ----------------------------------------------------------
# LC 1442: Count Triplets with Equal XOR Halves  (Medium)
# ----------------------------------------------------------
# Find i < j <= k such that XOR(arr[i..j-1]) == XOR(arr[j..k]).
#
# Let a = XOR(arr[i..j-1]), b = XOR(arr[j..k]).
# a == b  ⟺  a ^ b = 0  ⟺  XOR(arr[i..k]) = 0.
# So we need XOR(arr[i..k]) = 0 for all valid (i,j,k).
# For each such pair (i,k), any j in (i,k] works -> count = k-i.
# ----------------------------------------------------------
def count_triplets(arr: List[int]) -> int:
    """
    >>> count_triplets([2,3,1,6,7])
    4
    >>> count_triplets([1,1,1,1,1])
    10
    """
    n   = len(arr)
    pre = build_prefix_xor(arr)
    ans = 0

    for i in range(n):
        for k in range(i + 1, n):
            if pre[k + 1] ^ pre[i] == 0:   # XOR(arr[i..k]) = 0
                ans += k - i               # j can be i+1..k -> k-i choices

    return ans


# ----------------------------------------------------------
# LC 421: Maximum XOR of Two Numbers  (Medium)
# ----------------------------------------------------------
# Find max (nums[i] ^ nums[j]) for all i,j.
#
# Trie approach: build a binary trie of all numbers bit by bit
# (from MSB to LSB). For each number, greedily pick the opposite
# bit at each level to maximise XOR.
# ----------------------------------------------------------
class _TrieNode:
    __slots__ = ('children',)
    def __init__(self):
        self.children = {}


def find_maximum_xor(nums: List[int]) -> int:
    """
    >>> find_maximum_xor([3,10,5,25,2,8])
    28
    >>> find_maximum_xor([14,70,53,83,49,91,36,80,92,51,66,70])
    127
    """
    root = _TrieNode()

    # Build trie (31 bits, MSB first)
    for n in nums:
        node = root
        for i in range(30, -1, -1):
            bit = (n >> i) & 1
            if bit not in node.children:
                node.children[bit] = _TrieNode()
            node = node.children[bit]

    # Query: for each number, try to go opposite bit at each level
    max_xor = 0
    for n in nums:
        node    = root
        cur_xor = 0
        for i in range(30, -1, -1):
            bit      = (n >> i) & 1
            opposite = 1 - bit
            if opposite in node.children:
                cur_xor |= (1 << i)
                node     = node.children[opposite]
            else:
                node = node.children[bit]
        max_xor = max(max_xor, cur_xor)

    return max_xor


# ----------------------------------------------------------
# Maximum XOR via prefix XOR + Gaussian Basis (GF2)
# ----------------------------------------------------------
def max_xor_basis(nums: List[int]) -> int:
    """
    Build a linear basis over GF(2).
    Any subset XOR is representable; find the max achievable subset XOR.

    >>> max_xor_basis([3,10,5,25,2,8])  # 25 ^ 2 ^ 8 = 31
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


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("Prefix XOR Array Build + Range Query")
    print("=" * 55)
    nums = [1, 3, 5, 7]
    pre  = build_prefix_xor(nums)
    print(f"  nums = {nums}")
    print(f"  pre  = {pre}")
    for l, r in [(0,3),(1,2),(0,0),(2,3)]:
        print(f"  XOR[{l}..{r}] = {range_xor(pre, l, r)}")

    print("\n" + "=" * 55)
    print("LC 1310 -- XOR Queries")
    print("=" * 55)
    arr = [1,3,4,8]; queries = [[0,1],[1,2],[0,3],[3,3]]
    r = xor_queries(arr, queries)
    print(f"  arr={arr}, queries={queries}")
    print(f"  -> {r}  {'[OK]' if r==[2,7,14,8] else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("Mathematical O(1) XOR Sum [1..N] & [L..R]")
    print("=" * 55)
    print(f"  XOR(1..8): {[xor_1_to_n(i) for i in range(1, 9)]}")
    print(f"  XOR(3..6): formula={range_xor_math(3, 6)}, brute={3^4^5^6}  "
          f"{'[OK]' if range_xor_math(3,6)==(3^4^5^6) else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("Count Subarrays with XOR = k")
    print("=" * 55)
    for nums, k, exp in [([4,2,2,6,4],6,4),([5,6,7,8,9],5,2),([1,2,3],0,1)]:
        r = count_subarrays_xor_k(nums, k)
        print(f"  {nums}, k={k} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 1442 -- Count Triplets")
    print("=" * 55)
    for arr, exp in [([2,3,1,6,7],4),([1,1,1,1,1],10)]:
        r = count_triplets(arr)
        print(f"  {arr} -> {r}  {'[OK]' if r==exp else '[FAIL]'}")

    print("\n" + "=" * 55)
    print("LC 421 -- Maximum XOR (Two Numbers Trie vs Any Subset Basis)")
    print("=" * 55)
    nums = [3, 10, 5, 25, 2, 8]
    r1 = find_maximum_xor(nums)       # max XOR of two numbers: 5 ^ 25 = 28
    r2 = max_xor_basis(nums)          # max XOR of any subset: 25 ^ 2 ^ 8 = 31
    print(f"  {nums}")
    print(f"  Two numbers (Trie): {r1} (exp=28) {'[OK]' if r1==28 else '[FAIL]'}")
    print(f"  Any subset (Basis): {r2} (exp=31) {'[OK]' if r2==31 else '[FAIL]'}")
