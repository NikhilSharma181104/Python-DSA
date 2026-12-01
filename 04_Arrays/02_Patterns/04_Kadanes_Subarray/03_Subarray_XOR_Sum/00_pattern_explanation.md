# Subarray with Given XOR / Sum

## What is it?

Use prefix sum/XOR + HashMap to count subarrays
with a specific sum or XOR value.

## Key Insight

If prefix[j] - prefix[i] = k, then subarray [i+1..j] has sum = k
So: count how many times (prefix - k) appeared before

## Template (Sum)

```python
prefix = 0
seen = {0: 1}
for num in arr:
    prefix += num
    count += seen.get(prefix - k, 0)
    seen[prefix] = seen.get(prefix, 0) + 1
```

## Template (XOR)

```python
xor = 0
seen = {0: 1}
for num in arr:
    xor ^= num
    count += seen.get(xor ^ k, 0)   # xor ^ (xor^k) = k
    seen[xor] = seen.get(xor, 0) + 1
```

## Time: O(n) | Space: O(n)

## Problems

- `02_subarray_sum_equals_k.py` LC 560
- `03_subarray_xor_equals_k.py`
