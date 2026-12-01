# ============================================================
# Jump Game II  (LeetCode 45 - Medium/Hard)
# ============================================================
# See 03_Patterns/04_Jump_Game_Pattern/01_jump_game.py for full explanation.
#
# Minimum jumps to reach the last index. Greedy BFS layers.
# Track current layer end and furthest reachable index.
# When we exhaust current layer → we must jump → jumps++.
#
# nums = [2,3,1,1,4]
# jumps=0, end=0, far=0
# i=0: far=2; i==end → jumps=1, end=2
# i=1: far=4
# i=2: far=4; i==end → jumps=2, end=4 ≥ 4 → done
# Answer: 2
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def jump(nums: List[int]) -> int:
    """
    >>> jump([2,3,1,1,4])
    2
    >>> jump([2,3,0,1,4])
    2
    >>> jump([0])
    0
    >>> jump([1,1,1,1,1])
    4
    """
    n    = len(nums)
    if n == 1:
        return 0
    jumps = current_end = furthest = 0
    for i in range(n - 1):
        furthest = max(furthest, i + nums[i])
        if i == current_end:
            jumps      += 1
            current_end = furthest
            if current_end >= n - 1:
                break
    return jumps


if __name__ == "__main__":
    cases = [
        ([2,3,1,1,4], 2),
        ([2,3,0,1,4], 2),
        ([0],         0),
        ([1,1,1,1,1], 4),
        ([5,9,3,2,1,0,2,3,3,1,0,0], 3),
    ]
    for nums, exp in cases:
        r = jump(nums[:])
        print(f"  {nums} → {r} jumps  {'✓' if r==exp else '✗'}")
