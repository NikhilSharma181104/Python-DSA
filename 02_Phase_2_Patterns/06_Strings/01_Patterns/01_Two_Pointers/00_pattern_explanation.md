# Two Pointers on Strings

## When to Use?

- Palindrome check / validation
- Comparing characters from both ends
- Reversing parts of a string
- Matching pairs

## Template

```python
l, r = 0, len(s) - 1

while l < r:
    # skip unwanted characters (optional)
    while l < r and condition:
        l += 1
    while l < r and condition:
        r -= 1

    if s[l] != s[r]:
        return False
    l += 1
    r -= 1

return True
```

## Time & Space

- Time: O(n)
- Space: O(1)

## Problems in This Folder

| File                             | Problem                      | Difficulty |
| -------------------------------- | ---------------------------- | ---------- |
| `01_valid_palindrome.py`         | Valid Palindrome (LC 125)    | Easy       |
| `02_palindrome_check.py`         | Is Palindrome (clean string) | Easy       |
| `03_reverse_vowels.py`           | Reverse Vowels (LC 345)      | Easy       |
| `04_reverse_words_characters.py` | Reverse Words / Characters   | Easy       |
| `05_string_compression.py`       | String Compression (LC 443)  | Medium     |
