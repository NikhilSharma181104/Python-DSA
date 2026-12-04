# Binary Search on Index

## What is it?

Classic binary search on sorted array positions.
Search for element, first/last occurrence, rotated array.

## Template

```python
left, right = 0, len(arr) - 1

while left <= right:
    mid = (left + right) // 2
    if arr[mid] == target: return mid
    elif arr[mid] < target: left = mid + 1
    else: right = mid - 1
```

## Time: O(log n) | Space: O(1)

## Problems

- `02_find_first_last_position.py` LC 34
- `03_search_rotated_array.py` LC 33
- `04_find_peak_element.py` LC 162
