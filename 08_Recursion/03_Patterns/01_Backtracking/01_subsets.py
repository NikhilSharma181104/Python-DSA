# ============================================================
# Subsets (Power Set)
# ============================================================
# Given [1, 2, 3], return ALL subsets including empty set.
# Total subsets = 2^n  (each element: include or exclude)
#
# Decision tree for [1, 2]:
#
#              []
#           /      \
#        [1]         []        ← include/exclude 1
#       /    \      /   \
#    [1,2]  [1]  [2]    []    ← include/exclude 2
#
# Time:  O(2^n)  — 2^n subsets, each takes O(n) to copy
# Space: O(n)    — recursion depth
# ============================================================

from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    result = []

    def backtrack(index: int, current: List[int]) -> None:
        # Every state is a valid subset — save a copy
        result.append(current[:])

        for i in range(index, len(nums)):
            current.append(nums[i])        # CHOOSE
            backtrack(i + 1, current)      # EXPLORE
            current.pop()                  # UNCHOOSE

    backtrack(0, [])
    return result


# ----------------------------------------------------------
# Alternative: binary decision (include / exclude)
# Cleaner mental model matching the decision tree above
# ----------------------------------------------------------
def subsets_binary(nums: List[int]) -> List[List[int]]:
    result = []

    def backtrack(index: int, current: List[int]) -> None:
        if index == len(nums):
            result.append(current[:])
            return

        # Include nums[index]
        current.append(nums[index])
        backtrack(index + 1, current)
        current.pop()

        # Exclude nums[index]
        backtrack(index + 1, current)

    backtrack(0, [])
    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    nums = [1, 2, 3]
    print("subsets([1,2,3]):")
    for s in subsets(nums):
        print(" ", s)
    # [], [1], [1,2], [1,2,3], [1,3], [2], [2,3], [3]  → 8 = 2^3
