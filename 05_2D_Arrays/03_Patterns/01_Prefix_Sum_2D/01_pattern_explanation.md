# 2D Prefix Sum Pattern

## What is 2D Prefix Sum?

Precompute cumulative sums so any rectangle sum can be answered in O(1).

```
prefix[i][j] = sum of all elements in rectangle (0,0) to (i-1, j-1)
```

## Build Formula

```
prefix[i][j] = matrix[i-1][j-1]
             + prefix[i-1][j]
             + prefix[i][j-1]
             - prefix[i-1][j-1]
```

## Query Formula (Inclusion-Exclusion)

```
sum(r1,c1 -> r2,c2) = prefix[r2+1][c2+1]
                    - prefix[r1][c2+1]
                    - prefix[r2+1][c1]
                    + prefix[r1][c1]
```

## Complexity

- Build: O(m x n)
- Query: O(1)
- Space: O(m x n)

## Problems in This Folder

- `02_range_sum_query_2d.py` - LC 304
- `03_max_sum_submatrix.py` - LC 363
- `04_count_submatrices_sum_target.py` - LC 1074
