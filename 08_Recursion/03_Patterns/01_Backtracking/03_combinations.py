# ============================================================
# Combinations (nCr)
# ============================================================
# Given n=4, r=2  →  choose r elements from [1..n].
# Order does NOT matter: (1,2) == (2,1), count it once.
#
# Decision tree for n=4, r=2:
#
#              []
#         /    |    \    \
#       [1]   [2]  [3]  [4]     ← pick first
#      / | \   |  \  \
#  [1,2][1,3][1,4][2,3][2,4][3,4]   ← pick second (only forward)
#
# Key: always pick from index > last picked → no duplicates
#
# Time:  O(nCr * r)
# Space: O(r) recursion depth
# ============================================================

from typing import List


def combinations(n: int, r: int) -> List[List[int]]:
    result = []

    def backtrack(start: int, current: List[int]) -> None:
        if len(current) == r:
            result.append(current[:])
            return

        for i in range(start, n + 1):
            current.append(i)              # CHOOSE
            backtrack(i + 1, current)      # EXPLORE (i+1 ensures no repeats)
            current.pop()                  # UNCHOOSE

    backtrack(1, [])
    return result


# ----------------------------------------------------------
# Variant: Combination Sum
# Pick from candidates (with repetition allowed) that sum to target.
# ----------------------------------------------------------
def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    result = []
    candidates.sort()

    def backtrack(start: int, current: List[int], remaining: int) -> None:
        if remaining == 0:
            result.append(current[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:   # PRUNE — sorted so rest are bigger
                break
            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])  # i (not i+1) = reuse allowed
            current.pop()

    backtrack(0, [], target)
    return result


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    print("C(4,2):", combinations(4, 2))
    # [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]

    print("\ncombination_sum([2,3,6,7], target=7):")
    for c in combination_sum([2, 3, 6, 7], 7):
        print(" ", c)
    # [2,2,3], [7]
