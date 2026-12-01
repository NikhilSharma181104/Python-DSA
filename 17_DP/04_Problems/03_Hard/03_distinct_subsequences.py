# ============================================================
# Distinct Subsequences  (LeetCode 115 - Hard)
# ============================================================
# Count distinct subsequences of s equal to t.
# See 03_Patterns/02_2D_DP/02_two_sequences_dp.py
# Time: O(m*n)  Space: O(n)
# ============================================================

def num_distinct(s: str, t: str) -> int:
    n  = len(t)
    dp = [0] * (n + 1)
    dp[0] = 1
    for ch in s:
        for j in range(n, 0, -1):
            if ch == t[j-1]:
                dp[j] += dp[j-1]
    return dp[n]

if __name__ == "__main__":
    for s, t, exp in [("rabbbit","rabbit",3),("babgbag","bag",5)]:
        r = num_distinct(s, t)
        print(f"  num_distinct('{s}','{t}')={r}  {'✓' if r==exp else '✗'}")
