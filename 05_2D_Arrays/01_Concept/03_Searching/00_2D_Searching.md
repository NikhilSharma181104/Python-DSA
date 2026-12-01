# 2D Array Searching

## Approaches

| Method                    | Array Type       | Time          | Space |
| ------------------------- | ---------------- | ------------- | ----- |
| Linear Search             | Any              | O(m x n)      | O(1)  |
| Binary Search (row-wise)  | Each row sorted  | O(m log n)    | O(1)  |
| Staircase Search          | Row + col sorted | O(m + n)      | O(1)  |
| Binary Search (flattened) | Fully sorted     | O(log(m x n)) | O(1)  |

## Files

| File                     | Topic                          |
| ------------------------ | ------------------------------ |
| `01_linear_search_2d.py` | Brute force search             |
| `02_binary_search_2d.py` | Binary search on sorted matrix |

## Key Insight

For a matrix sorted both row-wise and column-wise:

- Start from **top-right corner**
- If target < current: move left
- If target > current: move down
- This gives O(m + n) instead of O(m x n)
