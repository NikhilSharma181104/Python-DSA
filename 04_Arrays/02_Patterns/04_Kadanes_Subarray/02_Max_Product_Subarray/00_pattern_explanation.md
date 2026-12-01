# Max Product Subarray

## What is it?

Extension of Kadane's but track both max AND min product.
Negative \* negative = positive, so min can become max.

## Template

```python
max_prod = min_prod = result = arr[0]

for num in arr[1:]:
    candidates = (num, max_prod * num, min_prod * num)
    max_prod = max(candidates)
    min_prod = min(candidates)
    result = max(result, max_prod)
```

## Time: O(n) | Space: O(1)

## Problems

- `02_maximum_product_subarray.py` LC 152
