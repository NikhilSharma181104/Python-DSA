# Pattern 1: Frequency Based

## What is it?

Elements ki frequency (count) track karo aur usse kaam mein lo.

```
arr = [1, 2, 3, 2, 1, 3, 3]
freq = {1:2, 2:2, 3:3}
```

## When to Use?

- "Most frequent element dhundo"
- "Top K frequent elements"
- "Majority element (> n/2 times)"
- "Sort by frequency"
- "Anagram check"
- "Character count"

## Template

```python
from collections import Counter

freq = Counter(arr)          # O(n)

# Top K frequent
top_k = freq.most_common(k)  # O(n log k)

# Most frequent
most_freq = max(freq, key=freq.get)

# Filter by frequency
result = [x for x, cnt in freq.items() if cnt > threshold]
```

## Time & Space

- Time: O(n) to build frequency map
- Space: O(n) — at most n distinct elements

## Problems in This Folder

| File                      | Problem                          | Difficulty |
| ------------------------- | -------------------------------- | ---------- |
| `01_top_k_frequent.py`    | Top K Frequent Elements (LC 347) | Medium     |
| `02_sort_by_frequency.py` | Sort Array by Frequency          | Medium     |
| `03_majority_element.py`  | Majority Element (LC 169)        | Easy       |
