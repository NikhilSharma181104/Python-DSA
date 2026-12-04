# ============================================================
# Edit Distance (Levenshtein Distance)  (LeetCode 72 - Hard)
# ============================================================
# Minimum operations (insert, delete, replace) to convert
# word1 into word2.
# word1="horse", word2="ros"  →  3
#
# Recurrence:
#   if word1[i-1] == word2[j-1]:  dp[i][j] = dp[i-1][j-1]
#   else:
#     dp[i][j] = 1 + min(
#       dp[i-1][j],    # delete from word1
#       dp[i][j-1],    # insert into word1
#       dp[i-1][j-1]   # replace
#     )
#
# Table for "horse" → "ros":
#       ""  r  o  s
#   ""   0  1  2  3
#   h    1  1  2  3
#   o    2  2  1  2
#   r    3  2  2  2
#   s    4  3  3  2
#   e    5  4  4  3   ← answer
#
# Time: O(m*n)  Space: O(m*n) → optimisable to O(n)
# ============================================================


def edit_distance(word1: str, word2: str) -> int:
    m, n = len(word1), len(word2)
    dp   = [[0] * (n + 1) for _ in range(m + 1)]

    # Base cases: transform to/from empty string
    for i in range(m + 1): dp[i][0] = i   # delete all chars
    for j in range(n + 1): dp[0][j] = j   # insert all chars

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]           # no operation needed
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],      # delete word1[i-1]
                    dp[i][j-1],      # insert word2[j-1]
                    dp[i-1][j-1]     # replace word1[i-1] with word2[j-1]
                )
    return dp[m][n]


def edit_distance_optimised(word1: str, word2: str) -> int:
    """O(n) space — only keep two rows."""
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


def edit_distance_with_ops(word1: str, word2: str):
    """Return distance AND the list of operations."""
    m, n = len(word1), len(word2)
    dp   = [[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1): dp[i][0] = i
    for j in range(n+1): dp[0][j] = j

    for i in range(1, m+1):
        for j in range(1, n+1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

    # Backtrack
    ops = []
    i, j = m, n
    while i > 0 and j > 0:
        if word1[i-1] == word2[j-1]:
            i -= 1; j -= 1
        elif dp[i][j] == dp[i-1][j-1] + 1:
            ops.append(f"Replace '{word1[i-1]}' with '{word2[j-1]}' at pos {i-1}")
            i -= 1; j -= 1
        elif dp[i][j] == dp[i-1][j] + 1:
            ops.append(f"Delete '{word1[i-1]}' at pos {i-1}")
            i -= 1
        else:
            ops.append(f"Insert '{word2[j-1]}' at pos {i}")
            j -= 1
    while i > 0:
        ops.append(f"Delete '{word1[i-1]}' at pos {i-1}"); i -= 1
    while j > 0:
        ops.append(f"Insert '{word2[j-1]}' at pos 0"); j -= 1

    return dp[m][n], list(reversed(ops))


# ----------------------------------------------------------
# Driver
# ----------------------------------------------------------
if __name__ == "__main__":
    cases = [
        ("horse", "ros",    3),
        ("intention", "execution", 5),
        ("",      "abc",    3),
        ("abc",   "abc",    0),
    ]
    for w1, w2, expected in cases:
        d  = edit_distance(w1, w2)
        do = edit_distance_optimised(w1, w2)
        ok = "✓" if d == expected else "✗"
        print(f"  edit('{w1}','{w2}') = {d}  {ok}")

    print("\n=== Operations ===")
    dist, ops = edit_distance_with_ops("horse", "ros")
    print(f"  horse → ros ({dist} ops):")
    for op in ops: print(f"    {op}")
