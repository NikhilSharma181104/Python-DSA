# ============================================================
# Permutations
# ============================================================
# Given [1, 2, 3], return ALL n! orderings.
#
# Decision tree for [1, 2, 3]:
#
#                   []
#           /        |        \
#         [1]       [2]       [3]       ← pick first element
#        /   \     /   \     /   \
#      [1,2][1,3][2,1][2,3][3,1][3,2]  ← pick second
#       |    |    |    |    |    |
#     [1,2,3].. all 6 permutations
#
# Time:  O(n * n!)  — n! permutations, each O(n) to copy
# Space: O(n)       — recursion depth + used[] array
# ============================================================

from typing import List


def permutations(nums: List[int]) -> List[List[int]]:
    result = []
    used = [False] * len(nums)

    def backtrack(current: List[int]) -> None:
        if len(current) == len(nums):
            result.append(current[:])   # save copy
            return

        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True              # CHOOSE
            current.append(nums[i])
            backtrack(current)          # EXPLORE
            current.pop()               # UNCHOOSE
            used[i] = False

    backtrack([])
    return result


# ----------------------------------------------------------
# Alternative: swap-based (in-place, no extra used[])
# ----------------------------------------------------------
def permutations_swap(nums: List[int]) -> List[List[int]]:
    result = []

    def backtrack(start: int) -> None:
        if start == len(nums):
            result.append(nums[:])
            return
        for i in range(start, len(nums)):
            nums[start], nums[i] = nums[i], nums[start]  # CHOOSE
            backtrack(start + 1)                          # EXPLORE
            nums[start], nums[i] = nums[i], nums[start]  # UNCHOOSE

    backtrack(0)
    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    nums = [1, 2, 3]
    perms = permutations(nums)
    print(f"permutations([1,2,3]) → {len(perms)} results:")  # 6
    for p in perms:
        print(" ", p)
