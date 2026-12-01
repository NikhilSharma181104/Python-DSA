# ============================================================
# Matrix Chain Multiplication
# ============================================================
# Given n matrices, find the minimum scalar multiplications
# needed to compute their product.
# The order of multiplication matters — find the optimal split.
#
# dims = [10, 30, 5, 60]  →  matrices: A(10x30), B(30x5), C(5x60)
# (AB)C: 10*30*5 + 10*5*60 = 1500 + 3000 = 4500
# A(BC): 30*5*60 + 10*30*60 = 9000 + 18000 = 27000
# Optimal: (AB)C = 4500
#
# Interval DP:
#   dp[i][j] = min cost to multiply matrices i through j
#   Try every split point k between i and j:
#     dp[i][j] = min(dp[i][k] + dp[k+1][j] + dims[i-1]*dims[k]*dims[j])
#
# Time: O(n³)  Space: O(n²)
# ============================================================

from typing import List


def matrix_chain_order(dims: List[int]) -> int:
    """
    dims[i-1] x dims[i] = dimensions of matrix i (1-indexed).
    Returns minimum number of scalar multiplications.
    """
    n  = len(dims) - 1   # number of matrices
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    # dp[i][j] = 0 when i == j (single matrix, no cost)

    # l = chain length (2 to n)
    for length in range(2, n + 1):
        for i in range(1, n - length + 2):
            j = i + length - 1
            dp[i][j] = float("inf")
            for k in range(i, j):
                cost = dp[i][k] + dp[k+1][j] + dims[i-1] * dims[k] * dims[j]
                if cost < dp[i][j]:
                    dp[i][j] = cost

    return dp[1][n]


def matrix_chain_with_split(dims: List[int]):
    """Return min cost AND the optimal parenthesisation."""
    n      = len(dims) - 1
    dp     = [[0] * (n + 1) for _ in range(n + 1)]
    split  = [[0] * (n + 1) for _ in range(n + 1)]

    for length in range(2, n + 1):
        for i in range(1, n - length + 2):
            j = i + length - 1
            dp[i][j] = float("inf")
            for k in range(i, j):
                cost = dp[i][k] + dp[k+1][j] + dims[i-1] * dims[k] * dims[j]
                if cost < dp[i][j]:
                    dp[i][j]    = cost
                    split[i][j] = k

    def build_expr(i: int, j: int) -> str:
        if i == j:
            return f"M{i}"
        k = split[i][j]
        return f"({build_expr(i, k)} x {build_expr(k+1, j)})"

    return dp[1][n], build_expr(1, n)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    cases = [
        ([10, 30, 5, 60],       4500),
        ([40, 20, 30, 10, 30],  26000),
        ([10, 20, 30, 40, 30],  30000),
    ]
    for dims, expected in cases:
        cost, expr = matrix_chain_with_split(dims)
        ok = "✓" if cost == expected else "✗"
        print(f"  dims={dims}")
        print(f"    min cost={cost} {ok},  order={expr}")
