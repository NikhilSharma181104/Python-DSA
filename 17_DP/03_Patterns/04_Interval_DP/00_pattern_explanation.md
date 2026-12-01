# Pattern 4: Interval DP

## What is it?

Problems where the answer for a range [i, j] depends on answers
for smaller ranges inside it. You try every possible **split point k**
within [i, j] and combine the two sub-ranges.

```
dp[i][j] = best answer for the subproblem on range [i..j]

For every split point k (i <= k < j):
    dp[i][j] = combine(dp[i][k], dp[k+1][j], cost(i,k,j))
```

---

## Fill Order — Length by Length

You MUST fill shorter intervals before longer ones,
because dp[i][j] depends on dp[i][k] and dp[k+1][j] (both smaller).

```
Fill order:
  length=1: dp[0][0], dp[1][1], dp[2][2], dp[3][3]   ← base cases
  length=2: dp[0][1], dp[1][2], dp[2][3]
  length=3: dp[0][2], dp[1][3]
  length=4: dp[0][3]                                   ← answer
```

---

## Two Sub-Patterns

### Palindrome DP
```
dp[i][j] = True if s[i..j] is a palindrome
         = (s[i] == s[j]) AND dp[i+1][j-1]

Palindrome Partitioning II (LC 132):
cuts[i] = min cuts to partition s[:i+1] into palindromes
```

### Burst Balloons style
```
dp[i][j] = max coins from bursting all balloons in (i..j)
           (i and j are "virtual" boundaries, not burst)
Try each k as the LAST balloon to burst in [i+1..j-1]:
dp[i][j] = max(dp[i][k] + nums[i]*nums[k]*nums[j] + dp[k][j])
```

---

## Template

```python
n  = len(arr)
dp = [[0]*n for _ in range(n)]

# Base: single elements
for i in range(n):
    dp[i][i] = base_case(i)

# Fill by increasing length
for length in range(2, n+1):
    for i in range(n - length + 1):
        j = i + length - 1
        dp[i][j] = worst
        for k in range(i, j):          # try every split
            dp[i][j] = best(dp[i][j],
                            combine(dp[i][k], dp[k+1][j], cost))
```

---

## Time & Space

| Problem                    | Time   | Space  |
| -------------------------- | ------ | ------ |
| Palindrome Substrings      | O(n²)  | O(n²)  |
| Min Palindrome Cuts        | O(n²)  | O(n²)  |
| Burst Balloons             | O(n³)  | O(n²)  |
| Matrix Chain Multiplication| O(n³)  | O(n²)  |

---

## Files in This Section

| File                    | Problems                                               |
| ----------------------- | ------------------------------------------------------ |
| `01_palindrome_dp.py`   | Palindromic Substrings (LC 647), Min Cut (LC 132), Longest Palindromic Subsequence (LC 516) |
| `02_burst_balloons.py`  | Burst Balloons (LC 312), Strange Printer (LC 664)      |
