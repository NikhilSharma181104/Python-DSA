# ============================================================
# Jump Game Pattern — Reachability on Arrays
# ============================================================
# Core greedy: maintain `furthest` = max index reachable so far.
# At each position i:
#   - if i > furthest → unreachable
#   - else update furthest = max(furthest, i + nums[i])
#
# This file covers:
#   LC 55  — Jump Game I     (can you reach the end?)
#   LC 45  — Jump Game II    (minimum jumps to reach end)
#   LC 134 — Gas Station     (circular jump variant)
#   LC 1306 — Jump Game III  (±jumps, reach zero)
#
# Time: O(n)  Space: O(1)  for all greedy solutions below
# ============================================================

from typing import List
from collections import deque


# ----------------------------------------------------------
# LC 55: Jump Game I  (Medium)
# ----------------------------------------------------------
# Each nums[i] = max jump length at position i.
# Return True if you can reach the last index from index 0.
#
# Trace — [2,3,1,1,4]:
#   i=0: 0<=0 → furthest=max(0,0+2)=2
#   i=1: 1<=2 → furthest=max(2,1+3)=4 ≥ 4 → True
#
# Trace — [3,2,1,0,4]:
#   i=0: furthest=3
#   i=1: furthest=3
#   i=2: furthest=3
#   i=3: furthest=3
#   i=4: 4 > 3 → False
# ----------------------------------------------------------
def can_jump(nums: List[int]) -> bool:
    """
    >>> can_jump([2,3,1,1,4])
    True
    >>> can_jump([3,2,1,0,4])
    False
    >>> can_jump([0])
    True
    >>> can_jump([2,0,0])
    True
    """
    furthest = 0
    for i in range(len(nums)):
        if i > furthest:
            return False
        furthest = max(furthest, i + nums[i])
        if furthest >= len(nums) - 1:
            return True
    return True


# ----------------------------------------------------------
# LC 45: Jump Game II  (Medium)
# ----------------------------------------------------------
# Return the minimum number of jumps to reach the last index.
# Guaranteed: you can always reach the end.
#
# Greedy BFS (layer-by-layer):
#   - current_end = right boundary of current jump layer
#   - furthest    = max reach within current layer
#   - When we exhaust current layer (i == current_end),
#     we must take a jump → jumps++, expand to furthest.
#
# Trace — [2,3,1,1,4]  (n=5, last=4):
#   jumps=0, current_end=0, furthest=0
#   i=0: furthest=2; i==current_end → jumps=1, current_end=2
#   i=1: furthest=4
#   i=2: furthest=4; i==current_end → jumps=2, current_end=4 ≥ 4 → stop
#   Answer: 2
#
# Trace — [2,3,0,1,4]:
#   i=0: furthest=2 → jumps=1, end=2
#   i=1: furthest=4
#   i=2: furthest=4 → jumps=2, end=4 → stop
#   Answer: 2
# ----------------------------------------------------------
def jump(nums: List[int]) -> int:
    """
    >>> jump([2,3,1,1,4])
    2
    >>> jump([2,3,0,1,4])
    2
    >>> jump([1,2,3])
    2
    >>> jump([0])
    0
    >>> jump([1])
    0
    """
    n           = len(nums)
    jumps       = 0
    current_end = 0
    furthest    = 0

    for i in range(n - 1):            # never need to jump from last index
        furthest = max(furthest, i + nums[i])
        if i == current_end:          # must use a jump at boundary
            jumps      += 1
            current_end = furthest
            if current_end >= n - 1:
                break

    return jumps


# ----------------------------------------------------------
# LC 134: Gas Station  (Medium)
# ----------------------------------------------------------
# Circular route of n stations. gas[i] = fuel at station i.
# cost[i] = fuel to travel from i to i+1.
# Find the starting station index from which you can complete
# the full circuit. Return -1 if impossible.
#
# Key observations:
#   1. If total(gas) < total(cost) → impossible (-1).
#   2. If a solution exists, it is unique.
#   3. Greedy: if running tank drops below 0 after station i,
#      then no station in [start..i] can be the answer.
#      Reset start = i+1, tank = 0.
#
# Trace — gas=[1,2,3,4,5], cost=[3,4,5,1,2]:
#   total_gas=15, total_cost=15 → possible
#   i=0: tank=1-3=-2 < 0 → start=1, tank=0
#   i=1: tank=0+2-4=-2 < 0 → start=2, tank=0
#   i=2: tank=0+3-5=-2 < 0 → start=3, tank=0
#   i=3: tank=0+4-1=3
#   i=4: tank=3+5-2=6
#   Candidate start=3; total valid → return 3
# ----------------------------------------------------------
def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    """
    >>> can_complete_circuit([1,2,3,4,5],[3,4,5,1,2])
    3
    >>> can_complete_circuit([2,3,4],[3,4,3])
    -1
    >>> can_complete_circuit([5,1,2,3,4],[4,4,1,5,1])
    4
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


# ----------------------------------------------------------
# LC 1306: Jump Game III  (Medium)
# ----------------------------------------------------------
# From index i you can jump to i+arr[i] or i-arr[i].
# Starting from `start`, can you reach any index with value 0?
# BFS / DFS — not pure greedy but related to jump reachability.
# ----------------------------------------------------------
def can_reach_zero(arr: List[int], start: int) -> bool:
    """
    >>> can_reach_zero([4,2,3,0,3,1,2], 5)
    True
    >>> can_reach_zero([4,2,3,0,3,1,2], 0)
    True
    >>> can_reach_zero([3,0,2,1,2], 2)
    False
    """
    n       = len(arr)
    visited = set()
    queue   = deque([start])

    while queue:
        i = queue.popleft()
        if arr[i] == 0:
            return True
        if i in visited:
            continue
        visited.add(i)
        for nxt in (i + arr[i], i - arr[i]):
            if 0 <= nxt < n and nxt not in visited:
                queue.append(nxt)

    return False


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("LC 55 — Jump Game I")
    print("=" * 55)
    cases_55 = [
        ([2,3,1,1,4],  True),
        ([3,2,1,0,4],  False),
        ([0],           True),
        ([2,0,0],       True),
        ([1,0,0],       False),
    ]
    for nums, exp in cases_55:
        r = can_jump(nums[:])
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 45 — Jump Game II")
    print("=" * 55)
    cases_45 = [
        ([2,3,1,1,4], 2),
        ([2,3,0,1,4], 2),
        ([1,2,3],      2),
        ([0],          0),
        ([1,1,1,1],    3),
    ]
    for nums, exp in cases_45:
        r = jump(nums[:])
        print(f"  {nums} → {r} jumps  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 134 — Gas Station")
    print("=" * 55)
    cases_134 = [
        ([1,2,3,4,5], [3,4,5,1,2], 3),
        ([2,3,4],     [3,4,3],    -1),
        ([5,1,2,3,4], [4,4,1,5,1], 4),
    ]
    for gas, cost, exp in cases_134:
        r = can_complete_circuit(gas, cost)
        print(f"  gas={gas}, cost={cost} → start={r}  {'✓' if r==exp else '✗'}")

    print("\n" + "=" * 55)
    print("LC 1306 — Jump Game III")
    print("=" * 55)
    cases_1306 = [
        ([4,2,3,0,3,1,2], 5, True),
        ([4,2,3,0,3,1,2], 0, True),
        ([3,0,2,1,2],     2, False),
    ]
    for arr, start, exp in cases_1306:
        r = can_reach_zero(arr, start)
        print(f"  arr={arr}, start={start} → {r}  {'✓' if r==exp else '✗'}")
