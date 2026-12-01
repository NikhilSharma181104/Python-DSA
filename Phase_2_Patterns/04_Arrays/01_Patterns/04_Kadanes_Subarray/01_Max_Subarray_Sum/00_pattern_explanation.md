# Kadane's Algorithm - Max Subarray Sum

## What is it?

DP on subarrays. At each position decide:

- Start new subarray from current element
- Extend previous subarray

## Template

```python
max_sum = curr_sum = arr[0]

for num in arr[1:]:
    curr_sum = max(num, curr_sum + num)   # Extend or restart
    max_sum = max(max_sum, curr_sum)
```

## Time: O(n) | Space: O(1)

## Problems

- `02_maximum_subarray.py` LC 53
- `03_maximum_sum_circular_subarray.py` LC 918
