# Binary Search on Answer

## What is it?

Don't search in array. Search in the ANSWER SPACE.
When answer has a monotonic property: "if X works, X+1 also works"

## Template

```python
left, right = min_possible_answer, max_possible_answer

while left < right:
    mid = (left + right) // 2
    if can_achieve(mid):
        right = mid         # Try smaller (minimize)
    else:
        left = mid + 1

return left
```

## When to Use?

- "Find minimum X such that condition holds"
- "Find maximum X such that condition holds"
- Answer is a number, not an index

## Time: O(n log(range)) | Space: O(1)

## Problems

- `02_koko_eating_bananas.py` LC 875
- `03_minimum_days_bouquets.py` LC 1482
