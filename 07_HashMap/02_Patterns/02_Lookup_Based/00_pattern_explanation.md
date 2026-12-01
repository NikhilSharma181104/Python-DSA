# Pattern 2: Lookup Based

## What is it?

HashMap mein pehle se dekhe gaye elements store karo,
aur current element ke liye complement/pair O(1) mein dhundo.

```
seen = {}
for num in arr:
    complement = target - num
    if complement in seen:   # O(1) lookup!
        return answer
    seen[num] = index
```

## When to Use?

- "Do numbers ka sum = target"
- "Subarray sum = k"
- "Pair dhundo"
- "Complement dhundo"
- "Kuch pehle dekha tha?"

## Key Insight

Array mein O(n) search karne ki jagah,
HashMap mein O(1) mein check karo ki complement exist karta hai ya nahi.

## Template

```python
seen = {}   # {value: index} ya {value: True}

for i, num in enumerate(arr):
    complement = target - num

    if complement in seen:
        return [seen[complement], i]   # pair found!

    seen[num] = i   # store for future lookups
```

## Time & Space

- Time: O(n) — ek baar traverse
- Space: O(n) — seen map

## Problems in This Folder

| File                          | Problem                        | Difficulty |
| ----------------------------- | ------------------------------ | ---------- |
| `01_two_sum.py`               | Two Sum (LC 1)                 | Easy       |
| `02_four_sum_ii.py`           | 4Sum II (LC 454)               | Medium     |
| `03_subarray_sum_equals_k.py` | Subarray Sum Equals K (LC 560) | Medium     |
