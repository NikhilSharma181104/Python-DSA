# 2D Array Sorting

## Note: Individual Sort Algorithms Don't Apply

Bubble sort, merge sort etc. are 1D concepts.
For 2D, we sort rows, columns, or the whole matrix.

## What Applies to 2D

| Operation         | Description                       | Time                   |
| ----------------- | --------------------------------- | ---------------------- |
| Sort each row     | Apply sort to every row           | O(m x n log n)         |
| Sort by column    | Sort rows based on a column value | O(m log m)             |
| Sort whole matrix | Flatten, sort, reshape            | O(m x n log(m x n))    |
| Sort diagonals    | Sort each diagonal independently  | O(m x n log(min(m,n))) |

## Files

| File                      | Topic                                |
| ------------------------- | ------------------------------------ |
| `01_sort_rows_columns.py` | Sort rows, sort by column            |
| `02_sort_whole_matrix.py` | Flatten-sort-reshape, sort diagonals |
