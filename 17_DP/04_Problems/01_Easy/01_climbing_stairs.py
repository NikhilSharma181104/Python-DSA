# ============================================================
# Climbing Stairs  (LeetCode 70 - Easy)
# ============================================================
# See 03_Patterns/01_1D_DP/01_linear_dp.py
# dp[i] = dp[i-1] + dp[i-2]  (Fibonacci pattern)
# Time: O(n)  Space: O(1)
# ============================================================

def climb_stairs(n: int) -> int:
    if n <= 2: return n
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1

if __name__ == "__main__":
    for n, exp in [(2,2),(3,3),(5,8),(10,89)]:
        r = climb_stairs(n)
        print(f"  n={n}: {r}  {'✓' if r==exp else '✗'}")
