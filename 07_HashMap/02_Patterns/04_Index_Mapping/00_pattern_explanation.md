# Pattern 4: Index Mapping

## What is it?

HashMap mein element ka **index** store karo — value nahi.
Baad mein us element ko dobara dekhne pe index use karo.

```python
seen = {}   # {value: index}

for i, num in enumerate(arr):
    if num in seen:
        # pehle index = seen[num]
        # current index = i
        gap = i - seen[num]
    seen[num] = i
```

## When to Use?

- "Pehli baar kab dekha tha?"
- "Do same elements ke beech ka distance"
- "Subarray ka start index track karo"
- "Sliding window mein left pointer jump karo"
- "Word pattern / isomorphic strings"

## Key Difference from Lookup Based

| Lookup Based            | Index Mapping                   |
| ----------------------- | ------------------------------- |
| Complement dhundna      | Index/position track karna      |
| `seen[num] = i` (index) | `seen[num] = i` (same!)         |
| `target - num in seen`  | `num in seen` → use `seen[num]` |

## Template

```python
first_seen = {}   # {value: first_index}

for i, num in enumerate(arr):
    if num not in first_seen:
        first_seen[num] = i   # pehli baar dekha
    else:
        # pehle index = first_seen[num]
        # current index = i
        process(first_seen[num], i)
```

## Time & Space

- Time: O(n)
- Space: O(n)

## Problems in This Folder

| File                              | Problem                   | Difficulty |
| --------------------------------- | ------------------------- | ---------- |
| `01_two_sum_index.py`             | Two Sum (return indices)  | Easy       |
| `02_first_recurring_character.py` | First Recurring Character | Easy       |
| `03_word_pattern.py`              | Word Pattern (LC 290)     | Easy       |
