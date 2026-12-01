# ============================================================
# Longest Common Subsequence  (LeetCode 1143 - Medium)
# ============================================================
# See 02_Algorithms/02_lcs.py and 03_Patterns/02_2D_DP/02_two_sequences_dp.py
# Space-optimised: O(n) with two rows.
# Time: O(m*n)  Space: O(n)
# ============================================================

def longest_common_subsequence(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    prev = [0] * (n + 1)
    for i in range(1, m + 1):
        curr = [0] * (n + 1)
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                curr[j] = prev[j-1] + 1
            else:
                curr[j] = max(prev[j], curr[j-1])
        prev = curr
    return prev[n]

if __name__ == "__main__":
    for t1, t2, exp in [("abcde","ace",3),("abc","abc",3),("abc","def",0)]:
        r = longest_common_subsequence(t1, t2)
        print(f"  LCS('{t1}','{t2}')={r}  {'✓' if r==exp else '✗'}")
