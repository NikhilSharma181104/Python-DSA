# ============================================================
# Edit Distance  (LeetCode 72 - Hard)
# ============================================================
# See 02_Algorithms/03_edit_distance.py for full explanation.
# Space-optimised: O(n) with two rows.
# Time: O(m*n)  Space: O(n)
# ============================================================

def min_distance(word1: str, word2: str) -> int:
    m, n = len(word1), len(word2)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        curr    = [0] * (n + 1)
        curr[0] = i
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                curr[j] = prev[j-1]
            else:
                curr[j] = 1 + min(prev[j], curr[j-1], prev[j-1])
        prev = curr
    return prev[n]

if __name__ == "__main__":
    for w1, w2, exp in [("horse","ros",3),("intention","execution",5),("","abc",3)]:
        r = min_distance(w1, w2)
        print(f"  edit('{w1}','{w2}')={r}  {'✓' if r==exp else '✗'}")
