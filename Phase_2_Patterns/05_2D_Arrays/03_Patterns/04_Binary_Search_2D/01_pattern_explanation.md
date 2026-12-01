# Binary Search on 2D Matrix

## When to Use?

When the matrix has sorted properties:

1. Each row sorted, last element < first element of next row -> treat as 1D
2. Each row and column sorted -> staircase search from top-right

## Two Types

### Type 1: Fully Sorted (LC 74)

```
Treat as flattened 1D array
index -> row = mid // cols, col = mid % cols
Time: O(log(m x n))
```

### Type 2: Row + Column Sorted (LC 240)

```
Start from top-right corner
If target < current: move left (col--)
If target > current: move down (row++)
Time: O(m + n)
```

## Problems in This Folder

- `02_search_a_2d_matrix.py` - LC 74 (fully sorted)
- `03_search_a_2d_matrix_ii.py` - LC 240 (row+col sorted)
- `04_kth_smallest_in_sorted_matrix.py` - LC 378
