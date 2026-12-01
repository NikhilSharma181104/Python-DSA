# ============================================================
# Smallest Range Covering Elements from K Lists  (LeetCode 632 - Hard)
# ============================================================
# Given k sorted lists, find the smallest range [a,b] such
# that there is at least one number from each list in [a,b].
#
# nums = [[4,10,15,24,26],[0,9,12,20],[5,18,22,30]]
# Output: [20, 24]
#   24 from list0, 20 from list1, 22 from list2 → range = [20,24] size 4
#
# Approach: K-way merge with a sliding window
#   - Min-heap holds one element from each list (current "window")
#   - Track the current maximum across all heap elements
#   - Range = [heap_min, current_max]
#   - Pop the minimum, advance that list's pointer
#   - When any list is exhausted, we're done (can't cover all lists)
#
# Time:  O(n log k)  n=total elements
# Space: O(k)
# ============================================================

import heapq
from typing import List


def smallest_range(nums: List[List[int]]) -> List[int]:
    # Heap: (value, list_index, element_index)
    heap = []
    current_max = float("-inf")

    # Seed with first element of each list, track overall max
    for i, lst in enumerate(nums):
        heapq.heappush(heap, (lst[0], i, 0))
        current_max = max(current_max, lst[0])

    best_range = [heap[0][0], current_max]   # initial range

    while heap:
        val, list_idx, elem_idx = heapq.heappop(heap)

        # Current range = [val (min of heap), current_max]
        if current_max - val < best_range[1] - best_range[0]:
            best_range = [val, current_max]

        # Advance the list that had the minimum
        next_idx = elem_idx + 1
        if next_idx >= len(nums[list_idx]):
            break   # this list is exhausted — can't cover all lists anymore

        next_val = nums[list_idx][next_idx]
        heapq.heappush(heap, (next_val, list_idx, next_idx))
        current_max = max(current_max, next_val)

    return best_range


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print(smallest_range([[4,10,15,24,26],[0,9,12,20],[5,18,22,30]]))
    # [20, 24]

    print(smallest_range([[1,2,3],[1,2,3],[1,2,3]]))
    # [1, 1]
