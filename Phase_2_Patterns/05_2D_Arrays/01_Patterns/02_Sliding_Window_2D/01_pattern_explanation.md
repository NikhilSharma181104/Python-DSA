# Sliding Window on 2D Matrix

## What is 2D Sliding Window?

A fixed-size k x k window that slides across the matrix.
Uses 2D prefix sum internally for O(1) window sum.

## Template

```python
# Build prefix sum first
prefix = build_prefix(matrix)

# Slide k x k window
for i in range(k, rows + 1):
    for j in range(k, cols + 1):
        window_sum = prefix[i][j] - prefix[i-k][j] - prefix[i][j-k] + prefix[i-k][j-k]
```

## Complexity

- Time: O(m x n) with prefix sum
- Space: O(m x n) for prefix

## Problems in This Folder

- `02_max_average_submatrix.py` - Max average k x k submatrix
- `03_threshold_submatrices.py` - LC 1292
