# 2D Array Traversal

## Types of Traversal

| Type        | Description                  | Time        | Space |
| ----------- | ---------------------------- | ----------- | ----- |
| Row-wise    | Left to right, top to bottom | O(m x n)    | O(1)  |
| Column-wise | Top to bottom, left to right | O(m x n)    | O(1)  |
| Diagonal    | Main / anti diagonal         | O(min(m,n)) | O(1)  |
| Spiral      | Clockwise from outside in    | O(m x n)    | O(1)  |
| Zigzag      | Alternate row directions     | O(m x n)    | O(1)  |
| Boundary    | Only outer ring              | O(m + n)    | O(1)  |

## Files

| File                         | Topic                     |
| ---------------------------- | ------------------------- |
| `01_row_column_traversal.py` | Row-wise and column-wise  |
| `02_diagonal_traversal.py`   | Main, anti, all diagonals |
| `03_spiral_traversal.py`     | Clockwise spiral          |
| `04_boundary_zigzag.py`      | Boundary and zigzag       |

## When to Use?

- Row-wise: Most common, default traversal
- Column-wise: When processing column data
- Diagonal: DP problems, matrix chain
- Spiral: Classic interview problem
- Boundary: Layer-by-layer problems
