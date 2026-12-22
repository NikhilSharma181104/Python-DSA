# String Searching

## Files in This Section

| File                   | Topic                                  |
| ---------------------- | -------------------------------------- |
| `01_naive_search.py`   | Brute force substring search — O(n\*m) |
| `02_builtin_search.py` | Python's find(), index(), in operator  |

> Note: Named pattern-matching algorithms (KMP, Rabin-Karp, Z-Algorithm, Boyer-Moore) are in [`02_Algorithms/`](../../02_Algorithms/00_Algorithms_Overview.md).

---

## What is String Searching?

Ek string (text) mein doosri string (pattern) dhundna.

```
Text:    "hello world hello"
Pattern: "hello"
Found at: index 0, index 12
```

---

## Algorithms

### 1. Naive / Brute Force

- Har position pe pattern match karo
- Time: O(n × m) where n = text length, m = pattern length
- Simple but slow for large inputs

### 2. Python Built-in (find / in)

- Internally optimized
- Time: O(n) average
- Use this in interviews unless asked to implement

### 3. KMP (Knuth-Morris-Pratt)

- Uses a prefix table to skip unnecessary comparisons
- Time: O(n + m) — always
- Space: O(m) for prefix table
- Best algorithm for pattern matching

---

## When to Use What?

| Situation                       | Use              |
| ------------------------------- | ---------------- |
| Quick check in interview        | `in` or `find()` |
| Asked to implement from scratch | Naive first      |
| Large text, repeated patterns   | KMP              |
| Competitive programming         | KMP              |
