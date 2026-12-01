# ============================================================
# Huffman / Merge Cost Pattern — Minimum Cost Merging
# ============================================================
# Repeatedly merge two elements; pay their sum as cost.
# Merged result re-enters the pool.
# Greedy: always merge the TWO SMALLEST elements first.
#
# Why? Larger elements participate in more future merges.
# Merging small things first keeps accumulated costs low.
# Provable by exchange argument (same logic as Huffman coding).
#
# Ropes [4, 3, 2, 6]:
#   Heapify → [2, 3, 4, 6]
#   Merge 2+3=5,  cost=5   heap=[4,5,6]
#   Merge 4+5=9,  cost=9   heap=[6,9]
#   Merge 6+9=15, cost=15  heap=[15]
#   Total cost = 5+9+15 = 29  (vs naive: 38)
#
# Data structure: Min-Heap  →  O(n log n) / O(n)
# ============================================================

import heapq
from typing import List


# ----------------------------------------------------------
# Core: Minimum Cost to Connect Ropes  (GFG / LC 1167 variant)
# ----------------------------------------------------------
def min_cost_ropes(ropes: List[int]) -> int:
    """
    Return minimum cost to connect all ropes into one.
    Cost of connecting two ropes = sum of their lengths.

    >>> min_cost_ropes([4, 3, 2, 6])
    29
    >>> min_cost_ropes([1, 2, 3])
    9
    >>> min_cost_ropes([5])
    0
    >>> min_cost_ropes([])
    0
    >>> min_cost_ropes([1, 1, 1, 1])
    8
    """
    if len(ropes) <= 1:
        return 0

    heap = ropes[:]
    heapq.heapify(heap)
    total = 0

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost   = a + b
        total += cost
        heapq.heappush(heap, cost)

    return total


# ----------------------------------------------------------
# LC 1167: Minimum Cost to Connect Sticks  (Medium)
# ----------------------------------------------------------
# Identical problem to connect ropes. Added separately so the
# LeetCode naming is clear.
# ----------------------------------------------------------
def connect_sticks(sticks: List[int]) -> int:
    """
    >>> connect_sticks([2, 4, 3])
    14
    >>> connect_sticks([1, 8, 3, 5])
    30
    >>> connect_sticks([5])
    0
    """
    return min_cost_ropes(sticks)


# ----------------------------------------------------------
# LC 502: IPO — Maximise Capital After k Projects  (Hard)
# ----------------------------------------------------------
# You have `w` initial capital. Each project has a (profit, capital)
# requirement — you can start it only if current capital >= capital[i].
# Pick at most k projects to maximise final capital.
#
# Two-heap greedy:
#   min-heap by capital: all locked projects sorted by requirement
#   max-heap by profit:  all projects currently affordable
#
# At each step:
#   1. Move all projects with capital <= w into the max-heap.
#   2. Pick the most profitable one → w += profit.
#   3. Repeat k times.
#
# Trace — k=2, w=0, profits=[1,2,3], capital=[0,1,1]:
#   projects sorted by capital: [(0,1),(1,2),(1,3)]
#   Step 1: unlock (0,1) → max-heap=[-1]; pick profit=1, w=1
#   Step 2: unlock (1,2),(1,3) → max-heap=[-3,-2]; pick profit=3, w=4
#   Answer: 4
# ----------------------------------------------------------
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
    """
    # Min-heap: (capital_required, profit)
    locked: List = sorted(zip(capital, profits))
    locked_heap  = list(locked)
    heapq.heapify(locked_heap)   # min-heap by capital

    available: List[int] = []   # max-heap by profit (negate)
    i = 0

    for _ in range(k):
        # Unlock all projects we can afford
        while locked_heap and locked_heap[0][0] <= w:
            cap, prof = heapq.heappop(locked_heap)
            heapq.heappush(available, -prof)   # negate for max-heap

        if not available:
            break   # no project affordable → stop

        w += -heapq.heappop(available)   # take most profitable

    return w


# ----------------------------------------------------------
# Variant: show step-by-step merge trace
# ----------------------------------------------------------
def min_cost_ropes_traced(ropes: List[int]) -> int:
    """Same as min_cost_ropes but prints each merge step."""
    if len(ropes) <= 1:
        print(f"  Single element {ropes} → cost = 0")
        return 0

    heap = ropes[:]
    heapq.heapify(heap)
    total = 0
    step  = 1

    print(f"  Initial heap: {sorted(heap)}")
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost   = a + b
        total += cost
        heapq.heappush(heap, cost)
        print(f"  Step {step}: merge {a}+{b}={cost}  "
              f"running total={total}  heap={sorted(heap)}")
        step += 1

    print(f"  Total cost = {total}")
    return total


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("Minimum Cost to Connect Ropes")
    print("=" * 55)
    cases = [
        ([4, 3, 2, 6],    29),
        ([1, 2, 3],        9),
        ([1, 1, 1, 1],     8),
        ([5],              0),
        ([10, 20],        30),
    ]
    for ropes, exp in cases:
        r = min_cost_ropes(ropes[:])
        print(f"  {ropes} → {r}  {'✓' if r==exp else '✗'}")

    print("\n=== Step-by-step trace: [4,3,2,6] ===")
    min_cost_ropes_traced([4, 3, 2, 6])

    print("\n" + "=" * 55)
    print("LC 1167 — Connect Sticks")
    print("=" * 55)
    lc_cases = [
        ([2, 4, 3],    14),
        ([1, 8, 3, 5], 30),
    ]
    for sticks, exp in lc_cases:
        r = connect_sticks(sticks[:])
        print(f"  {sticks} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 502 — IPO")
    print("=" * 55)
    ipo_cases = [
        (2, 0, [1,2,3], [0,1,1], 4),
        (3, 0, [1,2,3], [0,1,2], 6),
        (1, 0, [1,2,3], [1,1,2], 0),
    ]
    for k, w, prof, cap, exp in ipo_cases:
        r = find_maximised_capital(k, w, prof, cap)
        print(f"  k={k}, w={w}, profits={prof}, capital={cap}")
        print(f"  → final capital={r}  {'✓' if r==exp else '✗'}")
