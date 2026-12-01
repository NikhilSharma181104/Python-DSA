# ============================================================
# Jump Game  (LeetCode 55 - Medium)
# ============================================================
# See 03_Patterns/04_Jump_Game_Pattern/01_jump_game.py for full explanation.
#
# Greedy: track furthest reachable index.
# If i > furthest at any point → unreachable → False.
#
# nums = [2,3,1,1,4] → True
# nums = [3,2,1,0,4] → False
#
# Time: O(n)  Space: O(1)
# ============================================================

from typing import List


def can_jump(nums: List[int]) -> bool:
    """
    >>> can_jump([2,3,1,1,4])
    True
    >>> can_jump([3,2,1,0,4])
    False
    >>> can_jump([0])
    True
    """
    furthest = 0
    for i, val in enumerate(nums):
        if i > furthest:
            return False
        furthest = max(furthest, i + val)
    return True


# ----------------------------------------------------------
# LC 45: Jump Game II — Minimum Jumps  (Medium)
# ============================================================
# Greedy BFS layers: track current layer end and furthest reach.
# When we reach the end of a layer → we must have jumped → jumps++.
# ----------------------------------------------------------
def jump(nums: List[int]) -> int:
    """
    >>> jump([2,3,1,1,4])
    2
    >>> jump([2,3,0,1,4])
    2
    >>> jump([1])
    0
    """
    jumps = current_end = furthest = 0
    for i in range(len(nums) - 1):
        furthest = max(furthest, i + nums[i])
        if i == current_end:
            jumps      += 1
            current_end = furthest
            if current_end >= len(nums) - 1:
                break
    return jumps


if __name__ == "__main__":
    print("=== LC 55 — Jump Game I ===")
    for nums, exp in [([2,3,1,1,4],True),([3,2,1,0,4],False),([0],True)]:
        r = can_jump(nums[:])
        print(f"  {nums} → {r}  {'✓' if r==exp else '✗'}")

    print("\n=== LC 45 — Jump Game II ===")
    for nums, exp in [([2,3,1,1,4],2),([2,3,0,1,4],2),([1],0),([1,1,1,1],3)]:
        r = jump(nums[:])
        print(f"  {nums} → {r} jumps  {'✓' if r==exp else '✗'}")
