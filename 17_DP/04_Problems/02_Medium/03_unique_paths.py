# ============================================================
# Unique Paths  (LeetCode 62 - Medium)
# ============================================================
# Robot moves right/down only. Count paths to bottom-right.
# dp[c] += dp[c-1]  (space-optimised single row)
# Time: O(m*n)  Space: O(n)
# ============================================================

def unique_paths(m: int, n: int) -> int:
    dp = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            dp[c] += dp[c - 1]
    return dp[n - 1]

if __name__ == "__main__":
    for m, n, exp in [(3,7,28),(3,2,3),(1,1,1)]:
        r = unique_paths(m, n)
        print(f"  ({m}x{n}): {r}  {'✓' if r==exp else '✗'}")
