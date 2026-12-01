# Pattern 5: Grouping Pattern

## What is it?

Elements ko kisi common property ke basis pe group karo.
HashMap mein key = group identifier, value = list of elements.

```python
from collections import defaultdict

groups = defaultdict(list)
for item in items:
    key = get_group_key(item)   # common property
    groups[key].append(item)
```

## When to Use?

- "Anagrams ko group karo"
- "Same frequency wale elements group karo"
- "Same pattern wale strings group karo"
- "Category ke hisaab se classify karo"
- "Kisi property ke basis pe bucket mein daalo"

## Key Insight

Group key = wo property jo saare group members mein common ho.

| Problem             | Group Key          |
| ------------------- | ------------------ |
| Group Anagrams      | sorted(word)       |
| Group by frequency  | frequency count    |
| Group by pattern    | normalized pattern |
| Group by first char | word[0]            |

## Template

```python
from collections import defaultdict

groups = defaultdict(list)

for item in items:
    key = compute_key(item)   # ← yeh sochna padta hai
    groups[key].append(item)

return list(groups.values())
```

## Time & Space

- Time: O(n × k) — k = cost of computing key
- Space: O(n × k)

## Problems in This Folder

| File                                | Problem                     | Difficulty |
| ----------------------------------- | --------------------------- | ---------- |
| `01_group_anagrams.py`              | Group Anagrams (LC 49)      | Medium     |
| `02_group_by_frequency.py`          | Group Elements by Frequency | Easy       |
| `03_classify_strings_by_pattern.py` | Classify Strings by Pattern | Medium     |
