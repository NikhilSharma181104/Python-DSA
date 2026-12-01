# Pattern 6: Iteration Patterns

## What is it?

HashMap aur HashSet ko efficiently iterate karne ke patterns.
Keys, values, items — aur unpe filtering, sorting, transforming.

```python
d = {"a": 3, "b": 1, "c": 2}

# Keys iterate
for key in d:           # ya d.keys()
    print(key)          # a, b, c

# Values iterate
for val in d.values():
    print(val)          # 3, 1, 2

# Key-Value pairs
for key, val in d.items():
    print(key, val)     # a 3, b 1, c 2
```

## When to Use?

- "Sabse zyada frequent element dhundo"
- "Key-value pairs filter karo by condition"
- "Dict ko value ke basis pe sort karo"
- "Enumerate with index over dict"
- "Invert a dictionary (value → key)"

## Key Operations

```python
# Sort by value
sorted_by_val = sorted(d.items(), key=lambda x: x[1])

# Sort by value descending
sorted_desc = sorted(d.items(), key=lambda x: x[1], reverse=True)

# Filter: only keys with value > threshold
filtered = {k: v for k, v in d.items() if v > 1}

# Invert dict (value → key)
inverted = {v: k for k, v in d.items()}

# Max/min by value
max_key = max(d, key=d.get)
min_key = min(d, key=d.get)

# Enumerate over dict items
for i, (key, val) in enumerate(d.items()):
    print(i, key, val)
```

## Time & Space

| Operation      | Time       | Space |
| -------------- | ---------- | ----- |
| Iterate keys   | O(n)       | O(1)  |
| Iterate values | O(n)       | O(1)  |
| Iterate items  | O(n)       | O(1)  |
| Sort by value  | O(n log n) | O(n)  |
| Filter         | O(n)       | O(n)  |
| Invert         | O(n)       | O(n)  |

## Problems in This Folder

| File                         | Problem                               | Difficulty |
| ---------------------------- | ------------------------------------- | ---------- |
| `01_iteration_basics.py`     | Keys, values, items, sort, filter     | Basics     |
| `02_sort_dict_by_value.py`   | Sort Characters By Frequency (LC 451) | Medium     |
| `03_invert_and_transform.py` | Find and Replace Pattern (LC 890)     | Medium     |
