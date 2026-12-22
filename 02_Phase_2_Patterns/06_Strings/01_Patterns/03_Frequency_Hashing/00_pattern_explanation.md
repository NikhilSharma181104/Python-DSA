# Frequency / Hashing on Strings

## When to Use?

- Anagram check
- Character frequency comparison
- Isomorphic strings
- Finding duplicates / unique characters
- Grouping strings by pattern

## Two Tools

### 1. Frequency Array (26 size — only lowercase letters)

```python
freq = [0] * 26
for ch in s:
    freq[ord(ch) - ord('a')] += 1
```

- Space: O(1) — fixed 26 size
- Fast: array access is O(1)

### 2. HashMap / Counter

```python
from collections import Counter
freq = Counter(s)   # {'a': 3, 'b': 2, ...}

# OR manually:
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
```

- Space: O(k) — k distinct chars
- Works for any characters (not just lowercase)

## Template

```python
# Anagram check
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - ord('a')] += 1
    for ch in t:
        freq[ord(ch) - ord('a')] -= 1
    return all(f == 0 for f in freq)
```

## Time & Space

- Time: O(n)
- Space: O(1) for 26-char array, O(k) for HashMap

## Problems in This Folder

| File                       | Problem                         | Difficulty |
| -------------------------- | ------------------------------- | ---------- |
| `01_valid_anagram.py`      | Valid Anagram (LC 242)          | Easy       |
| `02_group_anagrams.py`     | Group Anagrams (LC 49)          | Medium     |
| `03_isomorphic_strings.py` | Isomorphic Strings (LC 205)     | Easy       |
| `04_first_unique_char.py`  | First Unique Character (LC 387) | Easy       |
