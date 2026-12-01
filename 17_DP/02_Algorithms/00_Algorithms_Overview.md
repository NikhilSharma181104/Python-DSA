# DP Algorithms Overview

Classic named DP algorithms worth knowing by name.

---

## Files in This Section

| File                  | Algorithm                      | Key Idea                          |
| --------------------- | ------------------------------ | --------------------------------- |
| `01_lis.py`           | Longest Increasing Subsequence | dp[i] = LIS ending at index i     |
| `02_lcs.py`           | Longest Common Subsequence     | dp[i][j] on two strings           |
| `03_edit_distance.py` | Edit Distance (Levenshtein)    | min insert/delete/replace ops     |
| `04_matrix_chain.py`  | Matrix Chain Multiplication    | Interval DP — optimal split point |

---

## Summary

| Algorithm     | Time       | Space   | Type        |
| ------------- | ---------- | ------- | ----------- |
| LIS           | O(n log n) | O(n)    | Sequence DP |
| LCS           | O(m\*n)    | O(m\*n) | 2D DP       |
| Edit Distance | O(m\*n)    | O(m\*n) | 2D DP       |
| Matrix Chain  | O(n³)      | O(n²)   | Interval DP |
