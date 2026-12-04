# Hashing on 2D Matrix

## What is 2D Hashing?

Using HashMaps/HashSets on rows, columns, or cell values
to detect duplicates, count frequencies, or enable O(1) lookups.

## Key Trick

Convert a row or column to a tuple to make it hashable:

```python
key = tuple(row)         # row as hashable key
key = tuple(matrix[i][j] for i in range(rows))  # column as key
```

## Complexity

- Time: O(m x n)
- Space: O(m x n)

## Problems in This Folder

- `02_find_duplicate_rows.py` - Find rows that appear more than once
- `03_find_duplicate_columns.py` - Find columns that appear more than once
- `04_lucky_numbers_in_matrix.py` - LC 1380
