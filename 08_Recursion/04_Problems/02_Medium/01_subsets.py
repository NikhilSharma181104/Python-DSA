# ============================================================
# Subsets  (LeetCode 78 - Medium)
# ============================================================
# Given an integer array of unique elements, return all subsets.
# See 03_Patterns/01_Backtracking/01_subsets.py for explanation.
# ============================================================
from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    result = []

    def backtrack(index: int, current: List[int]) -> None:
        result.append(current[:])
        for i in range(index, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()

    backtrack(0, [])
    return result


if __name__ == "__main__":
    print(subsets([1, 2, 3]))
    # [[], [1], [1,2], [1,2,3], [1,3], [2], [2,3], [3]]
