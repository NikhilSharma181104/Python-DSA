# Pattern 5: Palindrome Expansion

## What is it?

Har character (ya character pair) ko center maano aur dono taraf expand karo jab tak palindrome rahe.

```
s = "r a c e c a r"
         ↑
     center = 'e' (index 3)
     expand: c == c → "cec"
     expand: a == a → "aceca"
     expand: r == r → "racecar"
     expand: out of bounds → stop
     → longest palindrome = "racecar"

Even length:
s = "a b b a"
       ↑↑
   center between index 1 and 2
   b == b → "bb"
   a == a → "abba"
   → palindrome = "abba"
```

## When to Use?

- "Longest palindromic substring dhundo"
- "Count all palindromic substrings"
- "Check if string can be palindrome with one deletion"
- "Palindrome partitioning"

## Template

```python
def expand(s, l, r):
    while l >= 0 and r < len(s) and s[l] == s[r]:
        l -= 1
        r += 1
    return s[l+1:r]   # last valid palindrome

result = ""
for i in range(len(s)):
    odd  = expand(s, i, i)       # odd length center
    even = expand(s, i, i + 1)   # even length center
    result = max(result, odd, even, key=len)
```

## Time & Space

- Time: O(n²) — n centers, each expands up to O(n)
- Space: O(1) — no extra data structure

> Note: Manacher's Algorithm solves this in O(n) but is complex.
> Expand Around Center is the standard interview approach.

## Problems in This Folder

| File                                 | Problem                              | Difficulty |
| ------------------------------------ | ------------------------------------ | ---------- |
| `01_longest_palindromic_substr.py`   | Longest Palindromic Substring (LC 5) | Medium     |
| `02_count_palindromic_substrings.py` | Palindromic Substrings (LC 647)      | Medium     |
| `03_valid_palindrome_ii.py`          | Valid Palindrome II (LC 680)         | Easy       |
