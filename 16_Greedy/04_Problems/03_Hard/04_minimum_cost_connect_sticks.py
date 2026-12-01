# ============================================================
# Minimum Cost to Connect Sticks  (LeetCode 1167 - Medium/Hard)
# ============================================================
# See 03_Patterns/05_Huffman_Merge_Cost/01_merge_cost.py for full explanation.
#
# Merge sticks pairwise. Cost = sum of two merged sticks.
# Greedy: always merge the two SMALLEST sticks first (min-heap).
#
# sticks = [2,4,3]
# Heap: [2,3,4]
# Merge 2+3=5, cost=5   heap=[4,5]
# Merge 4+5=9, cost=9   heap=[9]
# Total: 14
#
# Why smallest first? Larger sticks get added to totals more times.
# Merging small things first minimises how many times large values
# accumulate in the running sum.
#
# Time: O(n log n)  Space: O(n)
# ============================================================

import heapq
from typing import List


def connect_sticks(sticks: List[int]) -> int:
    """
    >>> connect_sticks([2,4,3])
    14
    >>> connect_sticks([1,8,3,5])
    30
    >>> connect_sticks([5])
    0
    >>> connect_sticks([1,1,1,1])
    8
    """
    if len(sticks) <= 1:
        return 0

    heapq.heapify(sticks)
    total = 0

    while len(sticks) > 1:
        a = heapq.heappop(sticks)
        b = heapq.heappop(sticks)
        cost   = a + b
        total += cost
        heapq.heappush(sticks, cost)

    return total


if __name__ == "__main__":
    cases = [
        ([2,4,3],    14),
        ([1,8,3,5],  30),
        ([5],         0),
        ([1,1,1,1],   8),
        ([1,2,3,4,5], 33),
    ]
    for sticks, exp in cases:
        r = connect_sticks(sticks[:])
        print(f"  {sticks} → {r}  {'✓' if r==exp else '✗'}")
