# ============================================================
# IPO  (LeetCode 502 - Hard)
# ============================================================
# You can do at most k projects. Each project has a profit[i]
# and a capital[i] (minimum capital needed to start it).
# Start with capital w. Maximise final capital.
#
# Two-heap greedy:
#   min-heap (by capital): all projects sorted by requirement.
#   max-heap (by profit):  projects currently affordable.
#
# At each of k steps:
#   1. Move all projects with capital <= w into max-heap.
#   2. Pick the most profitable available project → w += profit.
#   3. If no project affordable → stop early.
#
# k=2, w=0, profits=[1,2,3], capital=[0,1,1]
#   projects sorted by capital: [(0,1),(1,2),(1,3)]
#   Step 1: unlock (0,1) → max-heap=[-1]
#           pick profit=1, w=1
#   Step 2: unlock (1,2),(1,3) → max-heap=[-3,-2]
#           pick profit=3, w=4
#   Answer: 4
#
# Time: O(n log n + k log n)  Space: O(n)
# ============================================================

import heapq
from typing import List


def find_maximised_capital(k: int, w: int,
                            profits: List[int],
                            capital: List[int]) -> int:
    """
    >>> find_maximised_capital(2, 0, [1,2,3], [0,1,1])
    4
    >>> find_maximised_capital(3, 0, [1,2,3], [0,1,2])
    6
    >>> find_maximised_capital(1, 0, [1,2,3], [1,1,2])
    0
    >>> find_maximised_capital(2, 1, [1,2,3], [1,1,2])
    5
    """
    # Min-heap by capital: (capital_required, profit)
    min_cap: List = sorted(zip(capital, profits))
    heapq.heapify(min_cap)
    max_profit: List[int] = []   # max-heap of profits (negated)
    i = 0

    for _ in range(k):
        # Unlock all affordable projects
        while min_cap and min_cap[0][0] <= w:
            cap, prof = heapq.heappop(min_cap)
            heapq.heappush(max_profit, -prof)

        if not max_profit:
            break   # no project affordable

        w += -heapq.heappop(max_profit)

    return w


if __name__ == "__main__":
    cases = [
        (2, 0, [1,2,3], [0,1,1], 4),
        (3, 0, [1,2,3], [0,1,2], 6),
        (1, 0, [1,2,3], [1,1,2], 0),
        (2, 1, [1,2,3], [1,1,2], 5),
        (3, 0, [1,2,3], [0,0,0], 6),
    ]
    for k, w, prof, cap, exp in cases:
        r = find_maximised_capital(k, w, prof, cap)
        print(f"  k={k}, w={w}, profits={prof}, capital={cap} → {r}  "
              f"{'✓' if r==exp else '✗'}")
