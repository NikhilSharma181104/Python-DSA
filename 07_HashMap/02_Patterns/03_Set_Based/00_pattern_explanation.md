# Pattern 3: Set Based

## What is it?

HashSet use karo jab sirf membership check chahiye — key-value nahi.

```python
seen = set()
for num in arr:
    if num in seen:   # O(1) — duplicate mila!
        return True
    seen.add(num)
```

## When to Use?

- "Duplicate hai ya nahi?"
- "Unique elements dhundo"
- "Consecutive sequence dhundo"
- "Intersection / union of two arrays"
- "Cycle detection"

## Key Difference from HashMap

| HashMap (dict)         | HashSet (set)          |
| ---------------------- | ---------------------- |
| Key-value pair store   | Sirf value store       |
| `d[key] = value`       | `s.add(value)`         |
| `key in d`             | `value in s`           |
| Frequency, index store | Membership, uniqueness |

## Template

```python
# Duplicate check
seen = set()
for num in arr:
    if num in seen:
        return True   # duplicate!
    seen.add(num)
return False

# Unique elements
unique = set(arr)

# Intersection
common = set(arr1) & set(arr2)
```

## Time & Space

- Time: O(n) to build, O(1) per lookup
- Space: O(n)

## Problems in This Folder

| File                                 | Problem                               | Difficulty |
| ------------------------------------ | ------------------------------------- | ---------- |
| `01_contains_duplicate.py`           | Contains Duplicate (LC 217)           | Easy       |
| `02_longest_consecutive_sequence.py` | Longest Consecutive Sequence (LC 128) | Medium     |
| `03_intersection_union.py`           | Intersection & Union of Arrays        | Easy       |
