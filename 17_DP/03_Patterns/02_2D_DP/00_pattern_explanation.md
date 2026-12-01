# Pattern 2: 2D DP

## What is it?

Problems where the DP state needs **two indices** — dp[i][j].
Two main sub-patterns:

### Grid DP
dp[r][c] = answer at cell (r, c) in a 2D grid.
Movement is usually restricted (right/down only, or all 4 dirs).

```
Grid 3x3, unique paths:
     c=0  c=1  c=2
r=0 [ 1    1    1 ]   ← top row: only 1 way (all right)
r=1 [ 1    2    3 ]
r=2 [ 1    3    6 ]   ← dp[r][c] = dp[r-1][c] + dp[r][c-1]
                         answer = dp[2][2] = 6
```

### Two Sequences DP
dp[i][j] = answer considering first i chars of s1 and first j chars of s2.
Used for LCS, Edit Distance, Interleaving Strings.

```
LCS of "abcde" and "ace":
       ""  a  c  e
   ""   0  0  0  0
   a    0  1  1  1
   b    0  1  1  1
   c    0  1  2  2
   d    0  1  2  2
   e    0  1  2  3   ← answer
```

---

## Templates

### Grid DP
```python
dp = [[0]*cols for _ in range(rows)]
# fill base cases (first row, first col)
for r in range(1, rows):
    for c in range(1, cols):
        dp[r][c] = f(dp[r-1][c], dp[r][c-1], ...)
return dp[rows-1][cols-1]
```

### Two Sequences DP
```python
dp = [[0]*(n+1) for _ in range(m+1)]
# fill base cases (empty string comparisons)
for i in range(1, m+1):
    for j in range(1, n+1):
        if s1[i-1] == s2[j-1]:
            dp[i][j] = dp[i-1][j-1] + 1
        else:
            dp[i][j] = max/min(dp[i-1][j], dp[i][j-1], ...)
return dp[m][n]
```

---

## Files in This Section

| File                      | Problems                                               |
| ------------------------- | ------------------------------------------------------ |
| `01_grid_dp.py`           | Unique Paths (LC 62), Min Path Sum (LC 64), Dungeon Game (LC 174) |
| `02_two_sequences_dp.py`  | LCS (LC 1143), Interleaving String (LC 97), Distinct Subsequences (LC 115) |
