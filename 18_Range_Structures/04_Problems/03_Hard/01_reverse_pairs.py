# ============================================================
# Reverse Pairs  (LeetCode 493 - Hard)
# ============================================================
# Count pairs (i, j) where i < j and nums[i] > 2 * nums[j].
#
# Two approaches:
#
# A) Merge Sort (O(n log n) time, O(n) space):
#    During merge, for each element in right half, count elements
#    in left half that are > 2 * right_element (two pointers).
#    Then do a normal merge.
#
# B) BIT + Coordinate Compression (O(n log n)):
#    Process right to left.
#    For each nums[i]: count how many already-inserted values
#    are in range [2*nums[i]+1 .. ∞].
#    But BIT handles prefix queries, so use: total_inserted - prefix(rank(2*nums[i])).
#
# Merge Sort approach (simpler, cleaner):
# nums = [1,3,2,3,1]:
#   Merge [1,3] and [2]: left=[1,3], right=[2]
#     For right[0]=2: left elements > 4 → 0 pairs
#   Merge [3,1]: left=[3], right=[1]
#     For right[0]=1: left elements > 2 → 1 pair (3 > 2)
#   Merge [1,2,3] and [1,3]: more pairs...
#   Total = 2 ✓
#
# Time: O(n log n)  Space: O(n)
# ============================================================

from typing import List


def reverse_pairs_merge_sort(nums: List[int]) -> int:
    """
    >>> reverse_pairs_merge_sort([1,3,2,3,1])
    2
    >>> reverse_pairs_merge_sort([2,4,3,5,1])
    3
    >>> reverse_pairs_merge_sort([])
    0
    """
    def merge_count(arr: List[int]) -> int:
        if len(arr) <= 1:
            return 0
        mid   = len(arr) >> 1
        left  = arr[:mid]
        right = arr[mid:]

        count  = merge_count(left) + merge_count(right)

        # Count pairs: left[i] > 2 * right[j]
        j = 0
        for i in range(len(left)):
            while j < len(right) and left[i] > 2 * right[j]:
                j += 1
            count += j

        # Standard merge (in-place into arr)
        merged = []
        li = ri = 0
        while li < len(left) and ri < len(right):
            if left[li] <= right[ri]:
                merged.append(left[li]); li += 1
            else:
                merged.append(right[ri]); ri += 1
        merged.extend(left[li:])
        merged.extend(right[ri:])
        arr[:] = merged
        return count

    return merge_count(nums[:])


def reverse_pairs_bit(nums: List[int]) -> int:
    """
    BIT + coordinate compression approach.
    Counts pairs (i,j) where i<j and nums[i] > 2*nums[j].

    >>> reverse_pairs_bit([1,3,2,3,1])
    2
    >>> reverse_pairs_bit([2,4,3,5,1])
    3
    """
    # Coordinate compress ALL relevant values: nums[i] and 2*nums[j]
    all_vals      = sorted(set(nums) | {2 * v for v in nums})
    rank          = {v: i + 1 for i, v in enumerate(all_vals)}
    n_ranks       = len(all_vals)

    bit = [0] * (n_ranks + 2)

    def add(i: int) -> None:
        while i <= n_ranks:
            bit[i] += 1
            i      += i & (-i)

    def prefix(i: int) -> int:
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & (-i)
        return s

    def suffix(i: int) -> int:
        """Count of elements with rank > i."""
        return prefix(n_ranks) - prefix(i)

    count = 0
    for x in nums:
        # Count already-inserted elements with rank > rank(2*x)
        count += suffix(rank[2 * x])
        add(rank[x])

    return count


if __name__ == "__main__":
    cases = [([1,3,2,3,1],2),([2,4,3,5,1],3),([],0),([5,4,3,2,1],4)]
    print("=== Merge Sort ===")
    for nums, exp in cases:
        r = reverse_pairs_merge_sort(nums[:])
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")
    print("=== BIT ===")
    for nums, exp in cases:
        r = reverse_pairs_bit(nums[:])
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")
