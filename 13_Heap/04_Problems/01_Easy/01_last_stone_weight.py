# ============================================================
# Last Stone Weight  (LeetCode 1046 - Easy)
# ============================================================
# Stones with weights. Each turn smash the two heaviest:
#   - If equal → both destroyed
#   - If unequal → heavier becomes (heavy - light)
# Return weight of last stone (or 0 if none remain).
#
# stones = [2,7,4,1,8,1]  →  1
#
# Max-heap gives the two heaviest each turn.
# Time: O(n log n)  Space: O(n)
# ============================================================

import heapq
from typing import List


def last_stone_weight(stones: List[int]) -> int:
    # Max-heap via negation
    heap = [-s for s in stones]
    heapq.heapify(heap)

    while len(heap) > 1:
        heavy = -heapq.heappop(heap)
        light = -heapq.heappop(heap)
        if heavy != light:
            heapq.heappush(heap, -(heavy - light))

    return -heap[0] if heap else 0


if __name__ == "__main__":
    print(last_stone_weight([2, 7, 4, 1, 8, 1]))   # 1
    print(last_stone_weight([1]))                    # 1
