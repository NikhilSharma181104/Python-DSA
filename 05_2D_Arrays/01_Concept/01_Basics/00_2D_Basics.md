# 2D Array Basics

## What is a 2D Array?

A 2D array is a matrix - array of arrays with rows and columns.

```
matrix[row][col]

     col0 col1 col2
row0 [ 1,   2,   3 ]
row1 [ 4,   5,   6 ]
row2 [ 7,   8,   9 ]
```

## Topics in This Folder

| File                       | Topic                           |
| -------------------------- | ------------------------------- |
| `01_what_is_2d_array.py`   | Creation, access, memory layout |
| `02_2d_operations.py`      | Insert, delete, update, slicing |
| `03_2d_transformations.py` | Transpose, rotate, flip         |

## Time Complexity

| Operation       | Time     | Space         |
| --------------- | -------- | ------------- |
| Access element  | O(1)     | O(1)          |
| Access row      | O(1)     | O(1)          |
| Access column   | O(m)     | O(m)          |
| Slice submatrix | O(m x n) | O(m x n)      |
| Transpose       | O(m x n) | O(m x n)      |
| Rotate 90 deg   | O(m x n) | O(1) in-place |

## Key Differences from 1D

- Two indices needed: [row][col]
- Column access requires a loop
- Slicing is done per row
- Memory is row-major in Python
