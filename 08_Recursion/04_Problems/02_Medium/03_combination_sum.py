# ============================================================
# Combination Sum  (LeetCode 39 - Medium)
# ============================================================
# Given candidates and target, find all unique combinations
# where the numbers sum to target. Same number can be reused.
# ============================================================
from typing import List


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    result = []
    candidates.sort()

    def backtrack(start: int, current: List[int], remaining: int) -> None:
        if remaining == 0:
            result.append(current[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])  # i not i+1: reuse allowed
            current.pop()

    backtrack(0, [], target)
    return result


if __name__ == "__main__":
    print(combination_sum([2, 3, 6, 7], 7))
    # [[2,2,3], [7]]
    print(combination_sum([2, 3, 5], 8))
    # [[2,2,2,2], [2,3,3], [3,5]]
