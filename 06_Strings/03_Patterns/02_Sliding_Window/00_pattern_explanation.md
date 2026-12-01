# Sliding Window on Strings

## When to Use?

- Longest/shortest substring with some condition
- Substring with at most k distinct characters
- Frequency-based window problems
- Anagram / permutation in string

## Template — Variable Size Window

```python
from collections import defaultdict

left = 0
window = defaultdict(int)

for right in range(len(s)):
    # Expand: add s[right] to window
    window[s[right]] += 1

    # Shrink: window invalid hone pe left move karo
    while window_is_invalid():
        window[s[left]] -= 1
        if window[s[left]] == 0:
            del window[s[left]]
        left += 1

    # Update result
    result = max(result, right - left + 1)

return result
```

## Time & Space

- Time: O(n) — each character at most 2 times visited (once add, once remove)
- Space: O(k) — k = distinct characters in window

## Problems in This Folder

| File                                 | Problem                                    | Difficulty |
| ------------------------------------ | ------------------------------------------ | ---------- |
| `01_longest_substring_no_repeat.py`  | Longest Substring Without Repeating (LC 3) | Medium     |
| `02_longest_substring_k_distinct.py` | Longest Substring with K Distinct Chars    | Medium     |
| `03_permutation_in_string.py`        | Permutation in String / Anagram (LC 567)   | Medium     |
| `04_minimum_window_substring.py`     | Minimum Window Substring (LC 76)           | Hard       |
