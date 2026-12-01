# ============================================================
# Memoisation vs Tabulation
# ============================================================
# Both achieve O(states) time. The choice affects:
#   - Code style (recursive vs iterative)
#   - Stack depth (memoisation can hit recursion limit)
#   - Space optimisation (tabulation easier to reduce)
#   - Order of computation (tabulation needs correct order)
# ============================================================

from typing import List
from functools import lru_cache


# ----------------------------------------------------------
# Problem: Unique Paths in a Grid
# Robot at (0,0), can only move right or down, reach (m-1,n-1)
# Count unique paths.
# ----------------------------------------------------------

# Top-Down Memoisation
def unique_paths_memo(m: int, n: int) -> int:
    @lru_cache(maxsize=None)
    def dp(r: int, c: int) -> int:
        if r == m - 1 or c == n - 1:   # last row or column — only one way
            return 1
        return dp(r + 1, c) + dp(r, c + 1)
    return dp(0, 0)


# Bottom-Up Tabulation — O(m*n) space
def unique_paths_tab(m: int, n: int) -> int:
    dp = [[1] * n for _ in range(m)]   # last row/col = 1
    for r in range(m - 2, -1, -1):
        for c in range(n - 2, -1, -1):
            dp[r][c] = dp[r + 1][c] + dp[r][c + 1]
    return dp[0][0]


# Space-Optimised Tabulation — O(n) space
# dp[c] = paths from current row at column c
def unique_paths_optimised(m: int, n: int) -> int:
    dp = [1] * n
    for _ in range(m - 1):
        for c in range(n - 2, -1, -1):
            dp[c] += dp[c + 1]   # dp[c] = dp[c] (down) + dp[c+1] (right)
    return dp[0]


# ----------------------------------------------------------
# When to choose which:
# ----------------------------------------------------------
def decision_guide():
    print("""
=== Memoisation vs Tabulation ===

  Memoisation (Top-Down):
    ✓ Natural — write the recurrence directly
    ✓ Only computes states that are actually needed
    ✗ Recursion overhead (function call stack)
    ✗ Python recursion limit (~1000 by default)
    ✗ Harder to space-optimise

  Tabulation (Bottom-Up):
    ✓ No recursion — no stack overflow risk
    ✓ Easier to space-optimise (sliding row/variable)
    ✓ Cache-friendly memory access
    ✗ Must figure out correct fill order
    ✗ Computes ALL states (may be wasteful for sparse problems)

  Rule of thumb:
    - Start with memoisation (easier to think through)
    - Convert to tabulation for production / large inputs
    - Then optimise space if the problem allows it
    """)


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    decision_guide()

    print("=== Unique Paths ===")
    for m, n in [(3, 7), (3, 2), (7, 3)]:
        mo = unique_paths_memo(m, n)
        ta = unique_paths_tab(m, n)
        op = unique_paths_optimised(m, n)
        match = "✓" if mo == ta == op else "✗"
        print(f"  ({m}x{n}): memo={mo}, tab={ta}, opt={op}  {match}")
