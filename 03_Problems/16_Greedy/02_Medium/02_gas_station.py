# ============================================================
# Gas Station  (LeetCode 134 - Medium)
# ============================================================
# Circular route of n stations. gas[i] = fuel at station i.
# cost[i] = fuel to travel from i to i+1 (circular).
# Find starting station to complete the full circuit. Return -1
# if impossible.
#
# Key observations:
#   1. If sum(gas) < sum(cost) → impossible → return -1.
#   2. If a valid starting station exists, it is UNIQUE.
#   3. Greedy: if running tank < 0 after station i,
#      NO station in [start..i] can be the answer.
#      Reset start = i+1, tank = 0.
#
# Proof for observation 3:
#   If we can't reach i+1 from start, any station s in [start..i]
#   has even less fuel when it arrives at i (it starts with gas[s]
#   but passes through all the same deficits as start did from s onward).
#
# gas  = [1,2,3,4,5]
# cost = [3,4,5,1,2]
#   total_gas=15, total_cost=15 → possible
#   i=0: tank=1-3=-2 < 0 → start=1, tank=0
#   i=1: tank=2-4=-2 < 0 → start=2, tank=0
#   i=2: tank=3-5=-2 < 0 → start=3, tank=0
#   i=3: tank=4-1=3
#   i=4: tank=3+5-2=6
#   Return 3  ✓
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    """
    >>> can_complete_circuit([1,2,3,4,5],[3,4,5,1,2])
    3
    >>> can_complete_circuit([2,3,4],[3,4,3])
    -1
    >>> can_complete_circuit([5,1,2,3,4],[4,4,1,5,1])
    4
    >>> can_complete_circuit([3,1,1],[1,2,2])
    0
    """
    if sum(gas) < sum(cost):
        return -1

    tank  = 0
    start = 0

    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank  = 0

    return start


if __name__ == "__main__":
    cases = [
        ([1,2,3,4,5], [3,4,5,1,2], 3),
        ([2,3,4],     [3,4,3],    -1),
        ([5,1,2,3,4], [4,4,1,5,1], 4),
        ([3,1,1],     [1,2,2],     0),
        ([4],         [5],        -1),
        ([5],         [4],         0),
    ]
    for gas, cost, exp in cases:
        r = can_complete_circuit(gas, cost)
        print(f"  gas={gas}, cost={cost} → {r}  {'✓' if r==exp else '✗'}")
